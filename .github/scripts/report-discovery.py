"""
Operational Purpose:
    High-precision Discovery v2 pipeline for recurring annual security reports.
    Checks active series from discovery-sources.json via Tier 1 direct hub fetching
    and predictive year-swap probing, falling back to Tier 2 Gemini Google Search
    grounding when needed. Downloads and inspects actual PDF metadata/opening pages
    or HTML metadata/body excerpts, enforces hard deterministic gates (strict domain
    anchoring, unquoted/2-digit year checks, SHA-256 PDF deduplication, path/domain
    blocklists, persistent rejected-URL state), and runs fail-closed Gemini evidence
    verification before creating mobile-friendly GitHub triage issues.

Required Environment Variables:
    GEMINI_API_KEY: Gemini API key for Google Search grounding and evidence validation.
    GH_TOKEN: GitHub API token for issue deduplication and creation.
    GITHUB_REPOSITORY: Repository slug in 'owner/repo' format.
    VIRUS_TOTAL_API_KEY (optional): VirusTotal v3 API key for direct PDF hash pre-scans.

Outputs:
    .github/artifacts/discovery-state.json: Updated deterministic discovery state.
    GitHub triage suggestion issues for high-confidence candidates only.
    DISCOVERY_* telemetry metrics printed to stdout for run-discovery.py.

JSON Artifact Dependencies:
    .github/artifacts/workflow-config.json
    .github/artifacts/ai-models.json
    .github/artifacts/discovery-sources.json
    .github/artifacts/discovery-state.json
"""

import argparse
import hashlib
import io
import ipaddress
import json
import os
import re
import sys
import time
from datetime import date, datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlencode, urljoin, urlparse, urlunparse

import requests

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

try:
    from google import genai
    from google.genai import types as genai_types
except ImportError:
    genai = None
    genai_types = None

from typing import Any, Dict, List, Optional, Set, Tuple

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

EXIT_SUCCESS = 0
EXIT_ERROR = 1
EXIT_QUOTA_EXHAUSTED = 2

FIND_PDF = "PDF"
FIND_LANDING = "LANDING"
TIER_CURRENT = "CURRENT"
TIER_STALE = "STALE"

_YEAR_4_RE = re.compile(r"(?<!\d)(20\d{2})(?!\d)")
_YEAR_2_PATH_RE = re.compile(r"/(1[5-9]|2[0-9]|3[0-5])(?:/|[a-z]/|-|$)")
_TRACKING_PARAM_PREFIXES = ("utm_", "fbclid", "gclid", "mc_cid", "mc_eid", "ref")
_SOFT_404_MARKERS = ("page not found", "404 not found", "error 404", "we couldn't find", "no longer available")
_LOGIN_WALL_MARKERS = ("sign in to continue", "log in to continue", "access denied", "cloudflare", "verify you are human")


class ConfigLoader:
    """Loads Discovery v2 settings from .github/artifacts/ with fail-fast validation."""

    def __init__(self, artifacts_dir: str = ".github/artifacts") -> None:
        self.artifacts_dir = Path(artifacts_dir)
        wf = self._load_required("workflow-config.json")
        aim = self._load_required("ai-models.json")

        workflow = wf.get("workflow", {})
        disc = workflow.get("discovery")
        if not isinstance(disc, dict):
            raise KeyError("Missing 'workflow.discovery' in workflow-config.json.")
        folders = workflow.get("folders")
        if not isinstance(folders, dict) or not folders.get("pdf_source"):
            raise KeyError("Missing 'workflow.folders.pdf_source' in workflow-config.json.")

        required_disc_keys = [
            "default_limit",
            "max_sources_per_run",
            "pdf_magic_number",
            "max_gap_years",
            "cooldown_days",
            "min_confidence",
            "max_pdf_pages_to_inspect",
            "max_excerpt_chars",
            "max_html_bytes",
            "max_grounded_candidates_per_source",
            "http_timeout_seconds",
            "rate_limit_sleep_seconds",
            "rejected_url_cooldown_days",
            "seen_url_cooldown_days",
            "user_agent",
            "sources_artifact_path",
            "state_artifact_path",
            "validation_prompt_path",
            "grounded_search_prompt_path",
            "rejected_path_patterns",
            "blocked_domains",
            "issue_labels",
            "report_suggestion_label",
        ]
        for key in required_disc_keys:
            if key not in disc:
                raise KeyError(f"Missing required key 'workflow.discovery.{key}' in workflow-config.json.")

        self.pdf_root = Path(folders["pdf_source"])
        self.max_issues = int(disc["default_limit"])
        self.max_sources_per_run = int(disc["max_sources_per_run"])
        self.max_file_size_mb = float(disc.get("max_file_size_mb", 100))
        self.pdf_magic_number = str(disc["pdf_magic_number"]).encode("latin1")
        self.max_gap_years = int(disc["max_gap_years"])
        self.cooldown_current_days = int(disc["cooldown_days"]["current"])
        self.cooldown_stale_days = int(disc["cooldown_days"]["stale"])
        self.min_confidence = float(disc["min_confidence"])
        self.max_pdf_pages = int(disc["max_pdf_pages_to_inspect"])
        self.max_excerpt_chars = int(disc["max_excerpt_chars"])
        self.max_html_bytes = int(disc["max_html_bytes"])
        self.max_grounded_candidates = int(disc["max_grounded_candidates_per_source"])
        self.http_timeout = int(disc["http_timeout_seconds"])
        self.rate_limit_sleep = float(disc["rate_limit_sleep_seconds"])
        self.rejected_url_cooldown_days = int(disc["rejected_url_cooldown_days"])
        self.seen_url_cooldown_days = int(disc["seen_url_cooldown_days"])
        self.user_agent = str(disc["user_agent"])
        self.sources_path = Path(disc["sources_artifact_path"])
        self.state_path = Path(disc["state_artifact_path"])
        self.validation_prompt_path = Path(disc["validation_prompt_path"])
        self.grounded_search_prompt_path = Path(disc["grounded_search_prompt_path"])
        self.rejected_path_patterns = [str(p).lower() for p in disc["rejected_path_patterns"]]
        self.blocked_domains = {str(d).lower().lstrip(".") for d in disc["blocked_domains"]}
        self.issue_labels = dict(disc["issue_labels"])
        self.report_suggestion_label = str(disc["report_suggestion_label"])

        if not self.validation_prompt_path.exists():
            raise FileNotFoundError(f"Validation prompt missing: '{self.validation_prompt_path}'.")
        if not self.grounded_search_prompt_path.exists():
            raise FileNotFoundError(f"Grounded search prompt missing: '{self.grounded_search_prompt_path}'.")

        self.validation_prompt = self.validation_prompt_path.read_text(encoding="utf-8")
        self.grounded_search_prompt = self.grounded_search_prompt_path.read_text(encoding="utf-8")

        vt_cfg = workflow.get("virustotal", {})
        self.vt_api_base_url = str(vt_cfg.get("api_base_url", "https://www.virustotal.com/api/v3"))
        self.vt_user_agent = str(vt_cfg.get("user_agent", "VirusTotal GitHub Action"))
        self.vt_rate_sleep = float(vt_cfg.get("rate_limit_sleep_seconds", 15))

        # AI model routing and policies
        task_models = aim.get("task_models", {}).get("discovery")
        if not isinstance(task_models, dict) or not task_models.get("primary"):
            raise KeyError("Missing 'task_models.discovery.primary' in ai-models.json.")
        self.models: List[str] = [
            m for m in (task_models.get("primary"), task_models.get("secondary"), task_models.get("tertiary")) if m
        ]

        configs = aim.get("configurations", {})
        self.search_gen_cfg = configs.get("discovery_search") or configs.get("default")
        self.validation_gen_cfg = configs.get("discovery_validation") or configs.get("default")
        if not isinstance(self.search_gen_cfg, dict) or not isinstance(self.validation_gen_cfg, dict):
            raise KeyError("Missing discovery generation configs in ai-models.json.")

        rp = aim.get("retry_policy", {})
        self.retry_max = int(rp.get("max_attempts", 3))
        self.retry_initial_delay = float(rp.get("initial_delay_seconds", 2))
        self.retry_backoff = float(rp.get("backoff_multiplier", 2))
        self.retry_max_delay = float(rp.get("max_delay_seconds", 30))

        qrp = aim.get("quota_retry_policy", {})
        self.quota_max = int(qrp.get("max_attempts", 3))
        self.quota_initial_delay = float(qrp.get("initial_delay_seconds", 60))
        self.quota_backoff = float(qrp.get("backoff_multiplier", 2))
        self.quota_max_delay = float(qrp.get("max_delay_seconds", 180))

        # Curated sources registry
        sources_data = self._load_path(self.sources_path)
        if not isinstance(sources_data.get("sources"), dict):
            raise KeyError(f"Missing 'sources' object in '{self.sources_path}'.")
        self.multi_part_tlds: Set[str] = {str(t).lower() for t in sources_data.get("multi_part_tlds", [])}
        self.sources: Dict[str, Dict[str, Any]] = sources_data["sources"]

        # Deterministic state artifact
        if self.state_path.exists():
            self.state_data = self._load_path(self.state_path)
        else:
            raise FileNotFoundError(f"Missing required discovery state artifact: '{self.state_path}'.")

    def _load_required(self, filename: str) -> Dict[str, Any]:
        return self._load_path(self.artifacts_dir / filename)

    @staticmethod
    def _load_path(path: Path) -> Dict[str, Any]:
        if not path.exists():
            raise FileNotFoundError(f"Required configuration artifact missing: '{path}'.")
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON in '{path}': {exc}") from exc
        if not isinstance(data, dict):
            raise ValueError(f"Root of '{path}' must be a JSON object.")
        return data


# ══════════════════════════════════════════════════════════════════════════════
# URL, DOMAIN, AND YEAR UTILITIES
# ══════════════════════════════════════════════════════════════════════════════

def normalize_url(url: str) -> str:
    """Canonicalizes URLs by removing tracking params, fragments, www., and duplicate slashes."""
    parsed = urlparse(url.strip())
    scheme = parsed.scheme.lower() if parsed.scheme else "https"
    host = parsed.netloc.lower().strip()
    if ":" in host:
        host_name, port = host.rsplit(":", 1)
        if (scheme == "https" and port == "443") or (scheme == "http" and port == "80"):
            host = host_name
    if host.startswith("www."):
        host = host[4:]
    qs = [
        (k, v)
        for k, v in parse_qsl(parsed.query, keep_blank_values=False)
        if not any(k.lower().startswith(prefix) for prefix in _TRACKING_PARAM_PREFIXES)
    ]
    path = re.sub(r"/+", "/", unquote(parsed.path)).rstrip("/")
    return urlunparse((scheme, host, path, "", urlencode(sorted(qs)), ""))


def url_fingerprint(url: str) -> str:
    return hashlib.sha256(normalize_url(url).encode("utf-8")).hexdigest()[:16]


def is_safe_public_http_url(url: str) -> bool:
    """Rejects non-HTTP(S) schemes and literal loopback/private IP addresses."""
    try:
        parsed = urlparse(url)
        if parsed.scheme.lower() not in ("http", "https"):
            return False
        host = (parsed.hostname or "").lower()
        if not host or host in ("localhost", "127.0.0.1", "::1"):
            return False
        try:
            ip = ipaddress.ip_address(host)
            if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
                return False
        except ValueError:
            pass
        return True
    except Exception:
        return False


def extract_registered_domain(url: str, multi_part_tlds: Set[str]) -> str:
    """Extracts the ccTLD-aware registered domain from a URL."""
    try:
        host = (urlparse(url).hostname or "").lower().strip()
        if host.startswith("www."):
            host = host[4:]
        parts = [p for p in host.split(".") if p]
        if len(parts) >= 3 and ".".join(parts[-2:]) in multi_part_tlds:
            return ".".join(parts[-3:])
        if len(parts) >= 2:
            return ".".join(parts[-2:])
        return host
    except Exception:
        return ""


def domain_matches(url: str, canonical_domain: str, multi_part_tlds: Set[str]) -> bool:
    """Returns True when the URL belongs to canonical_domain or one of its subdomains."""
    if not canonical_domain:
        return False
    reg = extract_registered_domain(url, multi_part_tlds)
    canon = canonical_domain.lower().lstrip(".")
    return reg == canon or reg.endswith("." + canon)


def is_domain_blocked(url: str, blocked_domains: Set[str], multi_part_tlds: Set[str]) -> bool:
    host = (urlparse(url).hostname or "").lower().lstrip("www.")
    reg = extract_registered_domain(url, multi_part_tlds)
    for blocked in blocked_domains:
        if host == blocked or host.endswith("." + blocked) or reg == blocked or reg.endswith("." + blocked):
            return True
    return False


def is_path_rejected(url: str, rejected_patterns: List[str]) -> Optional[str]:
    """Returns the matched reject pattern if the URL path looks non-report."""
    parsed = urlparse(url)
    path_l = unquote(parsed.path).lower()
    if not path_l.endswith("/"):
        path_check = path_l + "/"
    else:
        path_check = path_l
    for pat in rejected_patterns:
        if pat in path_check:
            return pat
    return None


def is_bare_homepage(url: str) -> bool:
    path = urlparse(url).path.strip("/")
    if len(path) < 3:
        return True
    return bool(re.match(r"^[a-z]{2}(-[a-z]{2,4})?$", path.lower()))


def extract_url_years(url: str) -> Set[int]:
    """Extracts 4-digit years (after URL decoding) and 2-digit path segment years like /24/."""
    decoded = unquote(url)
    parsed = urlparse(decoded)
    target = f"{parsed.path}?{parsed.query}"
    years: Set[int] = {int(y) for y in _YEAR_4_RE.findall(target)}
    for m in _YEAR_2_PATH_RE.findall(parsed.path.lower()):
        years.add(2000 + int(m))
    return years


def has_conflicting_url_year(url: str, target_year: int) -> Optional[List[int]]:
    """
    Returns sorted conflicting years if the URL specifies year(s) other than target_year
    and does NOT include target_year itself (or includes an older edition year in filename).
    """
    years = extract_url_years(url)
    if not years:
        return None
    if target_year in years:
        # Allow ranges like 2025-2026, reject clear older filename years only when no range
        older = sorted(y for y in years if y < target_year - 1 or y > target_year)
        return older or None
    return sorted(years)


def parse_json_object(raw_text: str) -> Optional[Dict[str, Any]]:
    """Extracts and parses a single JSON object from a Gemini response string."""
    if not raw_text:
        return None
    cleaned = raw_text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        parsed = json.loads(cleaned)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
        if not match:
            return None
        try:
            parsed = json.loads(match.group(0))
            return parsed if isinstance(parsed, dict) else None
        except json.JSONDecodeError:
            return None


def parse_retry_delay_seconds(error_message: str) -> Optional[float]:
    """Parses API-supplied retry delay seconds from 429 error text when present."""
    match = re.search(r"retry(?:Delay|[^\d]{0,15}in)\D{0,5}(\d+(?:\.\d+)?)\s*s", error_message, flags=re.IGNORECASE)
    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return None
    return None


def is_daily_quota_error(error_message: str) -> bool:
    """Returns True when a 429 error indicates a daily quota exhaustion or zero limit."""
    lower = error_message.lower()
    markers = (
        "perday",
        "per day",
        "per_day",
        "daily",
        "limit: 0",
        "limit=0",
        "quotavalue\": \"0\"",
    )
    return any(m in lower for m in markers)


def slug_tokens(text: str) -> List[str]:
    stop = {"the", "and", "for", "with", "from", "report", "annual", "security", "cyber", "cybersecurity", "state", "of", "in"}
    tokens = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in re.split(r"[\s\-_/]+", text)]
    return [t for t in tokens if len(t) >= 3 and t not in stop]


# ══════════════════════════════════════════════════════════════════════════════
# HTML & PDF EVIDENCE EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════

class _SimpleHTMLInspector(HTMLParser):
    """Lightweight stdlib HTML parser extracting title, metadata, text, and anchor links."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_skip = False
        self.in_ld_json = False
        self.title_parts: List[str] = []
        self.meta_title = ""
        self.meta_desc = ""
        self.canonical = ""
        self.ld_json_parts: List[str] = []
        self.text_parts: List[str] = []
        self.links: List[Tuple[str, str]] = []
        self._cur_href: Optional[str] = None
        self._cur_anchor_text: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t in ("script", "style", "noscript", "svg"):
            if t == "script" and "ld+json" in attr_map.get("type", "").lower():
                self.in_ld_json = True
            else:
                self.in_skip = True
            return
        if t == "title":
            self.in_title = True
        elif t == "meta":
            prop = (attr_map.get("property") or attr_map.get("name") or "").lower()
            content = attr_map.get("content", "").strip()
            if prop in ("og:title", "twitter:title") and content and not self.meta_title:
                self.meta_title = content
            elif prop in ("description", "og:description") and content and not self.meta_desc:
                self.meta_desc = content
        elif t == "link" and attr_map.get("rel", "").lower() == "canonical" and attr_map.get("href"):
            self.canonical = attr_map["href"].strip()
        elif t == "a" and attr_map.get("href"):
            self._cur_href = attr_map["href"].strip()
            self._cur_anchor_text = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title":
            self.in_title = False
        elif t == "script" and self.in_ld_json:
            self.in_ld_json = False
        elif t in ("script", "style", "noscript", "svg"):
            self.in_skip = False
        elif t == "a" and self._cur_href is not None:
            self.links.append((self._cur_href, " ".join(self._cur_anchor_text).strip()))
            self._cur_href = None
            self._cur_anchor_text = []

    def handle_data(self, data: str) -> None:
        if self.in_ld_json:
            self.ld_json_parts.append(data)
            return
        if self.in_skip:
            return
        clean = re.sub(r"\s+", " ", data).strip()
        if not clean:
            return
        if self.in_title:
            self.title_parts.append(clean)
        if self._cur_href is not None:
            self._cur_anchor_text.append(clean)
        self.text_parts.append(clean)


def extract_html_evidence(html_text: str, base_url: str, max_chars: int) -> Dict[str, Any]:
    parser = _SimpleHTMLInspector()
    try:
        parser.feed(html_text)
    except Exception:
        pass

    title = parser.meta_title or " ".join(parser.title_parts).strip()
    date_published = ""
    ld_raw = " ".join(parser.ld_json_parts)
    dm = re.search(r'"datePublished"\s*:\s*"([^"]{4,40})"', ld_raw)
    if dm:
        date_published = dm.group(1)

    body_text = " ".join(parser.text_parts)
    excerpt_parts = []
    if parser.meta_desc:
        excerpt_parts.append(f"Meta description: {parser.meta_desc}")
    if date_published:
        excerpt_parts.append(f"datePublished: {date_published}")
    excerpt_parts.append(body_text)
    excerpt = "\n".join(excerpt_parts)[:max_chars]

    links: List[Dict[str, str]] = []
    for href, anchor in parser.links:
        if href.startswith(("#", "mailto:", "javascript:", "tel:")):
            continue
        resolved = urljoin(base_url, href)
        if is_safe_public_http_url(resolved):
            links.append({"url": resolved, "anchor": anchor[:200]})

    return {
        "title": title[:300],
        "canonical": urljoin(base_url, parser.canonical) if parser.canonical else "",
        "date_published": date_published,
        "excerpt": excerpt,
        "links": links,
    }


def extract_pdf_evidence(pdf_bytes: bytes, max_pages: int, max_chars: int) -> Dict[str, Any]:
    sha256 = hashlib.sha256(pdf_bytes).hexdigest()
    meta_parts: List[str] = []
    extracted_title = ""
    page_texts: List[str] = []
    page_count = 0

    if PdfReader is not None:
        try:
            reader = PdfReader(io.BytesIO(pdf_bytes))
            page_count = len(reader.pages)
            meta = reader.metadata
            if meta:
                for key in ("/Title", "/Author", "/Subject", "/Creator", "/CreationDate", "/ModDate"):
                    val = meta.get(key)
                    if val:
                        val_s = str(val).strip()
                        meta_parts.append(f"{key.lstrip('/')}: {val_s[:160]}")
                        if key == "/Title" and not extracted_title:
                            extracted_title = val_s[:300]
            for idx in range(min(page_count, max_pages)):
                try:
                    text = reader.pages[idx].extract_text() or ""
                    clean = re.sub(r"\s+", " ", text).strip()
                    if clean:
                        page_texts.append(f"[Page {idx + 1}] {clean}")
                except Exception:
                    continue
        except Exception as exc:
            meta_parts.append(f"pypdf_error: {str(exc)[:120]}")
    else:
        meta_parts.append("pypdf_unavailable")

    combined = "\n".join(page_texts)[:max_chars]
    if not extracted_title and page_texts:
        extracted_title = page_texts[0].replace("[Page 1] ", "")[:200]

    return {
        "sha256": sha256,
        "page_count": page_count,
        "title": extracted_title,
        "pdf_metadata": "; ".join(meta_parts) if meta_parts else "none",
        "excerpt": combined,
        "has_extractable_text": bool(combined.strip()),
    }


# ══════════════════════════════════════════════════════════════════════════════
# REPOSITORY INVENTORY & DETERMINISTIC STATE
# ══════════════════════════════════════════════════════════════════════════════

class RepoInventory:
    """Indexes existing PDFs by series stem, org slug, and SHA-256 hash."""

    _YEAR_RE = re.compile(r"-(\d{4})\.pdf$", re.IGNORECASE)

    def __init__(self, pdf_root: Path) -> None:
        self.years_by_stem: Dict[str, Set[int]] = {}
        self.files_by_org_year: Dict[Tuple[str, int], List[str]] = {}
        self.pdf_hashes: Dict[str, str] = {}
        self._build(pdf_root)

    def _build(self, pdf_root: Path) -> None:
        if not pdf_root.exists():
            print(f"WARNING: PDF root not found: {pdf_root}", file=sys.stderr)
            return
        for pdf in pdf_root.rglob("*.pdf"):
            m = self._YEAR_RE.search(pdf.name)
            if m:
                yr = int(m.group(1))
                stem = pdf.name[: m.start()].lower()
                org_slug = stem.split("-", 1)[0]
                self.years_by_stem.setdefault(stem, set()).add(yr)
                self.files_by_org_year.setdefault((org_slug, yr), []).append(pdf.name)
            try:
                h = hashlib.sha256()
                with open(pdf, "rb") as f:
                    for chunk in iter(lambda: f.read(65536), b""):
                        h.update(chunk)
                self.pdf_hashes[h.hexdigest()] = pdf.name
            except OSError:
                continue
        print(
            f"Repo inventory: {len(self.pdf_hashes)} PDF hashes across "
            f"{len(self.years_by_stem)} series"
        )

    def has_series_year(self, stem: str, year: int) -> bool:
        return year in self.years_by_stem.get(stem.lower(), set())

    def existing_years(self, stem: str) -> List[int]:
        return sorted(self.years_by_stem.get(stem.lower(), set()))

    def org_files_in_year(self, org_slug: str, year: int) -> List[str]:
        return sorted(self.files_by_org_year.get((org_slug.lower(), year), []))

    def duplicate_file_for_hash(self, sha256: str) -> Optional[str]:
        return self.pdf_hashes.get(sha256)


class DiscoveryState:
    """Persists deterministic seen/rejected URLs, closed series/years, and check dates."""

    def __init__(self, state_path: Path, data: Dict[str, Any], config: ConfigLoader) -> None:
        self.path = state_path
        self.data = data
        self.config = config
        self.dirty = False
        self.data.setdefault("seen_urls", {})
        self.data.setdefault("rejected_urls", {})
        self.data.setdefault("closed_series_years", {})
        self.data.setdefault("last_checked", {})

    def _is_within_cooldown(self, recorded_at: str, cooldown_days: int, today: date) -> bool:
        try:
            dt = datetime.fromisoformat(recorded_at.replace("Z", "+00:00")).date()
            return (today - dt).days < cooldown_days
        except Exception:
            return True

    def is_url_suppressed(self, url: str, today: date) -> Optional[str]:
        fp = url_fingerprint(url)
        rej = self.data["rejected_urls"].get(fp)
        if isinstance(rej, dict) and self._is_within_cooldown(
            rej.get("recorded_at", ""), self.config.rejected_url_cooldown_days, today
        ):
            return f"rejected_url ({rej.get('reason', 'previous_rejection')})"
        seen = self.data["seen_urls"].get(fp)
        if isinstance(seen, dict) and self._is_within_cooldown(
            seen.get("recorded_at", ""), self.config.seen_url_cooldown_days, today
        ):
            return f"seen_url ({seen.get('outcome', 'previous_run')})"
        return None

    def is_series_year_closed(self, stem: str, year: int) -> bool:
        return year in self.data["closed_series_years"].get(stem, [])

    def is_source_due(self, stem: str, tier: str, today: date) -> bool:
        last = self.data["last_checked"].get(stem)
        if not last:
            return True
        cooldown = self.config.cooldown_current_days if tier == TIER_CURRENT else self.config.cooldown_stale_days
        try:
            last_date = date.fromisoformat(str(last)[:10])
            return (today - last_date).days >= cooldown
        except ValueError:
            return True

    def mark_checked(self, stem: str, today: date) -> None:
        self.data["last_checked"][stem] = today.isoformat()
        self.dirty = True

    def record_seen(self, url: str, outcome: str, stem: str, target_year: int, issue_num: int = 0) -> None:
        fp = url_fingerprint(url)
        self.data["seen_urls"][fp] = {
            "url": normalize_url(url)[:300],
            "outcome": outcome,
            "series_stem": stem,
            "target_year": target_year,
            "issue_number": issue_num,
            "recorded_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        }
        self.dirty = True

    def save(self) -> None:
        if not self.dirty:
            return
        self.data["last_updated"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"✓ Saved updated discovery state to {self.path.as_posix()}")


# ══════════════════════════════════════════════════════════════════════════════
# HTTP FETCHER (HUB CHECKS, REDIRECT RESOLUTION, EVIDENCE FETCH)
# ══════════════════════════════════════════════════════════════════════════════

class HttpFetcher:
    """Fetches hub pages, resolves grounding redirects, and downloads PDF/HTML evidence safely."""

    def __init__(self, config: ConfigLoader) -> None:
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": config.user_agent})

    def resolve_url(self, url: str) -> str:
        """Resolves grounding redirect URLs (e.g. vertexaisearch) to the final public destination."""
        if not is_safe_public_http_url(url):
            return ""
        try:
            resp = self.session.head(url, allow_redirects=True, timeout=self.config.http_timeout)
            final = resp.url or url
            if "vertexaisearch.cloud.google.com" in final or resp.status_code in (403, 405):
                resp = self.session.get(url, allow_redirects=True, timeout=self.config.http_timeout, stream=True)
                final = resp.url or url
                resp.close()
            return final if is_safe_public_http_url(final) else ""
        except requests.RequestException:
            return url if "vertexaisearch.cloud.google.com" not in url else ""

    def fetch_evidence(self, url: str) -> Tuple[Optional[Dict[str, Any]], str]:
        """Fetches URL and extracts either PDF metadata/text or HTML metadata/body excerpt."""
        if not is_safe_public_http_url(url):
            return None, "unsafe_url"
        try:
            resp = self.session.get(url, allow_redirects=True, timeout=self.config.http_timeout, stream=True)
        except requests.RequestException as exc:
            return None, f"http_error: {str(exc)[:100]}"

        resolved_url = resp.url or url
        if not is_safe_public_http_url(resolved_url):
            resp.close()
            return None, "unsafe_redirect"
        if resp.status_code != 200:
            code = resp.status_code
            resp.close()
            return None, f"http_{code}"

        content_type = (resp.headers.get("Content-Type") or "").lower()
        max_pdf_bytes = int(self.config.max_file_size_mb * 1024 * 1024)
        cl_header = resp.headers.get("Content-Length", "")
        if cl_header.isdigit() and int(cl_header) > max_pdf_bytes:
            resp.close()
            return None, f"file_too_large ({int(cl_header)} bytes)"

        is_pdf_hint = "application/pdf" in content_type or urlparse(resolved_url).path.lower().endswith(".pdf")

        buf = bytearray()
        cap = max_pdf_bytes if is_pdf_hint else self.config.max_html_bytes
        try:
            for chunk in resp.iter_content(chunk_size=32768):
                if not chunk:
                    continue
                buf.extend(chunk)
                if len(buf) >= cap:
                    break
        finally:
            resp.close()

        raw_bytes = bytes(buf)
        if raw_bytes[: len(self.config.pdf_magic_number)] == self.config.pdf_magic_number:
            pdf_info = extract_pdf_evidence(raw_bytes, self.config.max_pdf_pages, self.config.max_excerpt_chars)
            return {
                "url": resolved_url,
                "url_type": FIND_PDF,
                "content_type": content_type or "application/pdf",
                "byte_size": len(raw_bytes),
                **pdf_info,
            }, ""

        html_text = raw_bytes.decode("utf-8", errors="replace")
        html_info = extract_html_evidence(html_text, resolved_url, self.config.max_excerpt_chars)
        title_l = html_info["title"].lower()
        excerpt_l = html_info["excerpt"][:1500].lower()
        if any(m in title_l for m in _SOFT_404_MARKERS) or (
            "404" in title_l and "not found" in excerpt_l
        ):
            return None, "soft_404"
        if any(m in title_l for m in _LOGIN_WALL_MARKERS) and len(html_info["excerpt"]) < 400:
            return None, "login_or_bot_wall"

        return {
            "url": resolved_url,
            "url_type": FIND_LANDING,
            "content_type": content_type or "text/html",
            "byte_size": len(raw_bytes),
            "sha256": "",
            "pdf_metadata": "none (HTML landing page)",
            "page_count": 0,
            "has_extractable_text": bool(html_info["excerpt"].strip()),
            **html_info,
        }, ""

    def discover_hub_candidates(
        self, source: Dict[str, Any], target_year: int
    ) -> List[str]:
        """
        Tier 1 discovery:
          1. Predictive year-swap probe on hub_url if it contains a previous year.
          2. Fetch HTML hub page and collect on-domain links mentioning target_year.
        """
        hub_url = (source.get("hub_url") or "").strip()
        canon = (source.get("canonical_domain") or "").strip()
        if not hub_url or not is_safe_public_http_url(hub_url):
            return []

        candidates: List[str] = []
        target_s = str(target_year)

        # 1. Predictive year-swap probe (fast, zero LLM cost)
        hub_years = sorted(extract_url_years(hub_url))
        for prev_year in reversed(hub_years):
            if prev_year < target_year:
                swapped = hub_url.replace(str(prev_year), target_s)
                if swapped != hub_url:
                    candidates.append(swapped)
                    break

        # 2. If hub_url itself is an HTML page, parse links for target_year
        if not urlparse(hub_url).path.lower().endswith(".pdf"):
            evidence, err = self.fetch_evidence(hub_url)
            if evidence and evidence["url_type"] == FIND_LANDING:
                tokens = slug_tokens(source.get("title", ""))
                scored_links: List[Tuple[int, str]] = []
                for link in evidence.get("links", []):
                    l_url = link["url"]
                    l_anchor = link["anchor"].lower()
                    if canon and not domain_matches(l_url, canon, self.config.multi_part_tlds):
                        continue
                    if is_domain_blocked(l_url, self.config.blocked_domains, self.config.multi_part_tlds):
                        continue
                    if is_path_rejected(l_url, self.config.rejected_path_patterns):
                        continue
                    if is_bare_homepage(l_url):
                        continue
                    combined_l = f"{unquote(l_url).lower()} {l_anchor}"
                    if target_s not in combined_l:
                        continue
                    conflict = has_conflicting_url_year(l_url, target_year)
                    if conflict:
                        continue
                    score = 0
                    if ".pdf" in urlparse(l_url).path.lower():
                        score += 10
                    if target_s in unquote(l_url):
                        score += 5
                    score += sum(2 for tok in tokens if tok in combined_l)
                    if score >= 5:
                        scored_links.append((score, l_url))
                scored_links.sort(key=lambda pair: pair[0], reverse=True)
                for _, l_url in scored_links[: self.config.max_grounded_candidates]:
                    if l_url not in candidates:
                        candidates.append(l_url)
            elif err:
                print(f"    [Hub] Could not inspect {hub_url[:70]}: {err}")

        return candidates[: self.config.max_grounded_candidates + 1]


# ══════════════════════════════════════════════════════════════════════════════
# GEMINI GROUNDED SEARCH & FAIL-CLOSED VALIDATION
# ══════════════════════════════════════════════════════════════════════════════

class QuotaExhaustedError(RuntimeError):
    """Raised when all Gemini fallback models exhaust quota limits."""


class GeminiGroundedClient:
    """Runs Gemini Google Search grounding and fail-closed evidence verification."""

    def __init__(self, config: ConfigLoader) -> None:
        self.config = config
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError("Missing required environment variable 'GEMINI_API_KEY'.")
        if genai is None or genai_types is None:
            raise RuntimeError("Missing required package 'google-genai'. Install via install-task-dependencies.py.")
        self.client = genai.Client(api_key=api_key)
        self._exhausted_daily_models: Set[str] = set()

    def _build_gen_config(
        self, gen_cfg: Dict[str, Any], use_grounding: bool, include_thinking: bool = True
    ) -> Any:
        kwargs: Dict[str, Any] = {
            "temperature": float(gen_cfg.get("temperature", 0.0)),
            "top_p": float(gen_cfg.get("top_p", 0.95)),
            "max_output_tokens": int(gen_cfg.get("max_output_tokens", 1024)),
        }
        if "top_k" in gen_cfg:
            kwargs["top_k"] = int(gen_cfg["top_k"])
        if use_grounding:
            kwargs["tools"] = [genai_types.Tool(google_search=genai_types.GoogleSearch())]
        if include_thinking and "thinking_budget" in gen_cfg and hasattr(genai_types, "ThinkingConfig"):
            kwargs["thinking_config"] = genai_types.ThinkingConfig(
                thinking_budget=int(gen_cfg["thinking_budget"])
            )
        return genai_types.GenerateContentConfig(**kwargs)

    def _call_with_fallback(
        self, prompt: str, gen_cfg: Dict[str, Any], use_grounding: bool
    ) -> Any:
        saw_quota = False
        include_thinking = True
        for model_name in self.config.models:
            if model_name in self._exhausted_daily_models:
                saw_quota = True
                continue
            delay = self.config.retry_initial_delay
            for attempt in range(1, max(self.config.retry_max, self.config.quota_max) + 1):
                try:
                    return self.client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=self._build_gen_config(gen_cfg, use_grounding, include_thinking),
                    )
                except Exception as exc:
                    err_str = str(exc)
                    err_l = err_str.lower()
                    if "401" in err_l or "403" in err_l or "api_key_invalid" in err_l:
                        raise RuntimeError(f"Gemini auth error: {err_str[:160]}") from exc
                    if include_thinking and "thinking" in err_l and ("invalid" in err_l or "unsupported" in err_l or "400" in err_l):
                        include_thinking = False
                        continue
                    if "429" in err_l or "resource_exhausted" in err_l or "quota" in err_l:
                        saw_quota = True
                        err_preview = " ".join(err_str.split())[:240]
                        print(f"    [Gemini] 429 detail on {model_name}: {err_preview}")
                        if is_daily_quota_error(err_str):
                            self._exhausted_daily_models.add(model_name)
                            print(f"    [Gemini] Daily quota exhausted on {model_name}; failing fast to fallback.")
                            break
                        if attempt >= self.config.quota_max:
                            print(f"    [Gemini] Quota exhausted on {model_name}; trying fallback.")
                            break
                        api_delay = parse_retry_delay_seconds(err_str)
                        wait = api_delay if api_delay is not None else min(
                            self.config.quota_initial_delay * (self.config.quota_backoff ** (attempt - 1)),
                            self.config.quota_max_delay,
                        )
                        print(f"    [Gemini] 429 on {model_name} — sleeping {wait:.0f}s (attempt {attempt}/{self.config.quota_max})")
                        time.sleep(wait)
                        continue
                    if attempt < self.config.retry_max:
                        print(f"    [Gemini] Transient error on {model_name}: {err_str[:90]} — retry in {delay:.0f}s")
                        time.sleep(delay)
                        delay = min(delay * self.config.retry_backoff, self.config.retry_max_delay)
                        continue
                    print(f"    [Gemini] Giving up on {model_name}: {err_str[:120]}")
                    break
        if saw_quota:
            raise QuotaExhaustedError("All Gemini discovery models exhausted quota.")
        return None

    def grounded_search(
        self, source: Dict[str, Any], target_year: int, fetcher: HttpFetcher
    ) -> List[str]:
        """Tier 2: Queries Gemini with Google Search grounding and returns verified chunk URLs."""
        canon = (source.get("canonical_domain") or "").strip()
        search_hint = (
            f'site:{canon} "{source["org"]}" "{source["title"]}" {target_year}'
            if canon
            else f'"{source["org"]}" "{source["title"]}" {target_year} annual security report filetype:pdf'
        )
        prompt = self.config.grounded_search_prompt.format(
            org=source["org"],
            title=source["title"],
            year=target_year,
            canonical_domain=canon or "(unknown — require authoritative primary publisher)",
            search_hint=search_hint,
            existing_years=", ".join(str(y) for y in source.get("existing_years", [])) or "none",
        )
        resp = self._call_with_fallback(prompt, self.config.search_gen_cfg, use_grounding=True)
        if resp is None:
            return []

        raw_urls: List[str] = []
        # 1. Prefer grounded source chunks directly from search metadata (never hallucinated)
        candidates = getattr(resp, "candidates", None) or []
        if candidates:
            gm = getattr(candidates[0], "grounding_metadata", None)
            chunks = getattr(gm, "grounding_chunks", None) or []
            for chunk in chunks:
                web = getattr(chunk, "web", None)
                uri = getattr(web, "uri", "") if web else ""
                if uri:
                    raw_urls.append(uri)

        # 2. Check model JSON suggestion first in ordering (only kept if matching domain/chunks)
        model_json = parse_json_object(getattr(resp, "text", "") or "")
        suggested_url = ""
        if model_json and model_json.get("found") and isinstance(model_json.get("candidate_url"), str):
            suggested_url = model_json["candidate_url"].strip()

        ordered_resolved: List[str] = []
        seen_norm: Set[str] = set()

        def add_resolved(u: str) -> None:
            resolved = fetcher.resolve_url(u)
            if not resolved:
                return
            norm = normalize_url(resolved)
            if norm not in seen_norm:
                seen_norm.add(norm)
                ordered_resolved.append(resolved)

        # Resolve grounding chunks first so we never accept a hallucinated URL
        for uri in raw_urls[: self.config.max_grounded_candidates * 2]:
            add_resolved(uri)

        if suggested_url and is_safe_public_http_url(suggested_url):
            sug_norm = normalize_url(suggested_url)
            if sug_norm in seen_norm:
                # Promote model-picked URL to front
                ordered_resolved.sort(key=lambda u: 0 if normalize_url(u) == sug_norm else 1)
            elif canon and domain_matches(suggested_url, canon, self.config.multi_part_tlds):
                # Allow direct on-domain suggestion if it resolves cleanly via HTTP fetch later
                ordered_resolved.insert(0, suggested_url)

        return ordered_resolved[: self.config.max_grounded_candidates * 2]

    def validate_candidate(
        self,
        source: Dict[str, Any],
        target_year: int,
        evidence: Dict[str, Any],
        existing_years: List[int],
        existing_org_year_files: List[str],
    ) -> Dict[str, Any]:
        """Fail-closed evidence verification against actual fetched PDF/HTML content."""
        if not evidence.get("has_extractable_text"):
            return {
                "verdict": "REJECT",
                "confidence": 0.0,
                "reason": "No extractable text from fetched document.",
                "evidence_quote": "",
            }
        prompt = self.config.validation_prompt.format(
            org=source["org"],
            canonical_domain=source.get("canonical_domain") or "(unknown)",
            title=source["title"],
            year=target_year,
            existing_years=", ".join(str(y) for y in existing_years) or "none",
            existing_org_year_files=", ".join(existing_org_year_files) or "none",
            url=evidence["url"],
            url_type=evidence["url_type"],
            content_type=evidence["content_type"],
            actual_title=evidence.get("title", "(empty)"),
            pdf_metadata=evidence.get("pdf_metadata", "none"),
            excerpt=evidence.get("excerpt", "")[: self.config.max_excerpt_chars],
        )
        resp = self._call_with_fallback(prompt, self.config.validation_gen_cfg, use_grounding=False)
        if resp is None:
            return {"verdict": "REJECT", "confidence": 0.0, "reason": "Gemini validation failed (fail-closed).", "evidence_quote": ""}

        parsed = parse_json_object(getattr(resp, "text", "") or "")
        if not parsed:
            return {"verdict": "REJECT", "confidence": 0.0, "reason": "Unparseable Gemini JSON (fail-closed).", "evidence_quote": ""}

        # Enforce hard fail-closed invariants regardless of text verdict
        verdict = str(parsed.get("verdict", "REJECT")).upper()
        match_org = bool(parsed.get("match_org", False))
        detected_year = parsed.get("detected_year")
        is_recurring = bool(parsed.get("is_recurring_annual_report", False))
        is_dup = bool(parsed.get("is_duplicate", False))
        try:
            confidence = float(parsed.get("confidence", 0.0))
        except (TypeError, ValueError):
            confidence = 0.0

        accepted = (
            verdict == "ACCEPT"
            and match_org
            and detected_year == target_year
            and is_recurring
            and not is_dup
            and confidence >= self.config.min_confidence
        )
        parsed["accepted"] = accepted
        parsed["confidence"] = confidence
        if not accepted and verdict == "ACCEPT":
            parsed["verdict"] = "REJECT"
            parsed["reason"] = (
                f"Fail-closed gate blocked ACCEPT (match_org={match_org}, "
                f"detected_year={detected_year}, recurring={is_recurring}, "
                f"dup={is_dup}, confidence={confidence:.2f} < {self.config.min_confidence:.2f})"
            )
        return parsed


# ══════════════════════════════════════════════════════════════════════════════
# VIRUSTOTAL HASH LOOKUP (OPTIONAL, DIRECT PDF ONLY)
# ══════════════════════════════════════════════════════════════════════════════

class VirusTotalHashLookup:
    """Opportunistic VirusTotal v3 SHA-256 hash lookup using already-downloaded PDF hash."""

    def __init__(self, api_key: str, config: ConfigLoader) -> None:
        self.api_key = api_key
        self.base_url = config.vt_api_base_url.rstrip("/")
        self.user_agent = config.vt_user_agent
        self.rate_sleep = config.vt_rate_sleep
        self.timeout = config.http_timeout

    def lookup(self, sha256: str) -> Dict[str, Any]:
        report_url = f"https://www.virustotal.com/gui/file/{sha256}"
        try:
            resp = requests.get(
                f"{self.base_url}/files/{sha256}",
                headers={"x-apikey": self.api_key, "User-Agent": self.user_agent, "Accept": "application/json"},
                timeout=self.timeout,
            )
            if resp.status_code != 200:
                return {"status": "failed", "reason": f"HTTP {resp.status_code}", "sha256": sha256, "report_url": report_url, "verdict": ""}
            stats = resp.json().get("data", {}).get("attributes", {}).get("last_analysis_stats", {})
            mal = int(stats.get("malicious", 0))
            susp = int(stats.get("suspicious", 0))
            total = sum(int(v) for v in stats.values())
            verdict = "Malicious" if mal > 0 else "Suspicious" if susp > 0 else "Clean"
            return {
                "status": "success",
                "verdict": verdict,
                "malicious_count": mal,
                "suspicious_count": susp,
                "total_engines": total,
                "sha256": sha256,
                "report_url": report_url,
            }
        except requests.RequestException as exc:
            return {"status": "failed", "reason": str(exc)[:100], "sha256": sha256, "report_url": report_url, "verdict": ""}


# ══════════════════════════════════════════════════════════════════════════════
# GITHUB ISSUE CREATOR (PAGINATED DEDUP + MOBILE-FIRST TRIAGE CARD)
# ══════════════════════════════════════════════════════════════════════════════

class IssueCreator:
    """Creates concise, high-confidence mobile-ready triage issues with full paginated dedup."""

    API = "https://api.github.com"

    def __init__(self, token: str, repo: str, config: ConfigLoader) -> None:
        self.repo = repo
        self.config = config
        self.headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github.v3+json"}
        self._seen_urls: Optional[Set[str]] = None
        self._seen_stem_years: Optional[Set[Tuple[str, int]]] = None

    def _load_existing_issues(self) -> None:
        if self._seen_urls is not None and self._seen_stem_years is not None:
            return
        self._seen_urls = set()
        self._seen_stem_years = set()
        for state in ("open", "closed"):
            for page in range(1, 11):
                try:
                    resp = requests.get(
                        f"{self.API}/repos/{self.repo}/issues",
                        headers=self.headers,
                        params={
                            "state": state,
                            "labels": self.config.report_suggestion_label,
                            "per_page": 100,
                            "page": page,
                        },
                        timeout=self.config.http_timeout,
                    )
                    if resp.status_code != 200:
                        break
                    items = resp.json()
                    if not items:
                        break
                    for issue in items:
                        body = issue.get("body") or ""
                        title = issue.get("title") or ""
                        um = re.search(r"\|\s*\*\*URL\*\*\s*\|\s*([^|]+?)\s*\|", body)
                        if um:
                            self._seen_urls.add(url_fingerprint(um.group(1).strip()))
                        sm = re.search(r"\|\s*\*\*Series Stem\*\*\s*\|\s*`?([^`|]+?)`?\s*\|", body)
                        ym = re.search(r"\|\s*\*\*Year\*\*\s*\|\s*(\d{4})\s*\|", body)
                        if sm and ym:
                            self._seen_stem_years.add((sm.group(1).strip().lower(), int(ym.group(1))))
                        elif title:
                            tm = re.match(r"\[Report Discovery\]\s+(.+?)\s+(\d{4})\s+[—-]", title)
                            if tm:
                                self._seen_stem_years.add((tm.group(1).strip().lower(), int(tm.group(2))))
                    if len(items) < 100:
                        break
                except requests.RequestException:
                    break
        print(f"Issue dedup index: {len(self._seen_urls)} URL(s), {len(self._seen_stem_years)} series-year pair(s)")

    def is_duplicate(self, stem: str, org: str, target_year: int, url: str) -> bool:
        self._load_existing_issues()
        assert self._seen_urls is not None and self._seen_stem_years is not None
        if url_fingerprint(url) in self._seen_urls:
            return True
        if (stem.lower(), target_year) in self._seen_stem_years:
            return True
        return (org.lower(), target_year) in self._seen_stem_years

    def create(
        self,
        stem: str,
        source: Dict[str, Any],
        target_year: int,
        evidence: Dict[str, Any],
        ai_result: Dict[str, Any],
        existing_org_year_files: List[str],
        vt_result: Optional[Dict[str, Any]],
    ) -> Optional[int]:
        org = source["org"]
        title = source["title"]
        url = evidence["url"]
        url_type = evidence["url_type"]
        canon = source.get("canonical_domain") or ""
        matched = domain_matches(url, canon, self.config.multi_part_tlds) if canon else False
        domain_badge = (
            f"✅ `{canon}`" if matched else f"⚠️ No known canonical domain"
        )
        type_badge = "📥 Direct PDF" if url_type == FIND_PDF else "🔒 Landing Page (may need PDF upload)"
        existing_note = (
            f"\n| **Other {target_year} Org Files** | {', '.join(f'`{f}`' for f in existing_org_year_files)} |"
            if existing_org_year_files
            else ""
        )
        vt_section = ""
        if vt_result:
            if vt_result.get("status") == "success":
                v = vt_result["verdict"]
                icon = "❌" if v == "Malicious" else "⚠️" if v == "Suspicious" else "✅"
                vt_section = (
                    f"\n| **VirusTotal** | {icon} {v} ({vt_result['malicious_count'] + vt_result['suspicious_count']}/{vt_result['total_engines']}) "
                    f"— [Report]({vt_result['report_url']}) |"
                )
            else:
                vt_section = f"\n| **VirusTotal** | ⚠️ Lookup unavailable ({vt_result.get('reason', 'error')}) |"

        quote = str(ai_result.get("evidence_quote") or "").replace("\n", " ").strip()[:240]
        quote_block = f"\n**Verified Evidence Quote:**\n> {quote}\n" if quote else ""
        actual_title = str(evidence.get("title") or "").replace("|", " ").strip()[:180]
        issue_title = f"[Report Discovery] {org} {target_year} — {title}"

        body = (
            f"## 📄 Verified Report Discovery\n\n"
            f"| Field | Value |\n"
            f"|-------|-------|\n"
            f"| **Organization** | {org} |\n"
            f"| **Report** | {title} |\n"
            f"| **Year** | {target_year} |\n"
            f"| **Series Stem** | `{stem}` |\n"
            f"| **URL** | {url} |\n"
            f"| **Type** | {type_badge} |\n"
            f"| **Extracted Title** | {actual_title or '_(none)_'} |\n"
            f"| **Domain Check** | {domain_badge} |\n"
            f"| **AI Confidence** | {ai_result['confidence']:.0%} ({ai_result.get('reason', '')[:140]}) |"
            f"{existing_note}"
            f"{vt_section}\n"
            f"{quote_block}\n"
            f"---\n"
            f"### 📋 Quick Triage\n"
            f"Check one box to act immediately from mobile:\n"
            f"- [ ] **Accept** (add to repo)\n"
            f"- [ ] **Wrong Report / Year** (reject URL)\n"
            f"- [ ] **Already in Repo** (duplicate)\n"
            f"- [ ] **Stop Tracking** (pause this series)\n\n"
            f"---\n"
            f"*Auto-discovered by Discovery v2 (Hub check + Gemini Google Search grounding).*"
        )

        labels = list(self.config.issue_labels.get("base", [self.config.report_suggestion_label, "automated"]))
        labels.append(
            self.config.issue_labels.get("direct_pdf", "direct-pdf")
            if url_type == FIND_PDF
            else self.config.issue_labels.get("landing_page", "gated-report")
        )
        if vt_result and vt_result.get("verdict") == "Suspicious":
            labels.append(self.config.issue_labels.get("suspicious_pdf", "suspicious-pdf"))

        try:
            resp = requests.post(
                f"{self.API}/repos/{self.repo}/issues",
                headers=self.headers,
                json={"title": issue_title, "body": body, "labels": labels},
                timeout=self.config.http_timeout,
            )
            if resp.status_code == 201:
                num = int(resp.json().get("number", 0))
                print(f"  ✓ Created issue #{num}: {issue_title}")
                self._load_existing_issues()
                assert self._seen_urls is not None and self._seen_stem_years is not None
                self._seen_urls.add(url_fingerprint(url))
                self._seen_stem_years.add((stem.lower(), target_year))
                return num
            print(f"  ! Issue creation failed: HTTP {resp.status_code} {resp.text[:160]}", file=sys.stderr)
            return None
        except requests.RequestException as exc:
            print(f"  ! Issue creation error: {exc}", file=sys.stderr)
            return None


# ══════════════════════════════════════════════════════════════════════════════
# TASK SELECTION & ORCHESTRATION
# ══════════════════════════════════════════════════════════════════════════════

def select_due_tasks(
    config: ConfigLoader,
    inventory: RepoInventory,
    state: DiscoveryState,
    today: date,
) -> List[Dict[str, Any]]:
    """Selects active recurring series missing recent editions and past cooldown."""
    tasks: List[Dict[str, Any]] = []
    for stem, source in config.sources.items():
        if str(source.get("status", "active")).lower() != "active":
            continue
        for gap in range(0, config.max_gap_years + 1):
            target_year = today.year - gap
            if inventory.has_series_year(stem, target_year):
                continue
            if state.is_series_year_closed(stem, target_year):
                continue
            tier = TIER_CURRENT if gap == 0 else TIER_STALE
            if not state.is_source_due(stem, tier, today):
                continue
            existing_yrs = inventory.existing_years(stem) or list(source.get("existing_years", []))
            if not existing_yrs:
                continue
            tasks.append(
                {
                    "stem": stem,
                    "source": source,
                    "target_year": target_year,
                    "tier": tier,
                    "existing_years": existing_yrs,
                    "last_checked": state.data["last_checked"].get(stem, ""),
                }
            )
            # Check at most one missing year per series per run (newest first)
            break

    # Prioritize CURRENT year, then least-recently-checked series (never-checked first)
    tier_rank = {TIER_CURRENT: 0, TIER_STALE: 1}
    tasks.sort(key=lambda t: (tier_rank[t["tier"]], t["last_checked"], t["stem"].lower()))
    return tasks


def emit_telemetry(stats: Dict[str, int], tier_counts: Dict[str, int]) -> None:
    print(f"DISCOVERY_TASKS={stats['tasks_run']}")
    print(f"DISCOVERY_CREATED={stats['issues_created']}")
    print(f"DISCOVERY_SUPPRESSED={stats['rejected_gates'] + stats['rejected_ai']}")
    print(f"DISCOVERY_SKIPPED={stats['issues_skipped']}")
    print(f"DISCOVERY_PDF_FINDS={stats['pdf_finds']}")
    print(f"DISCOVERY_LANDING_FINDS={stats['landing_finds']}")
    print(f"DISCOVERY_TIER_CURRENT={tier_counts[TIER_CURRENT]}")
    print(f"DISCOVERY_TIER_STALE={tier_counts[TIER_STALE]}")
    print("DISCOVERY_TIER_OLD=0")
    print(f"DISCOVERY_VT_CLEAN={stats['vt_clean']}")
    print(f"DISCOVERY_VT_SUSPICIOUS={stats['vt_suspicious']}")
    print(f"DISCOVERY_VT_MALICIOUS={stats['vt_malicious']}")
    print(f"DISCOVERY_HUB_HITS={stats['hub_hits']}")
    print(f"DISCOVERY_GROUNDED_SEARCHES={stats['grounded_searches']}")
    print(f"DISCOVERY_REJECTED_GATES={stats['rejected_gates']}")
    print(f"DISCOVERY_REJECTED_AI={stats['rejected_ai']}")
    print(f"DISCOVERY_EXACT_DUPS={stats['exact_dups']}")
    print(f"DISCOVERY_QUOTA_EXHAUSTED={stats.get('quota_exhausted', 0)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Security Report Discovery v2")
    parser.add_argument("--artifacts-dir", default=".github/artifacts")
    parser.add_argument("--max-discoveries", type=int, default=None)
    parser.add_argument("--date", default=None, help="Override date for deterministic testing (YYYY-MM-DD)")
    parser.add_argument("--dry-run", action="store_true", help="Plan due tasks without calling APIs or writing state")
    parser.add_argument("--exit-zero-on-quota", action="store_true", help="Exit 0 on quota exhaustion while preserving state and telemetry")
    args = parser.parse_args()

    today = date.fromisoformat(args.date) if args.date else date.today()
    print("=" * 70)
    print(f"Security Report Discovery v2 — {today.isoformat()}")
    print("=" * 70)

    config = ConfigLoader(args.artifacts_dir)
    max_issues = args.max_discoveries if args.max_discoveries is not None else config.max_issues

    inventory = RepoInventory(config.pdf_root)
    state = DiscoveryState(config.state_path, config.state_data, config)
    due_tasks = select_due_tasks(config, inventory, state, today)
    tasks_to_run = due_tasks[: config.max_sources_per_run]

    print(f"Active tracked sources: {sum(1 for s in config.sources.values() if s.get('status', 'active') == 'active')}")
    print(f"Due tasks today: {len(due_tasks)} (capped at {len(tasks_to_run)})")
    print(f"Max issues/run: {max_issues} | Min AI confidence: {config.min_confidence:.2f}")

    stats = {
        "tasks_run": 0,
        "hub_hits": 0,
        "grounded_searches": 0,
        "rejected_gates": 0,
        "rejected_ai": 0,
        "exact_dups": 0,
        "issues_created": 0,
        "issues_skipped": 0,
        "pdf_finds": 0,
        "landing_finds": 0,
        "vt_clean": 0,
        "vt_suspicious": 0,
        "vt_malicious": 0,
    }
    tier_counts = {TIER_CURRENT: 0, TIER_STALE: 0}

    if args.dry_run:
        print("\n[DRY RUN] Due tasks preview:")
        for t in tasks_to_run:
            print(f"  - [{t['tier']}] {t['stem']} -> {t['target_year']} (domain={t['source'].get('canonical_domain') or 'none'})")
        emit_telemetry(stats, tier_counts)
        return EXIT_SUCCESS

    if not tasks_to_run:
        print("\n⊘ No recurring series due for discovery today.")
        emit_telemetry(stats, tier_counts)
        return EXIT_SUCCESS

    gh_token = (os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or "").strip()
    repo = os.environ.get("GITHUB_REPOSITORY", "").strip()
    if not gh_token or not repo:
        print("ERROR: GH_TOKEN and GITHUB_REPOSITORY are required.", file=sys.stderr)
        return EXIT_ERROR

    gemini = GeminiGroundedClient(config)
    fetcher = HttpFetcher(config)
    creator = IssueCreator(gh_token, repo, config)
    vt_key = os.environ.get("VIRUS_TOTAL_API_KEY", "").strip()
    vt_lookup = VirusTotalHashLookup(vt_key, config) if vt_key else None

    exit_code = EXIT_SUCCESS
    try:
        for idx, task in enumerate(tasks_to_run, 1):
            if stats["issues_created"] >= max_issues:
                print(f"\n⊘ Issue limit ({max_issues}) reached — stopping.")
                break

            stem = task["stem"]
            source = task["source"]
            target_year = task["target_year"]
            tier = task["tier"]
            canon = (source.get("canonical_domain") or "").strip()
            existing_org_files = inventory.org_files_in_year(source.get("org_slug", ""), target_year)

            print(f"\n[{idx}/{len(tasks_to_run)}] {source['org']} — {source['title']} ({target_year}) [{tier}]")
            stats["tasks_run"] += 1
            tier_counts[tier] += 1

            # Tier 1: Direct hub fetch & predictive year-swap probe
            candidate_urls = fetcher.discover_hub_candidates(source, target_year)
            used_tier = "hub" if candidate_urls else "grounded"
            if candidate_urls:
                print(f"  Tier 1 (Hub): {len(candidate_urls)} candidate(s)")
            else:
                print("  Tier 2 (Gemini Google Search grounding)...")
                stats["grounded_searches"] += 1
                candidate_urls = gemini.grounded_search(source, target_year, fetcher)
                print(f"  Tier 2 returned {len(candidate_urls)} grounded candidate(s)")

            def evaluate_urls(urls: List[str], origin: str) -> bool:
                for cand_url in urls:
                    if not is_safe_public_http_url(cand_url):
                        stats["rejected_gates"] += 1
                        continue
                    if is_domain_blocked(cand_url, config.blocked_domains, config.multi_part_tlds):
                        print(f"    ✗ Blocked domain: {cand_url[:80]}")
                        stats["rejected_gates"] += 1
                        continue
                    bad_pat = is_path_rejected(cand_url, config.rejected_path_patterns)
                    if bad_pat:
                        print(f"    ✗ Rejected path '{bad_pat}': {cand_url[:80]}")
                        stats["rejected_gates"] += 1
                        continue
                    if is_bare_homepage(cand_url):
                        print(f"    ✗ Bare homepage: {cand_url[:80]}")
                        stats["rejected_gates"] += 1
                        continue
                    if canon and not domain_matches(cand_url, canon, config.multi_part_tlds):
                        print(f"    ✗ Domain mismatch (expected {canon}): {cand_url[:80]}")
                        stats["rejected_gates"] += 1
                        continue
                    conflict_yrs = has_conflicting_url_year(cand_url, target_year)
                    if conflict_yrs:
                        print(f"    ✗ Conflicting year(s) {conflict_yrs} in URL: {cand_url[:80]}")
                        stats["rejected_gates"] += 1
                        continue
                    suppressed = state.is_url_suppressed(cand_url, today)
                    if suppressed:
                        print(f"    ⊘ Suppressed ({suppressed}): {cand_url[:80]}")
                        stats["issues_skipped"] += 1
                        continue
                    if creator.is_duplicate(stem, source["org"], target_year, cand_url):
                        print(f"    ⊘ Already in GitHub issues: {cand_url[:80]}")
                        stats["issues_skipped"] += 1
                        continue

                    evidence, fetch_err = fetcher.fetch_evidence(cand_url)
                    if not evidence:
                        print(f"    ✗ Fetch failed ({fetch_err}): {cand_url[:80]}")
                        stats["rejected_gates"] += 1
                        continue

                    # Re-check resolved URL against domain & year gates after redirects
                    resolved_url = evidence["url"]
                    if canon and not domain_matches(resolved_url, canon, config.multi_part_tlds):
                        print(f"    ✗ Redirect left canonical domain ({canon}): {resolved_url[:80]}")
                        stats["rejected_gates"] += 1
                        continue
                    if evidence["url_type"] == FIND_PDF:
                        dup_name = inventory.duplicate_file_for_hash(evidence["sha256"])
                        if dup_name:
                            print(f"    ⊘ Exact SHA-256 duplicate of existing PDF '{dup_name}'")
                            state.record_seen(resolved_url, "exact_pdf_duplicate", stem, target_year)
                            stats["exact_dups"] += 1
                            continue

                    ai_result = gemini.validate_candidate(
                        source, target_year, evidence, task["existing_years"], existing_org_files
                    )
                    if not ai_result.get("accepted"):
                        print(f"    ✗ AI rejected ({ai_result.get('confidence', 0):.0%}): {ai_result.get('reason', '')[:120]}")
                        state.record_seen(resolved_url, "ai_rejected", stem, target_year)
                        stats["rejected_ai"] += 1
                        continue

                    vt_result: Optional[Dict[str, Any]] = None
                    if evidence["url_type"] == FIND_PDF and vt_lookup:
                        time.sleep(vt_lookup.rate_sleep)
                        vt_result = vt_lookup.lookup(evidence["sha256"])
                        if vt_result.get("status") == "success":
                            verdict = vt_result["verdict"]
                            if verdict == "Clean":
                                stats["vt_clean"] += 1
                            elif verdict == "Suspicious":
                                stats["vt_suspicious"] += 1
                            elif verdict == "Malicious":
                                stats["vt_malicious"] += 1
                                state.record_seen(resolved_url, "vt_malicious", stem, target_year)
                                print("    ❌ VT flagged Malicious — suppressing issue creation.")
                                continue

                    issue_num = creator.create(
                        stem, source, target_year, evidence, ai_result, existing_org_files, vt_result
                    )
                    if issue_num:
                        state.record_seen(resolved_url, "issue_created", stem, target_year, issue_num)
                        stats["issues_created"] += 1
                        if origin == "hub":
                            stats["hub_hits"] += 1
                        if evidence["url_type"] == FIND_PDF:
                            stats["pdf_finds"] += 1
                        else:
                            stats["landing_finds"] += 1
                        return True
                    stats["issues_skipped"] += 1
                return False

            found = evaluate_urls(candidate_urls, used_tier)
            if not found and used_tier == "hub":
                print("  Tier 1 yielded no verified candidate — falling back to Tier 2 (grounded search)...")
                stats["grounded_searches"] += 1
                grounded_urls = gemini.grounded_search(source, target_year, fetcher)
                print(f"  Tier 2 returned {len(grounded_urls)} grounded candidate(s)")
                evaluate_urls(grounded_urls, "grounded")

            # Mark checked only after full evaluation succeeds without quota abort
            state.mark_checked(stem, today)
            time.sleep(config.rate_limit_sleep)

    except QuotaExhaustedError as exc:
        stats["quota_exhausted"] = 1
        print("QUOTA_EXHAUSTED=true")
        print(f"\n⚠ {exc} — stopping cleanly and saving progress (current source left unchecked).", file=sys.stderr)
        exit_code = EXIT_SUCCESS if args.exit_zero_on_quota else EXIT_QUOTA_EXHAUSTED
    finally:
        state.save()
        emit_telemetry(stats, tier_counts)

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
