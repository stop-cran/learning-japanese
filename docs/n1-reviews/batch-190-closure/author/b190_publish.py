"""Use the established publisher with B190's documentation-only descendant."""
import ast
import sys
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_publish.py").read_text("utf-8")
source = source.replace("b171", "b190").replace("B171", "B190")
source = source.replace("batch-171", "batch-190").replace("batch 171", "batch 190")
source = source.replace('"--batch", "171"', '"--batch", "190"')
assert "171" not in source


def replace(before, after, count=1):
    global source
    assert source.count(before) == count, (before, source.count(before))
    source = source.replace(before, after)


replace(
    'args = ("git", "-c", "core.longpaths=true", *args[1:])',
    'args = ("git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", *args[1:])',
)
replace('"commit", "-S",', '"commit", "--quiet", "-S",')
replace('"push", "origin", "HEAD:main"', '"push", "--quiet", "origin", "HEAD:main"')
replace(
    '"contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed"):',
    '"contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed",\n'
    '                "legacyZipWithinOldClientLimits", "legacyZipWarnings"):',
)
replace("def sign(message):", '''
def check_staged():
    inventory = json.loads((ROOT / CLOSURE / "capture-inventory.json").read_bytes())
    paths = subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "diff", "--cached", "--name-only", "-z"],
        cwd=ROOT).decode("utf-8").strip("\\0").split("\\0")
    authored = []
    checked = 0
    for path in paths:
        relative = path.removeprefix(CLOSURE + "/")
        if path.startswith(CLOSURE + "/") and relative in inventory["files"]:
            payload = subprocess.check_output(
                ["git", "-c", "core.longpaths=true", "show", ":" + path], cwd=ROOT)
            assert hashlib.sha256(payload).hexdigest() == inventory["files"][relative]["sha256"], path
            checked += 1
        else:
            authored.append(path)
    if authored:
        run("git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check", "--", *authored)
    print(json.dumps({"capturedFilesStagedByteExact": checked,
                      "authoredPathsWhitespaceChecked": len(authored)}))


def sign(message):''')
replace('run("git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check")',
        "check_staged()", count=2)
replace(
    '            assert git("rev-parse", "HEAD") == ledger["reviewedSnapshot"]',
    '            assert git("rev-parse", "HEAD") == ledger["integratedSnapshot"]\n'
    '            preserved = json.loads((ROOT / CLOSURE / "author/b190-integration-evidence.json").read_bytes())["reviewedPaths"]\n'
    '            assert not git("diff", "--name-only", ledger["reviewedSnapshot"], "HEAD", "--", *preserved)',
)
start = source.index("    for _ in range(20):")
end = source.index('    run("gh", "run", "watch"', start)
source = source[:start] + '''    from b188_ci_run import discover_ci
    discovery = discover_ci(gh, REPO, commit)
    runid = str(discovery["run"]["id"])
    discovery_path = FILES / ("b190-ci-discovery-" + commit[:12] + ".json")
    if discovery_path.exists():
        prior = json.loads(discovery_path.read_bytes())
        assert prior["commit"] == commit and prior["run"]["id"] == discovery["run"]["id"]
    else:
        discovery_path.write_text(json.dumps(discovery, indent=2) + "\\n",
                                  "utf-8", newline="\\n")
''' + source[end:]
ast.parse(source)
effective = files / "b190-publication-effective.py"
effective.write_text(source, encoding="utf-8", newline="\n")
if len(sys.argv) != 2 or sys.argv[1] not in {"prepare", "content", "receipt", "verify"}:
    raise SystemExit("Use prepare, content, receipt or verify.")
if sys.argv[1] == "prepare":
    print("B190 publisher prepared; no repository changes or network calls.")
else:
    exec(compile(source, str(effective), "exec"))
