"""Rebind six existing native witnesses to the immutable integrated corpus."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
SNAPSHOT = "e89a4bad066755c911e20b73a579fd5e21396e9d"
REVIEWED = "0633ae36089d0a86b6a6ca195966d195c9daff58"
UPSTREAM = "455662043a617ef047ef35e0768751acd1770fbe"
SELECTION = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *a: subprocess.check_output(["git", *a], cwd=ROOT).decode().strip()
assert git("rev-parse", "HEAD") == SNAPSHOT and not git("status", "--porcelain")
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "24866b2b421921ee"
source = (F / "b204-confirmation-hiei-probe-effective.py").read_text("utf-8")
for before, after in (
    (f'BASE = "{REVIEWED}"', f'BASE = "{SNAPSHOT}"'),
    ('OUT = F / "b204-confirmation-hiei-alternative-v1"',
     'OUT = F / "b204-integration-hiei-alternative-v1"'),
    (f'"acceptedBase": "{SELECTION}",',
     f'"acceptedBase": "{UPSTREAM}", "selectionBase": "{SELECTION}",'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-integration-hiei-probe-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
out = F / "b204-integration-native-v1"
out.mkdir(exist_ok=False)
label = "integrated-v1"
steps = [
    ("reading", "b204-native-reading-effective.py", [label],
     "b204-native-reading/integrated-v1/report.json", 0, "result\t2039\t118\t6\t71\t4544\t0"),
    ("kanji-meaning", "b204-revision-native-meaning-effective.py", [label],
     "b204-review-native-meaning-broad-v1/integrated-v1/report.json", 0,
     "result\t2039\t70\t26880\t7808\t0"),
    ("word-guards", "b204-revision-native-guards-effective.py", [label],
     "b204-review-native-guards-v1/integrated-v1/report.json", 0,
     "result\t5801\t20\t25\t1280\t800\t0"),
    ("four-kanji-regressions", "b204-review-meaning-probe-effective.py", [label],
     "b204-review-native-meaning-v1/integrated-v1/report.json", 0,
     "result\t2039\t4\t1536\t768\t0"),
    ("two-word-contrasts", "b204_word_contrast_probe.py", [label],
     "b204-review-native-word-contrast-v1/integrated-v1/report.json", 0,
     "result\t5801\t2\t128\t0"),
    ("rejected-hiei-alternative", effective.name, [],
     "b204-integration-hiei-alternative-v1/report.json", 1,
     "result\t5801\t2\t128\t114"),
]
records = []
for name, script, args, relative_report, expected_exit, expected_result in steps:
    command = [sys.executable, "-B", "-X", "utf8", str(F / script), *args]
    result = subprocess.run(command, cwd=ROOT, capture_output=True)
    (out / (name + "-stdout.txt")).write_bytes(result.stdout)
    (out / (name + "-stderr.txt")).write_bytes(result.stderr)
    assert result.returncode == expected_exit, (name, result.returncode, result.stderr.decode("utf-8"))
    report_path = F.joinpath(*relative_report.split("/"))
    report = json.loads(report_path.read_bytes())
    assert report["manifestSha256"] == sha(manifest_raw)
    assert report["contentVersion"] == manifest["contentVersion"]
    assert report["exitCode"] == expected_exit
    for key in ("observedHead", "headAtRun", "contentSnapshot"):
        if key in report:
            assert report[key] == SNAPSHOT, (name, key)
    for key in ("allKanjiHashes", "allWordHashes", "candidateWordHashes"):
        for path, digest in report.get(key, {}).items():
            assert manifest["files"][path] == digest, (name, path)
    stdout = (report_path.parent / "stdout.tsv").read_bytes()
    stderr = (report_path.parent / "stderr.txt").read_bytes()
    assert sha(stdout) == report["stdoutSha256"] and sha(stderr) == report["stderrSha256"]
    actual, = [line for line in stdout.decode("utf-8").splitlines() if line.startswith("result\t")]
    assert actual == expected_result, (name, actual)
    records.append({
        "name": name, "command": command, "exitCode": result.returncode,
        "expectedExitCode": expected_exit, "result": actual,
        "report": relative_report, "reportSha256": sha(report_path.read_bytes()),
        "stdoutSha256": sha(stdout), "stderrSha256": sha(stderr),
    })
    print(name + ": " + actual, flush=True)
assert not git("status", "--porcelain")
record = {
    "snapshot": SNAPSHOT, "baseCommit": UPSTREAM, "selectionBase": SELECTION,
    "learnerReviewedSnapshot": REVIEWED, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw), "commands": records,
    "limits": [
        "Five positive witnesses and one expected failing rejected-alternative diagnostic; the latter is not production content or a passing native test.",
        "Reuses the already inspected source slices, compiler and disclosed stand-ins. This is not a new source retrieval, Android importer/UI or device test.",
        "Old review-snapshot reports remain unchanged. These fresh runs bind actual integrated inputs and manifest to the local integration commit.",
    ],
}
(out / "results.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                  "utf-8", newline="\n")
print(json.dumps({"snapshot": SNAPSHOT, "positiveRuns": 5,
                  "expectedRejectedAlternativeRuns": 1, "runtimePublished": False}))
