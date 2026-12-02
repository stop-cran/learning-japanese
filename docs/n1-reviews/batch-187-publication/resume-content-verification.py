"""Resume exact-SHA verification after the run-list endpoint omitted a real run."""
import json
import os
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
commit = "6f033f82e21dea3d99f68185aa407dcb5a3bb62e"
run_id = 46934235752
repo = "stop-cran/learning-japanese"
scope = {"__file__": str(files / "b187_publish.py"), "__name__": "b187_recovery"}
exec(compile((files / "b187_publish.py").read_text("utf-8"),
             scope["__file__"], "exec"), scope)
original_gh = scope["gh"]
os.environ["GH_TOKEN"] = scope["read"]("gh", "auth", "token", "--user", "stop-cran")
assert original_gh("api", "user", "--jq", ".login") == "stop-cran"
assert scope["git"]("rev-parse", "HEAD") == scope["remote"]() == commit
assert not scope["git"]("status", "--porcelain")
record = json.loads(original_gh("api", f"repos/{repo}/actions/runs/{run_id}"))
assert record["id"] == run_id and record["head_sha"] == commit
assert record["event"] == "push" and record["head_branch"] == "main"
assert record["workflow_id"] == 378446878
assert record["path"] == ".github/workflows/validate.yml"
assert record["status"] == "completed" and record["conclusion"] == "success"
checks = json.loads(original_gh("api", f"repos/{repo}/commits/{commit}/check-runs"))
expected = {
    item["name"] for item in checks["check_runs"]
    if item["status"] == "completed" and item["conclusion"] == "success"
    and f"/actions/runs/{run_id}/" in item["details_url"]
}
assert expected == {"validate", "publish-packages"}
discovery = {
    "commit": commit,
    "run": {key: record[key] for key in
            ("id", "head_sha", "head_branch", "event", "workflow_id", "path",
             "status", "conclusion", "html_url")},
    "checks": sorted(expected),
    "originalFailure": "RuntimeError: No exact-commit CI run found; preserve the published SHA and inspect",
    "observedInitialFilteredRunList": [],
    "resolution": "Commit check-runs exposed the successful run. The direct run endpoint independently confirms exact commit, main push, workflow identity and success. Resume verification only; do not repeat the push.",
}


def exact_run_gh(*args):
    if args[:2] == ("run", "list"):
        assert args[args.index("--commit") + 1] == commit
        assert args[args.index("--repo") + 1] == repo
        assert args[args.index("--workflow") + 1] == "378446878"
        assert args[args.index("--branch") + 1] == "main"
        assert args[args.index("--event") + 1] == "push"
        return json.dumps([{"databaseId": run_id, "headSha": commit}])
    return original_gh(*args)


scope["gh"] = exact_run_gh
receipt = scope["verify"](commit)
provenance = json.loads(
    (root / "docs/n1-reviews/batch-187-closure/provenance.json").read_bytes()
)
scope["tool"]("tools/n1_record_publication.py", "--batch", "187", "--commit", commit,
              "--run-id", str(run_id), "--zip-receipt", receipt["receipt"],
              "--review-identity", provenance["reviewIdentity"])
out = root / "docs/n1-reviews/batch-187-publication"
assert out.is_dir()
(out / "ci-run-discovery.json").write_text(
    json.dumps(discovery, indent=2) + "\n", "utf-8", newline="\n"
)
(out / "resume-content-verification.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps({"contentVerified": commit, "runId": run_id,
                  "receiptCommitPending": True, "pushRepeated": False}))
