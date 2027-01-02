"""
Operational Purpose:
    Resolves authoritative official report landing page URLs for readme-updater.py using
    Gemini Google Search grounding (replacing the deprecated Google Custom Search JSON API).
    Implements two-phase domain-anchored search, grounding redirect resolution, and
    URL scoring heuristics driven entirely by google-search-config.json and ai-models.json.

Required Environment Variables:
    GEMINI_API_KEY: Gemini API key for Google Search grounding.

Outputs:
    Structured search results containing resolved URL, title, snippet, and score matching.

JSON Artifact Dependencies:
    .github/artifacts/google-search-config.json (google_search)
    .github/artifacts/ai-models.json (task_models.discovery, configurations.discovery_search)
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.parse
from pathlib import Path

import requests

try:
    from google import genai
    from google.genai import types as genai_types
except ImportError:
    genai = None
    genai_types = None

from typing import Any, Dict, List, Optional, Tuple

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


class ConfigLoader:
    """Loads grounded URL search settings from google-search-config.json and ai-models.json."""

    CONFIG_FILE = "google-search-config.json"

    def __init__(self, artifacts_dir: str = ".github/artifacts", mode: str = "report_url") -> None:
        self.artifacts_dir = Path(artifacts_dir)
        self.mode = mode

        raw = self._load_json(self.CONFIG_FILE)
        cfg = raw.get("google_search")
        if not isinstance(cfg, dict):
            raise KeyError(f"Missing 'google_search' section in '{self.CONFIG_FILE}'.")

        for key in (
            "env_api_key",
            "url_search_prompt_path",
            "request_timeout_seconds",
            "rate_limit_sleep_seconds",
            "retry_policy",
            "modes",
        ):
            if key not in cfg:
                raise KeyError(f"Missing required key '{key}' in 'google_search' of '{self.CONFIG_FILE}'.")

        self.env_api_key = str(cfg["env_api_key"])
        self.prompt_path = Path(cfg["url_search_prompt_path"])
        if not self.prompt_path.exists():
            raise FileNotFoundError(f"Search prompt not found: '{self.prompt_path}'.")
        self.prompt_template = self.prompt_path.read_text(encoding="utf-8")

        self.request_timeout = int(cfg["request_timeout_seconds"])
        self.rate_limit_sleep = float(cfg["rate_limit_sleep_seconds"])

        retry = cfg["retry_policy"]
        self.max_retries = int(retry["max_attempts"])
        self.initial_delay = float(retry["initial_delay_seconds"])
        self.backoff_mult = float(retry["backoff_multiplier"])
        self.max_delay = float(retry["max_delay_seconds"])

        modes = cfg["modes"]
        if mode not in modes:
            raise ValueError(f"Unknown search mode '{mode}'. Available: {', '.join(modes.keys())}")
        mode_cfg = modes[mode]
        if "query_templates" in mode_cfg:
            self.query_templates = list(mode_cfg["query_templates"])
        elif "query_template" in mode_cfg:
            self.query_templates = [str(mode_cfg["query_template"])]
        else:
            raise KeyError(f"Missing query_templates/query_template in mode '{mode}'.")

        self.num_results = int(mode_cfg["num_results"])
        self.skip_domains: List[str] = [str(d).lower() for d in mode_cfg.get("skip_domains", [])]
        self.landing_page_indicators: List[str] = list(mode_cfg.get("landing_page_indicators", []))
        self.press_release_indicators: List[str] = list(mode_cfg.get("press_release_indicators", []))
        self.blog_indicators: List[str] = list(mode_cfg.get("blog_indicators", []))

        scoring = mode_cfg.get("scoring", {})
        self.score_org_in_link = int(scoring.get("org_in_link", 0))
        self.score_year_in_link = int(scoring.get("year_in_link", 0))
        self.score_report_in_link = int(scoring.get("report_in_link", 0))
        self.score_year_in_title = int(scoring.get("year_in_title", 0))
        self.score_org_in_title = int(scoring.get("org_in_title", 0))
        self.score_landing_indicator_bonus = int(scoring.get("landing_indicator_bonus", 0))
        self.score_press_release_penalty = int(scoring.get("press_release_penalty", 0))
        self.score_blog_penalty = int(scoring.get("blog_penalty", 0))
        self.score_org_domain_match_bonus = int(scoring.get("org_domain_match_bonus", 0))
        self.score_off_domain_penalty = int(scoring.get("off_domain_penalty", 0))
        self.score_title_word_overlap_bonus = int(scoring.get("title_word_overlap_bonus", 0))
        self.score_short_path_penalty = int(scoring.get("short_path_penalty", 0))
        self.score_short_path_threshold = int(scoring.get("short_path_threshold", 3))
        self.score_toplevel_domain_penalty = int(scoring.get("toplevel_domain_penalty", 0))
        self.score_existing_domain_match_bonus = int(scoring.get("existing_domain_match_bonus", 0))
        self.score_existing_subdomain_match_bonus = int(scoring.get("existing_subdomain_match_bonus", 0))
        self.score_min_accept = int(scoring.get("min_accept_score", 0))

        aim = self._load_json("ai-models.json")
        task_models = aim.get("task_models", {}).get("discovery")
        if not isinstance(task_models, dict) or not task_models.get("primary"):
            raise KeyError("Missing 'task_models.discovery.primary' in 'ai-models.json'.")
        self.models: List[str] = [
            m for m in (task_models.get("primary"), task_models.get("secondary"), task_models.get("tertiary")) if m
        ]
        configs = aim.get("configurations", {})
        self.gen_cfg: Dict[str, Any] = configs.get("discovery_search") or configs.get("default") or {}

    def _load_json(self, filename: str) -> Dict[str, Any]:
        path = self.artifacts_dir / filename
        if not path.exists():
            raise FileNotFoundError(f"Required artifact '{filename}' not found at '{path}'.")
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)


def _extract_registered_domain(url: str) -> str:
    try:
        host = (urllib.parse.urlparse(url).hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        parts = host.split(".")
        return ".".join(parts[-2:]) if len(parts) >= 2 else host
    except Exception:
        return ""


def _extract_full_host(url: str) -> str:
    try:
        host = (urllib.parse.urlparse(url).hostname or "").lower()
        return host[4:] if host.startswith("www.") else host
    except Exception:
        return ""


def _is_toplevel_domain(url: str) -> bool:
    if not url:
        return True
    try:
        path = urllib.parse.urlparse(url).path.strip("/")
        if len(path) < 3:
            return True
        return bool(re.match(r"^[a-z]{2}(-[a-z]{2,4})?$", path.lower()))
    except Exception:
        return False


def _parse_json_object(raw_text: str) -> Optional[Dict[str, Any]]:
    if not raw_text:
        return None
    cleaned = re.sub(r"^```(?:json)?\s*", "", raw_text.strip(), flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        obj = json.loads(cleaned)
        return obj if isinstance(obj, dict) else None
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
        if not m:
            return None
        try:
            obj = json.loads(m.group(0))
            return obj if isinstance(obj, dict) else None
        except json.JSONDecodeError:
            return None


class GoogleSearchClient:
    """Executes grounded URL search via Gemini Google Search tool with legacy scoring compatibility."""

    def __init__(self, config: ConfigLoader) -> None:
        self.config = config
        self.api_key = os.environ.get(config.env_api_key, "").strip()
        self._available = bool(self.api_key and genai is not None and genai_types is not None)
        self.client = genai.Client(api_key=self.api_key) if self._available else None
        if not self._available:
            print(f"⚠ Gemini grounded search unavailable (need {config.env_api_key} and google-genai).")

    def is_available(self) -> bool:
        return self._available

    def build_query(self, query_record: Dict[str, Any], template_str: str, site_domain: str = "") -> str:
        clean_title = str(query_record.get("title", "")).replace("-", " ").replace("_", " ")
        q = (
            template_str.replace("{organization}", str(query_record.get("organization", "")))
            .replace("{title}", clean_title)
            .replace("{year}", str(query_record.get("year", "")))
            .replace("{query}", str(query_record.get("query", "")))
            .strip()
        )
        return f"site:{site_domain} {q}" if site_domain else q

    def _resolve_redirect(self, url: str) -> str:
        if "vertexaisearch.cloud.google.com" not in url:
            return url
        try:
            resp = requests.head(
                url,
                allow_redirects=True,
                timeout=self.config.request_timeout,
                headers={"User-Agent": "Mozilla/5.0 (compatible; awesome-annual-security-reports/2.0)"},
            )
            final = resp.url or url
            if "vertexaisearch.cloud.google.com" in final or resp.status_code in (403, 405):
                resp = requests.get(url, allow_redirects=True, timeout=self.config.request_timeout, stream=True)
                final = resp.url or url
                resp.close()
            return final
        except requests.RequestException:
            return ""

    def _call_grounded(self, query: str, query_record: Dict[str, Any], site_domain: str = "") -> Optional[List[Dict[str, Any]]]:
        if not self._available or self.client is None or genai_types is None:
            return None
        prompt = self.config.prompt_template.format(
            query=query,
            site_domain=site_domain,
            organization=query_record.get("organization", ""),
            title=query_record.get("title", ""),
            year=query_record.get("year", ""),
        )
        include_thinking = True
        for model_name in self.config.models:
            delay = self.config.initial_delay
            for attempt in range(1, self.config.max_retries + 1):
                try:
                    kwargs: Dict[str, Any] = {
                        "temperature": float(self.config.gen_cfg.get("temperature", 0.0)),
                        "top_p": float(self.config.gen_cfg.get("top_p", 0.95)),
                        "max_output_tokens": int(self.config.gen_cfg.get("max_output_tokens", 1024)),
                        "tools": [genai_types.Tool(google_search=genai_types.GoogleSearch())],
                    }
                    if (
                        include_thinking
                        and "thinking_budget" in self.config.gen_cfg
                        and hasattr(genai_types, "ThinkingConfig")
                    ):
                        kwargs["thinking_config"] = genai_types.ThinkingConfig(
                            thinking_budget=int(self.config.gen_cfg["thinking_budget"])
                        )
                    resp = self.client.models.generate_content(
                        model=model_name,
                        contents=prompt,
                        config=genai_types.GenerateContentConfig(**kwargs),
                    )
                    items: List[Dict[str, Any]] = []
                    seen: set = set()
                    parsed = _parse_json_object(getattr(resp, "text", "") or "")
                    if parsed and isinstance(parsed.get("results"), list):
                        for r in parsed["results"]:
                            if isinstance(r, dict) and r.get("url"):
                                resolved = self._resolve_redirect(str(r["url"]).strip())
                                if resolved and resolved not in seen:
                                    seen.add(resolved)
                                    items.append(
                                        {
                                            "link": resolved,
                                            "title": str(r.get("title", "")),
                                            "snippet": str(r.get("snippet", "")),
                                        }
                                    )
                    candidates = getattr(resp, "candidates", None) or []
                    if candidates:
                        gm = getattr(candidates[0], "grounding_metadata", None)
                        for chunk in getattr(gm, "grounding_chunks", None) or []:
                            web = getattr(chunk, "web", None)
                            uri = getattr(web, "uri", "") if web else ""
                            title = getattr(web, "title", "") if web else ""
                            if not uri:
                                continue
                            resolved = self._resolve_redirect(uri)
                            if resolved and resolved not in seen:
                                seen.add(resolved)
                                items.append({"link": resolved, "title": str(title), "snippet": ""})
                    return items[: self.config.num_results]
                except Exception as exc:
                    err_l = str(exc).lower()
                    if include_thinking and "thinking" in err_l and ("invalid" in err_l or "unsupported" in err_l or "400" in err_l):
                        include_thinking = False
                        continue
                    if "429" in err_l or "quota" in err_l or "resource_exhausted" in err_l:
                        err_preview = " ".join(str(exc).split())[:240]
                        print(f"  ! Grounded search quota hit on {model_name} ({err_preview}); trying fallback.")
                        break
                    if attempt < self.config.max_retries:
                        time.sleep(delay)
                        delay = min(delay * self.config.backoff_mult, self.config.max_delay)
                    else:
                        print(f"  ! Grounded search failed on {model_name}: {str(exc)[:100]}")
        return None

    def _score_item(
        self,
        item: Dict[str, Any],
        query_record: Dict[str, Any],
        existing_host: str = "",
        existing_reg_domain: str = "",
    ) -> int:
        cfg = self.config
        link = item.get("link", "").lower()
        title_txt = item.get("title", "").lower()
        org_lower = str(query_record.get("organization", "")).lower()
        year_str = str(query_record.get("year", ""))

        for domain in cfg.skip_domains:
            if domain in link:
                return -1

        score = 0
        if org_lower and org_lower in link:
            score += cfg.score_org_in_link
        if year_str and year_str in link:
            score += cfg.score_year_in_link
        if "report" in link:
            score += cfg.score_report_in_link
        if year_str and year_str in title_txt:
            score += cfg.score_year_in_title
        if org_lower and org_lower in title_txt:
            score += cfg.score_org_in_title

        parsed = urllib.parse.urlparse(item.get("link", ""))
        path = parsed.path.strip("/")
        path_lower = f"/{path.lower()}/" if path else "/"

        if cfg.score_short_path_penalty and len(path) < cfg.score_short_path_threshold:
            score += cfg.score_short_path_penalty
        if cfg.score_toplevel_domain_penalty and not path:
            score += cfg.score_toplevel_domain_penalty
        if any(ind in path_lower for ind in cfg.landing_page_indicators):
            score += cfg.score_landing_indicator_bonus
        if any(ind in path_lower for ind in cfg.press_release_indicators):
            score += cfg.score_press_release_penalty
        if any(ind in path_lower for ind in cfg.blog_indicators):
            score += cfg.score_blog_penalty

        title_raw = str(query_record.get("title", ""))
        if title_raw and cfg.score_title_word_overlap_bonus:
            stop_words = {"the", "and", "for", "with", "from", "report", "annual", "security"}
            tokens = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in title_raw.split()]
            tokens = [t for t in tokens if len(t) >= 2 and t not in stop_words]
            if tokens and sum(1 for t in tokens if t in path_lower) >= max(1, len(tokens) // 2):
                score += cfg.score_title_word_overlap_bonus

        result_host = _extract_full_host(item.get("link", ""))
        result_reg_domain = _extract_registered_domain(item.get("link", ""))
        org_slug = re.sub(r"[^a-z0-9]", "", org_lower)

        if existing_host and cfg.score_existing_domain_match_bonus:
            if result_host == existing_host:
                score += cfg.score_existing_domain_match_bonus
            elif existing_reg_domain and result_reg_domain == existing_reg_domain:
                score += cfg.score_existing_subdomain_match_bonus
            else:
                score += cfg.score_off_domain_penalty
        elif org_slug and cfg.score_org_domain_match_bonus:
            if org_slug in result_host or org_slug in result_reg_domain:
                score += cfg.score_org_domain_match_bonus
            else:
                score += cfg.score_off_domain_penalty

        return score

    def _is_acceptable(self, score: int) -> bool:
        return score >= self.config.score_min_accept if self.config.score_min_accept > 0 else score >= 0

    def _pick_best(
        self,
        items: List[Dict[str, Any]],
        query_record: Dict[str, Any],
        existing_host: str = "",
        existing_reg_domain: str = "",
    ) -> Tuple[int, Optional[Dict[str, Any]]]:
        scored = [
            (self._score_item(item, query_record, existing_host, existing_reg_domain), item)
            for item in items
        ]
        scored.sort(key=lambda x: (x[0], not _is_toplevel_domain(x[1].get("link", ""))), reverse=True)
        best_score, best_item = scored[0]
        return best_score, best_item if best_score >= 0 else None

    def search(self, query_record: Dict[str, Any]) -> Dict[str, Any]:
        query_id = query_record.get("id", "unknown")
        existing_url = str(query_record.get("existing_url", ""))
        base_result: Dict[str, Any] = {
            "id": query_id, "status": "error", "query": "", "url": "",
            "title": "", "snippet": "", "score": -1, "reason": "",
        }
        if not self._available:
            base_result["status"] = "skipped"
            base_result["reason"] = "Gemini search credentials or google-genai unavailable"
            return base_result

        existing_host = _extract_full_host(existing_url) if existing_url else ""
        existing_reg_domain = _extract_registered_domain(existing_url) if existing_url else ""

        phases: List[Tuple[str, str]] = []
        if existing_host:
            phases.append(("site-scoped", existing_host))
        phases.append(("broad", ""))

        for reason, site_domain in phases:
            for tmpl in self.config.query_templates:
                query = self.build_query(query_record, tmpl, site_domain=site_domain)
                base_result["query"] = query
                items = self._call_grounded(query, query_record, site_domain=site_domain)
                if items:
                    best_score, best_item = self._pick_best(items, query_record, existing_host, existing_reg_domain)
                    if best_item and self._is_acceptable(best_score) and not _is_toplevel_domain(best_item["link"]):
                        return {
                            "id": query_id,
                            "status": "success",
                            "query": query,
                            "url": best_item["link"],
                            "title": best_item.get("title", ""),
                            "snippet": best_item.get("snippet", ""),
                            "score": best_score,
                            "reason": reason,
                        }
                time.sleep(self.config.rate_limit_sleep)

        base_result["status"] = "no_results"
        base_result["reason"] = "No acceptable grounded URL found"
        return base_result

    def search_batch(self, query_records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        results = []
        for idx, record in enumerate(query_records, 1):
            print(f"[{idx}/{len(query_records)}] {record.get('id', f'query-{idx}')}")
            results.append(self.search(record))
            if idx < len(query_records):
                time.sleep(self.config.rate_limit_sleep)
        return results


def search_one(
    organization: str,
    title: str,
    year: str,
    artifacts_dir: str = ".github/artifacts",
    mode: str = "report_url",
    existing_url: str = "",
) -> Optional[str]:
    try:
        config = ConfigLoader(artifacts_dir, mode=mode)
        client = GoogleSearchClient(config)
        if not client.is_available():
            return None
        record = {
            "id": f"{organization}-{year}",
            "organization": organization,
            "title": title,
            "year": year,
            "existing_url": existing_url,
        }
        result = client.search(record)
        if result["status"] == "success" and result["url"]:
            return result["url"]
    except Exception as exc:
        print(f"  ⚠ search_one failed: {str(exc)[:100]}")
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Gemini Grounded Search — batch query runner")
    parser.add_argument("--queries-json", required=True)
    parser.add_argument("--output-json", default="search_results.json")
    parser.add_argument("--artifacts-dir", default=".github/artifacts")
    parser.add_argument("--mode", default="report_url")
    args = parser.parse_args()

    config = ConfigLoader(args.artifacts_dir, mode=args.mode)
    client = GoogleSearchClient(config)

    queries_path = Path(args.queries_json)
    if not queries_path.exists():
        print(f"ERROR: Queries file not found: {args.queries_json}", file=sys.stderr)
        return 1
    with open(queries_path, "r", encoding="utf-8") as f:
        queries = json.load(f)
    if not isinstance(queries, list) or not queries:
        with open(args.output_json, "w", encoding="utf-8") as f:
            json.dump([], f)
        return 0

    results = client.search_batch(queries)
    with open(args.output_json, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    ok = sum(1 for r in results if r["status"] in ("success", "skipped"))
    return 0 if ok > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
