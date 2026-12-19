"""
Operational Purpose:
    Deterministically applies human issue triage verdicts to discovery-state.json and
    discovery-sources.json (no LLM feedback learner). Records rejected URLs, closes
    accepted or duplicate series/years, and pauses series marked 'stop_tracking'.

Required Environment Variables:
    ISSUE: GitHub issue number being triaged.
    OUTCOME: Triage verdict ('true_positive', 'wrong_report', 'duplicate', 'stop_tracking').
    GH_TOKEN: GitHub token for fetching issue body via gh CLI.

Outputs:
    .github/artifacts/discovery-state.json: Updated seen/rejected URLs and closed series/years.
    .github/artifacts/discovery-sources.json: Updated series status when paused.

JSON Artifact Dependencies:
    .github/artifacts/workflow-config.json (workflow.issue_triage)
    .github/artifacts/discovery-state.json
    .github/artifacts/discovery-sources.json
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlencode, urlparse, urlunparse

from typing import Any, Dict, Tuple

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

_TRACKING_PARAM_PREFIXES = ("utm_", "fbclid", "gclid", "mc_cid", "mc_eid", "ref")


class TriageStateConfigLoader:
    """Loads triage artifact paths from workflow-config.json with fail-fast validation."""

    def __init__(self, artifacts_dir: str = ".github/artifacts") -> None:
        self.config_path = Path(artifacts_dir) / "workflow-config.json"
        if not self.config_path.exists():
            raise FileNotFoundError(f"Missing required artifact: '{self.config_path}'.")
        with open(self.config_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        triage = data.get("workflow", {}).get("issue_triage")
        if not isinstance(triage, dict):
            raise KeyError(f"Missing 'workflow.issue_triage' in '{self.config_path}'.")
        self.state_path = Path(triage["state_artifact_path"])
        self.sources_path = Path(triage["sources_artifact_path"])


def normalize_url(url: str) -> str:
    parsed = urlparse(url.strip())
    scheme = parsed.scheme.lower() if parsed.scheme else "https"
    host = parsed.netloc.lower().strip()
    if host.startswith("www."):
        host = host[4:]
    qs = [
        (k, v)
        for k, v in parse_qsl(parsed.query, keep_blank_values=False)
        if not any(k.lower().startswith(p) for p in _TRACKING_PARAM_PREFIXES)
    ]
    path = re.sub(r"/+", "/", unquote(parsed.path)).rstrip("/")
    return urlunparse((scheme, host, path, "", urlencode(sorted(qs)), ""))


def url_fingerprint(url: str) -> str:
    return hashlib.sha256(normalize_url(url).encode("utf-8")).hexdigest()[:16]


def parse_issue_metadata(body: str) -> Tuple[str, str, str, int]:
    """Returns (url, org, stem, year) extracted from the discovery issue Markdown table."""
    def field(label: str) -> str:
        m = re.search(rf"\|\s*\*\*{re.escape(label)}\*\*\s*\|\s*`?([^`|]+?)`?\s*\|", body)
        return m.group(1).strip() if m else ""

    url = field("URL")
    org = field("Organization")
    stem = field("Series Stem")
    yr_s = field("Year")
    year = int(yr_s) if yr_s.isdigit() else 0
    return url, org, stem, year


def apply_triage_update(
    state: Dict[str, Any],
    sources: Dict[str, Any],
    issue_number: int,
    outcome: str,
    url: str,
    org: str,
    stem: str,
    year: int,
) -> Tuple[bool, bool]:
    """Applies outcome deterministically. Returns (state_changed, sources_changed)."""
    now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    state_changed = False
    sources_changed = False

    state.setdefault("seen_urls", {})
    state.setdefault("rejected_urls", {})
    state.setdefault("closed_series_years", {})

    if url:
        fp = url_fingerprint(url)
        state["seen_urls"][fp] = {
            "url": normalize_url(url)[:300],
            "outcome": outcome,
            "series_stem": stem,
            "target_year": year,
            "issue_number": issue_number,
            "recorded_at": now,
        }
        state_changed = True
        if outcome in ("wrong_report", "false_positive", "mismatch"):
            state["rejected_urls"][fp] = {
                "url": normalize_url(url)[:300],
                "reason": outcome,
                "series_stem": stem,
                "target_year": year,
                "issue_number": issue_number,
                "recorded_at": now,
            }

    if stem and year and outcome in ("true_positive", "duplicate"):
        closed = state["closed_series_years"].setdefault(stem, [])
        if year not in closed:
            closed.append(year)
            closed.sort()
            state_changed = True

    if outcome == "stop_tracking" and stem:
        src_map = sources.get("sources", {})
        if stem in src_map and src_map[stem].get("status") != "paused":
            src_map[stem]["status"] = "paused"
            src_map[stem]["paused_at"] = now
            src_map[stem]["paused_by_issue"] = issue_number
            sources_changed = True
            print(f"✓ Paused tracking for series '{stem}'.")
        elif stem not in src_map:
            print(f"ℹ️ Series '{stem}' not present in discovery-sources.json (no status update).")

    if state_changed:
        state["last_updated"] = now
    return state_changed, sources_changed


def fetch_issue_body(issue_number: str) -> str:
    res = subprocess.run(
        ["gh", "issue", "view", str(issue_number), "--json", "body", "-q", ".body"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if res.returncode != 0:
        raise RuntimeError(f"Failed to fetch issue #{issue_number}: {res.stderr.strip()}")
    return res.stdout


def main() -> int:
    issue_str = os.environ.get("ISSUE", "").strip()
    outcome = os.environ.get("OUTCOME", "").strip()
    if not issue_str or not outcome:
        print("ERROR: ISSUE and OUTCOME environment variables are required.", file=sys.stderr)
        return 1

    cfg = TriageStateConfigLoader()
    if not cfg.state_path.exists():
        raise FileNotFoundError(f"Missing state artifact: '{cfg.state_path}'.")
    if not cfg.sources_path.exists():
        raise FileNotFoundError(f"Missing sources artifact: '{cfg.sources_path}'.")

    body = fetch_issue_body(issue_str)
    url, org, stem, year = parse_issue_metadata(body)

    with open(cfg.state_path, "r", encoding="utf-8") as f:
        state = json.load(f)
    with open(cfg.sources_path, "r", encoding="utf-8") as f:
        sources = json.load(f)

    state_changed, sources_changed = apply_triage_update(
        state, sources, int(issue_str), outcome, url, org, stem, year
    )

    if state_changed:
        with open(cfg.state_path, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"✓ Updated {cfg.state_path.as_posix()} for issue #{issue_str} ({outcome}).")

    if sources_changed:
        with open(cfg.sources_path, "w", encoding="utf-8") as f:
            json.dump(sources, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"✓ Updated {cfg.sources_path.as_posix()} for issue #{issue_str} ({outcome}).")

    return 0


if __name__ == "__main__":
    sys.exit(main())
