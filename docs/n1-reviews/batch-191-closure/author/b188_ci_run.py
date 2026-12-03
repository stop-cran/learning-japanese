"""Discover exact push CI using the run list or independently verified commit checks."""
import json
import re
import time


def discover_ci(gh, repo, commit, attempts=20, interval=5):
    assert re.fullmatch(r"[0-9a-f]{40,64}", commit)
    history = []
    for attempt in range(attempts):
        listed = json.loads(gh(
            "run", "list", "--repo", repo, "--workflow", "378446878",
            "--commit", commit, "--branch", "main", "--event", "push",
            "--limit", "1", "--json", "databaseId,headSha"))
        candidates = {row["databaseId"] for row in listed if row["headSha"] == commit}
        hints = []
        if not candidates:
            checks = json.loads(gh(
                "api", f"repos/{repo}/commits/{commit}/check-runs?per_page=100"))
            pattern = rf"^https://github\.com/{re.escape(repo)}/actions/runs/([0-9]+)(?:/|$)"
            for check in checks["check_runs"]:
                match = re.match(pattern, check.get("details_url") or "")
                if match and check["head_sha"] == commit:
                    candidates.add(int(match[1]))
                    hints.append({"name": check["name"], "detailsUrl": check["details_url"]})
        valid, rejected = [], []
        fields = ("id", "head_sha", "head_branch", "event", "workflow_id", "path",
                  "status", "conclusion", "html_url", "run_attempt")
        for run_id in sorted(candidates):
            run = json.loads(gh("api", f"repos/{repo}/actions/runs/{run_id}"))
            summary = {key: run[key] for key in fields}
            if (run["id"] == run_id and run["head_sha"] == commit
                    and run["head_branch"] == "main" and run["event"] == "push"
                    and run["workflow_id"] == 378446878
                    and run["path"] == ".github/workflows/validate.yml"):
                valid.append(summary)
            else:
                rejected.append(summary)
        history.append({"filteredRunList": listed, "checkHints": hints, "rejectedRuns": rejected})
        if valid:
            selected = max(valid, key=lambda row: row["id"])
            return {
                "commit": commit, "run": selected, "attempts": history,
                "discoveryOnly": True,
                "limits": "Exact SHA, main push and workflow verified by the direct run API. Discovery is not CI success; watch and package/ZIP receipt checks remain mandatory. No push is performed or repeated.",
            }
        if attempt + 1 < attempts:
            time.sleep(interval)
    raise RuntimeError(f"No independently verified exact-commit CI run for {commit}; preserve the pushed SHA and inspect")
