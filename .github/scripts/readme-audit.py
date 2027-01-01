"""
Operational Purpose:
    Performs comprehensive structural audit of README.md against repository standards:
    identifies outdated reports past retention threshold, redundant multi-year entries,
    fuzzy duplicates, missing markdown conversions, and category keyword mismatches.

Required Environment Variables:
    None.

Outputs:
    .github/artifacts/readme_audit_findings.json: Structured findings across all audit dimensions.
    Optional conversions-compatible JSON for missing README entries when --emit-conversions-json is set.
    has_missing_readme and missing_count exported to $GITHUB_OUTPUT.

JSON Artifact Dependencies:
    .github/artifacts/workflow-config.json
    .github/artifacts/report-categories.json
    .github/artifacts/readme-updater-config.json
"""

import os
import re
import sys
import json
import difflib
import datetime
import argparse
import urllib.parse
from pathlib import Path
from collections import defaultdict
from typing import Dict, Any, List, Optional, Set

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


class ReadmeAuditConfigLoader:
    """Loads configuration artifacts for README audit with fail-fast validation."""

    def __init__(self, artifacts_dir: str = ".github/artifacts") -> None:
        self.artifacts_dir = Path(artifacts_dir)
        self.updater_cfg_path = self.artifacts_dir / "readme-updater-config.json"
        self.categories_cfg_path = self.artifacts_dir / "report-categories.json"
        self.workflow_cfg_path = self.artifacts_dir / "workflow-config.json"

        self.updater_cfg = self._load_json(self.updater_cfg_path)
        self.categories_cfg = self._load_json(self.categories_cfg_path)
        self.workflow_cfg = self._load_json(self.workflow_cfg_path)

    def _load_json(self, path: Path) -> Dict[str, Any]:
        if not path.exists():
            raise FileNotFoundError(f"Missing required artifact: '{path}'.")
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            raise ValueError(f"Failed to parse JSON artifact '{path}': {e}") from e

    @property
    def age_threshold_years(self) -> int:
        val = self.updater_cfg.get("processing", {}).get("age_threshold_years")
        if val is None:
            raise KeyError(f"Missing 'processing.age_threshold_years' in '{self.updater_cfg_path}'.")
        return int(val)

    @property
    def category_keywords(self) -> Dict[str, List[str]]:
        cats = self.categories_cfg.get("categories")
        if not isinstance(cats, list) or not cats:
            raise KeyError(f"Missing or empty 'categories' in '{self.categories_cfg_path}'.")

        cat_keywords: Dict[str, List[str]] = {}
        for parent in cats:
            for sub in parent.get("sub_categories", []):
                cat_keywords[sub["name"]] = sub.get("keywords", [])
        return cat_keywords

    @property
    def valid_years(self) -> List[int]:
        threshold = self.age_threshold_years
        current_year = datetime.datetime.now().year
        return list(range(current_year - threshold + 1, current_year + 1))

    @property
    def md_dir(self) -> Path:
        folder = self.workflow_cfg.get("workflow", {}).get("folders", {}).get("markdown_conversions")
        if not folder:
            raise KeyError(f"Missing 'workflow.folders.markdown_conversions' in '{self.workflow_cfg_path}'.")
        return Path(folder)

    @property
    def pdf_dir(self) -> Path:
        folder = self.workflow_cfg.get("workflow", {}).get("folders", {}).get("pdf_source")
        if not folder:
            raise KeyError(f"Missing 'workflow.folders.pdf_source' in '{self.workflow_cfg_path}'.")
        return Path(folder)

    @property
    def missing_readme_batch_limit(self) -> int:
        val = self.workflow_cfg.get("workflow", {}).get("validation", {}).get("missing_readme_batch_limit")
        if val is None:
            raise KeyError(f"Missing 'workflow.validation.missing_readme_batch_limit' in '{self.workflow_cfg_path}'.")
        return int(val)


def parse_readme(readme_path: Path) -> List[Dict[str, Any]]:
    if not readme_path.exists():
        raise FileNotFoundError(f"README file not found: '{readme_path}'.")

    with open(readme_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    entries: List[Dict[str, Any]] = []
    current_category: Optional[str] = None
    category_regex = re.compile(r"^###\s+(.*)$")
    entry_regex = re.compile(r"^-\s+\[(.*?)\]\((.*?)\)\s+-\s+\[(.*?)\]\((.*?)\)\s+\((\d{4})\)\s+-\s+(.*)$")

    for i, line in enumerate(lines):
        s_line = line.strip()
        cat_match = category_regex.match(s_line)
        if cat_match:
            current_category = cat_match.group(1).strip()
            continue

        entry_match = entry_regex.match(s_line)
        if entry_match and current_category:
            entries.append({
                "line_number": i + 1,
                "category": current_category,
                "vendor": entry_match.group(1).strip(),
                "vendor_link": entry_match.group(2).strip(),
                "report_name": entry_match.group(3).strip(),
                "pdf_link": entry_match.group(4).strip(),
                "year": int(entry_match.group(5).strip()),
                "summary": entry_match.group(6).strip(),
            })

    return entries


def check_multiple_years_and_retention(entries: List[Dict[str, Any]], valid_years: List[int]) -> List[Dict[str, Any]]:
    grouped: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for entry in entries:
        key = f"{entry['vendor'].lower()} - {entry['report_name'].lower()}"
        grouped[key].append(entry)

    findings: List[Dict[str, Any]] = []
    for key, group in grouped.items():
        group.sort(key=lambda x: x["year"], reverse=True)
        latest_year = group[0]["year"]

        if latest_year not in valid_years:
            findings.append({
                "type": "outdated_report",
                "vendor": group[0]["vendor"],
                "report_name": group[0]["report_name"],
                "latest_year": latest_year,
                "message": f"Latest year {latest_year} is older than allowed retention ({valid_years}). Should be removed.",
            })

        for entry in group[1:]:
            findings.append({
                "type": "duplicate_older_year",
                "vendor": entry["vendor"],
                "report_name": entry["report_name"],
                "year": entry["year"],
                "latest_year": latest_year,
                "message": f"Older year {entry['year']} present while {latest_year} exists. Should be removed.",
            })

    return findings


def check_fuzzy_duplicates(entries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    texts = [f"{e['vendor']} - {e['report_name']}" for e in entries]
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            similarity = difflib.SequenceMatcher(None, texts[i].lower(), texts[j].lower()).ratio()
            if 0.85 < similarity < 1.0:
                findings.append({
                    "type": "fuzzy_duplicate",
                    "entry1": f"{texts[i]} ({entries[i]['year']})",
                    "entry2": f"{texts[j]} ({entries[j]['year']})",
                    "similarity": round(similarity, 2),
                    "message": "Potential duplicate with slightly different wording.",
                })
    return findings


def check_missing_reports(entries: List[Dict[str, Any]], valid_years: List[int], md_dir: Path) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    readme_files: Set[str] = set()
    for e in entries:
        pdf_path = urllib.parse.unquote(e["pdf_link"])
        filename = Path(pdf_path).name
        md_filename = re.sub(r"\.pdf$", ".md", filename, flags=re.IGNORECASE)
        readme_files.add(f"{e['year']}/{md_filename}".lower())

    for year in valid_years:
        year_dir = md_dir / str(year)
        if not year_dir.exists():
            continue
        for md_file in sorted(year_dir.glob("*.md")):
            md_rel_path = f"{year}/{md_file.name}"
            if md_rel_path.lower() not in readme_files:
                findings.append({
                    "type": "missing_in_readme",
                    "file": md_rel_path,
                    "message": f"Markdown file {md_rel_path} exists within retention period but is not listed in README.md.",
                })
    return findings


def _parse_report_filename(filename: str) -> tuple[str, str, str]:
    """Extract (org, title, year) from a filename like Org-Title-Words-YYYY.pdf."""
    name = re.sub(r"\.(pdf|md)$", "", filename, flags=re.IGNORECASE)
    year_match = re.search(r"-(\d{4})$", name)
    if year_match:
        year = year_match.group(1)
        name = name[:year_match.start()]
    else:
        year = str(datetime.datetime.now().year)
    parts = name.split("-", 1)
    org_name = parts[0]
    report_title = parts[1] if len(parts) >= 2 else "Security Report"
    return org_name, report_title, year


def emit_missing_conversions_json(
    missing_findings: List[Dict[str, Any]],
    md_dir: Path,
    pdf_dir: Path,
    output_path: Path,
    batch_limit: int,
) -> int:
    """Emit a conversions.json-compatible list for already-converted reports missing from README.md."""
    pending_pdfs: Set[str] = set()
    pending_file = Path("pending_pdf_paths.txt")
    if pending_file.exists():
        pending_pdfs = {
            line.strip().replace("\\", "/").lower()
            for line in pending_file.read_text(encoding="utf-8").splitlines()
            if line.strip()
        }

    records: List[Dict[str, Any]] = []
    for item in missing_findings:
        md_rel = item.get("file", "")
        if not md_rel:
            continue
        md_path = md_dir / md_rel
        pdf_path = pdf_dir / re.sub(r"\.md$", ".pdf", md_rel, flags=re.IGNORECASE)
        if not md_path.exists() or not pdf_path.exists():
            continue
        pdf_posix = pdf_path.as_posix()
        if pdf_posix.lower() in pending_pdfs:
            continue
        org_name, report_title, year = _parse_report_filename(pdf_path.name)
        records.append({
            "pdf_path": pdf_posix,
            "output_path": md_path.as_posix(),
            "status": "success",
            "message": "existing markdown missing from README",
            "organization_name": org_name,
            "report_title": report_title,
            "year": year,
            "model": None,
            "method": "existing-md",
            "attempts": 0,
            "output_chars": len(md_path.read_text(encoding="utf-8", errors="ignore")),
        })
        if batch_limit > 0 and len(records) >= batch_limit:
            break

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
    print(f"✓ Emitted {len(records)} missing-README conversion record(s) to '{output_path}'.")
    return len(records)


def score_category(text: str, cat_keywords: Dict[str, List[str]]) -> Dict[str, int]:
    text_lower = text.lower()
    scores: Dict[str, int] = {}
    for cat, keywords in cat_keywords.items():
        score = 0
        for kw in keywords:
            score += len(re.findall(r"\b" + re.escape(kw.lower()) + r"\b", text_lower))
        scores[cat] = score
    return scores


def check_categories(
    entries: List[Dict[str, Any]],
    cat_keywords: Dict[str, List[str]],
    md_dir: Path,
) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []
    for e in entries:
        pdf_path = e["pdf_link"]
        filename = Path(pdf_path).name
        md_filename = filename.replace(".pdf", ".md")
        md_path = md_dir / str(e["year"]) / md_filename

        content = e["summary"]
        if md_path.exists():
            try:
                content += " " + md_path.read_text(encoding="utf-8", errors="ignore")[:5000]
            except Exception:
                pass

        scores = score_category(content, cat_keywords)
        if scores:
            best_cat = max(scores, key=scores.get)
            best_score = scores[best_cat]
            current_cat = e["category"]
            current_score = scores.get(current_cat, 0)

            if current_score == 0 and best_score > 2 and best_cat != current_cat:
                findings.append({
                    "type": "category_mismatch",
                    "vendor": e["vendor"],
                    "report_name": e["report_name"],
                    "current_category": current_cat,
                    "suggested_category": best_cat,
                    "message": f"Report might be miscategorized. Score for '{current_cat}' is {current_score}, but '{best_cat}' scored {best_score} based on keywords.",
                })

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit README.md against repository standards.")
    parser.add_argument("--readme-path", default="README.md", help="Path to README.md")
    parser.add_argument("--artifacts-dir", default=".github/artifacts", help="Path to artifacts directory")
    parser.add_argument("--output-findings", default=".github/artifacts/readme_audit_findings.json", help="Path to write audit findings")
    parser.add_argument("--emit-conversions-json", default=None, help="Optional path to emit conversions.json for missing README entries")
    parser.add_argument("--batch-limit", type=int, default=None, help="Optional override for missing README backfill batch limit")
    args = parser.parse_args()

    config = ReadmeAuditConfigLoader(artifacts_dir=args.artifacts_dir)
    cat_keywords = config.category_keywords
    valid_years = config.valid_years
    md_dir = config.md_dir
    pdf_dir = config.pdf_dir
    batch_limit = args.batch_limit if args.batch_limit is not None else config.missing_readme_batch_limit

    entries = parse_readme(Path(args.readme_path))

    findings = {
        "multiple_years_retention": check_multiple_years_and_retention(entries, valid_years),
        "fuzzy_duplicates": check_fuzzy_duplicates(entries),
        "missing_reports": check_missing_reports(entries, valid_years, md_dir),
        "category_mismatches": check_categories(entries, cat_keywords, md_dir),
    }

    output_path = Path(args.output_findings)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(findings, f, indent=2)

    emitted_count = 0
    if args.emit_conversions_json:
        emitted_count = emit_missing_conversions_json(
            findings["missing_reports"],
            md_dir=md_dir,
            pdf_dir=pdf_dir,
            output_path=Path(args.emit_conversions_json),
            batch_limit=batch_limit,
        )

    gh_output = os.environ.get("GITHUB_OUTPUT")
    if gh_output:
        with open(gh_output, "a", encoding="utf-8") as f:
            missing_total = emitted_count if args.emit_conversions_json else len(findings["missing_reports"])
            f.write(f"has_missing_readme={'true' if missing_total > 0 else 'false'}\n")
            f.write(f"missing_count={missing_total}\n")

    total_findings = sum(len(v) for v in findings.values())
    print(f"✓ Audit complete. Findings written to '{output_path}'.")
    if total_findings > 0:
        print(f"  Found {total_findings} potential issue(s).")
    else:
        print("  No issues found.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
