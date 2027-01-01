"""
Operational Purpose:
    Executes README updates for refreshed conversions, inspects git diffs,
    and generates PR title, commit message, branch name, and markdown body.
    Replaces inline bash in refresh-old-conversions.yml.

Required Environment Variables:
    GITHUB_OUTPUT (optional): Path to write step outputs.
    GITHUB_RUN_ID (optional): Workflow run ID for branch naming.
    GITHUB_REPOSITORY (optional): Repository slug.

Outputs:
    changes_detected (bool): 'true' if README or conversions changed, 'false' otherwise.
    pr_title (str): Formatted PR title.
    commit_message (str): Formatted git commit message.
    branch_name (str): Unique branch name.

JSON Artifact Dependencies:
    .github/artifacts/workflow-config.json (workflow.validation.validate_toc, workflow.folders.markdown_conversions)
"""

import os
import sys
import json
import argparse
import subprocess
from pathlib import Path
from typing import Dict, Any, List

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


class RefreshPrConfigLoader:
    """Loads refresh configuration from workflow-config.json with fail-fast validation."""

    def __init__(self, artifacts_dir: str = ".github/artifacts") -> None:
        self.config_path = Path(artifacts_dir) / "workflow-config.json"
        self.validation_cfg, self.folders_cfg = self._load()

    def _load(self) -> tuple[Dict[str, Any], Dict[str, Any]]:
        if not self.config_path.exists():
            raise FileNotFoundError(f"Missing required artifact: '{self.config_path}'.")
        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            raise ValueError(f"Failed to parse JSON artifact '{self.config_path}': {e}") from e

        workflow = data.get("workflow", {})
        val_cfg = workflow.get("validation")
        folders_cfg = workflow.get("folders")
        if not val_cfg or not isinstance(val_cfg, dict):
            raise KeyError(f"Missing 'workflow.validation' in '{self.config_path}'.")
        if not folders_cfg or not isinstance(folders_cfg, dict):
            raise KeyError(f"Missing 'workflow.folders' in '{self.config_path}'.")
        return val_cfg, folders_cfg

    @property
    def validate_toc(self) -> bool:
        val = self.validation_cfg.get("validate_toc")
        if val is None:
            raise KeyError(f"Missing 'validate_toc' in 'workflow.validation' of '{self.config_path}'.")
        return bool(val)

    @property
    def md_folder(self) -> str:
        val = self.folders_cfg.get("markdown_conversions")
        if not val:
            raise KeyError(f"Missing 'markdown_conversions' in 'workflow.folders' of '{self.config_path}'.")
        return str(val)


def has_repo_changes(readme_path: str, md_folder: str) -> bool:
    """Return True when tracked or untracked changes exist in README or Markdown conversions."""
    status_res = subprocess.run(
        ["git", "status", "--porcelain", "--", readme_path, f"{md_folder}/"],
        capture_output=True,
        text=True,
        check=False,
    )
    if status_res.returncode != 0:
        print(f"Warning: git status failed: {status_res.stderr.strip()}", file=sys.stderr)
        return False
    changed_lines = [line for line in status_res.stdout.splitlines() if line.strip()]
    if changed_lines:
        print(f"Detected {len(changed_lines)} changed/untracked path(s):")
        for line in changed_lines[:20]:
            print(f"  {line}")
        return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Update README and generate refresh PR content.")
    parser.add_argument("--analysis-file", default="analysis.json", help="Path to analysis.json")
    parser.add_argument("--readme-path", default="README.md", help="Path to README.md")
    parser.add_argument("--artifacts-dir", default=".github/artifacts", help="Path to artifacts directory")
    parser.add_argument("--file-count", default="1", help="Count of refreshed files")
    parser.add_argument("--days-old", default="90", help="Age threshold in days")
    parser.add_argument("--output-body-file", default="refresh_pr_body.md", help="Path to write PR body")
    args = parser.parse_args()

    gh_output = os.environ.get("GITHUB_OUTPUT")
    loader = RefreshPrConfigLoader(artifacts_dir=args.artifacts_dir)
    md_folder = loader.md_folder

    analysis_path = Path(args.analysis_file)
    has_analysis_entries = False
    if analysis_path.exists():
        try:
            with open(analysis_path, "r", encoding="utf-8") as f:
                entries = json.load(f)
            has_analysis_entries = isinstance(entries, list) and len(entries) > 0
        except Exception as e:
            print(f"Warning: Could not parse '{analysis_path}': {e}", file=sys.stderr)

    if has_analysis_entries:
        cmd = [
            sys.executable,
            ".github/scripts/readme-updater.py",
            args.analysis_file,
            "--readme-path",
            args.readme_path,
            "--artifacts-dir",
            args.artifacts_dir,
        ]
        if loader.validate_toc:
            cmd.append("--validate-toc")

        print(f"Running README updater: {' '.join(cmd)}")
        res = subprocess.run(cmd)
        if res.returncode != 0:
            print("README updater failed.", file=sys.stderr)
            return res.returncode
    else:
        print(f"⊘ No new README analysis entries in '{analysis_path}' — checking for conversion-only changes.")

    if not has_repo_changes(args.readme_path, md_folder):
        print("⊘ No changes detected to commit.")
        if gh_output:
            with open(gh_output, "a", encoding="utf-8") as f:
                f.write("changes_detected=false\n")
        return 0

    print("✓ Changes detected.")
    run_id = os.environ.get("GITHUB_RUN_ID", "local")
    repo = os.environ.get("GITHUB_REPOSITORY", "jacobdjwilson/awesome-annual-security-reports")
    file_count = args.file_count
    days_old = args.days_old

    pr_title = f"♻️ Refresh {file_count} Security Reports"
    commit_msg = f"♻️ Refresh {file_count} stale conversions"
    branch_name = f"refresh-reports-{run_id}"

    readme_note = "" if has_analysis_entries else "\n*Note: Conversion-only update (README entries were already current).*\n"
    body_lines = [
        "## Automated Report Refresh\n",
        f"Refreshed {file_count} reports that were either:\n",
        "- Missing markdown conversions\n",
        f"- Older than {days_old} days\n\n",
        "Markdown files were regenerated from scratch using the full markitdown + AI polish pipeline.\n",
        readme_note,
        f"\n**Run:** [#{run_id}](https://github.com/{repo}/actions/runs/{run_id})\n\n",
        "---\n",
        "*Auto-generated by Refresh Old Conversions workflow*\n",
    ]
    body = "".join(body_lines)
    with open(args.output_body_file, "w", encoding="utf-8") as f:
        f.write(body)

    if gh_output:
        with open(gh_output, "a", encoding="utf-8") as f:
            f.write("changes_detected=true\n")
            f.write(f"pr_title={pr_title}\n")
            f.write(f"commit_message={commit_msg}\n")
            f.write(f"branch_name={branch_name}\n")

    print(f"✓ PR metadata written: {pr_title} ({branch_name})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
