"""
Operational Purpose:
    Safely commits and pushes deterministic discovery artifacts (discovery-state.json
    and/or discovery-sources.json) updated by report-discovery.yml or issue-triage.yml,
    handling concurrent pushes via pull --rebase.

Required Environment Variables:
    None. (Uses Git CLI context and optional ISSUE or ISSUE_NUMBER).

Outputs:
    Git commit and push status logs to stdout/stderr.

JSON Artifact Dependencies:
    .github/artifacts/workflow-config.json (workflow.issue_triage)
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from typing import List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


class DiscoveryArtifactConfigLoader:
    """Loads discovery artifact file paths from workflow-config.json with fail-fast validation."""

    def __init__(self, artifacts_dir: str = ".github/artifacts") -> None:
        self.config_path = Path(artifacts_dir) / "workflow-config.json"
        if not self.config_path.exists():
            raise FileNotFoundError(f"Missing required artifact: '{self.config_path}'.")
        with open(self.config_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        triage = data.get("workflow", {}).get("issue_triage")
        if not isinstance(triage, dict):
            raise KeyError(f"Missing 'workflow.issue_triage' in '{self.config_path}'.")
        self.state_path = str(triage["state_artifact_path"])
        self.sources_path = str(triage["sources_artifact_path"])


def run_git(args: List[str]) -> Tuple[int, str, str]:
    res = subprocess.run(["git"] + args, capture_output=True, text=True, encoding="utf-8")
    return res.returncode, res.stdout.strip(), res.stderr.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Commit and push discovery state/sources artifacts.")
    parser.add_argument(
        "--files",
        choices=("state", "sources", "both"),
        default="both",
        help="Which artifact(s) to stage and commit.",
    )
    parser.add_argument("--message", help="Explicit commit message.")
    parser.add_argument("--issue", help="Associated GitHub issue number.")
    parser.add_argument("--artifacts-dir", default=".github/artifacts")
    args = parser.parse_args()

    cfg = DiscoveryArtifactConfigLoader(args.artifacts_dir)
    targets: List[str] = []
    if args.files in ("state", "both"):
        targets.append(cfg.state_path)
    if args.files in ("sources", "both"):
        targets.append(cfg.sources_path)

    existing_targets = [t for t in targets if Path(t).exists()]
    if not existing_targets:
        print("Error: None of the target discovery artifacts exist.", file=sys.stderr)
        return 1

    issue_num = args.issue or os.environ.get("ISSUE") or os.environ.get("ISSUE_NUMBER")
    if args.message:
        commit_msg = args.message
    elif issue_num:
        commit_msg = f"chore: update discovery state from triage #{issue_num}"
    else:
        date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        commit_msg = f"chore: update discovery state [{date_str}]"

    run_git(["config", "user.name", "github-actions[bot]"])
    run_git(["config", "user.email", "github-actions[bot]@users.noreply.github.com"])

    for target in existing_targets:
        ret, _, err = run_git(["add", target])
        if ret != 0:
            print(f"Error staging {target}: {err}", file=sys.stderr)
            return 1

    ret, _, _ = run_git(["diff", "--cached", "--quiet"])
    if ret == 0:
        print("No changes detected in discovery artifacts. Skipping commit.")
        return 0

    print(f"Committing changes: {commit_msg}")
    ret, out, err = run_git(["commit", "-m", commit_msg])
    if ret != 0:
        print(f"Commit failed: {err}\n{out}", file=sys.stderr)
        return 1

    branch_ret, branch_out, _ = run_git(["rev-parse", "--abbrev-ref", "HEAD"])
    branch_name = branch_out if branch_ret == 0 and branch_out and branch_out != "HEAD" else "main"

    ret, _, err = run_git(["push"])
    if ret != 0:
        print(f"Push failed (concurrent commit possible): {err}\nAttempting rebase push...", file=sys.stderr)
        rebase_ret, _, rebase_err = run_git(["pull", "--rebase", "origin", branch_name])
        if rebase_ret == 0:
            retry_ret, _, retry_err = run_git(["push"])
            if retry_ret == 0:
                print("✓ Successfully pushed discovery artifacts after rebase.")
                return 0
            print(f"Push retry failed: {retry_err}", file=sys.stderr)
        else:
            print(f"Rebase failed: {rebase_err}", file=sys.stderr)
        return 0

    print("✓ Successfully committed and pushed discovery artifacts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
