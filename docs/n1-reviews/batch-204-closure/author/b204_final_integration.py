"""Bind completed checks to the exact second merge, keeping earlier evidence distinct."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda name: json.loads((F / name).read_bytes())
rawgit = lambda *a: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", "-c", "core.autocrlf=false", *a], cwd=ROOT)
git = lambda *a: rawgit(*a).decode("utf-8").strip()
out = F / "b204-final-integration.json"
assert not out.exists()
record = load("b204-integration-local-commit-v2.json")
HEAD, BASE = record["snapshot"], record["baseCommit"]
assert HEAD == git("rev-parse", "HEAD") == "717b43bf060c2f7b71b1706221dfb73f16f056f2"
assert BASE == git("rev-parse", "origin/main") == "0f533b835c445a96182943042a8bc8a1e520b37a"
assert not git("status", "--porcelain")
assert git("rev-parse", "HEAD^1") == record["previousHead"]
assert git("rev-parse", "HEAD^2") == BASE
for name, digest in record["preservedReviewedBlobs"].items():
    assert sha(rawgit("show", HEAD + ":" + name)) == digest
    assert sha(rawgit("show", record["reviewedSnapshot"] + ":" + name)) == digest
for name, digest in record["preservedUpstreamBlobs"].items():
    assert sha(rawgit("show", HEAD + ":" + name)) == digest
    assert sha(rawgit("show", BASE + ":" + name)) == digest
assert not git("diff", "--name-only", record["previousHead"], HEAD, "--", "tools", ".github", ".gitattributes")
manifest_raw = rawgit("show", HEAD + ":manifest.json")
assert manifest_raw == (ROOT / "manifest.json").read_bytes()
assert sha(manifest_raw) == record["manifestSha256"]
expected = {"audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 0,
            "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
evidence = []


def keep(name):
    path = F / name
    evidence.append({"path": name, "archiveName": name.replace("/", "-"),
                     "sha256": sha(path.read_bytes()), "bytes": path.stat().st_size})


native = []
checks = []
for suffix, snapshot in (("", record["previousHead"]), ("-v2", HEAD)):
    gate_label = "integrated-v1" if not suffix else "integrated-v2"
    gate_dir = "b204-gates-" + gate_label
    assert load(gate_dir + "/results.json") == expected
    audit = load(gate_dir + "/audit.txt")
    assert audit["exactBaseRuntimePreservedOutsideRecordedChanges"] and audit["manifestFresh"]
    assert (audit["draftKanji"], audit["newWords"], audit["changedReusedArticles"],
            audit["requiredReciprocalPairs"], audit["readingDispositions"],
            audit["sourceOnlyOfferedKeys"]) == (6, 6, 6, 12, 19, 0)
    test_path = "b204-integration" + suffix + "-unittest.txt"
    text = (F / test_path).read_text("utf-8-sig")
    match, = re.findall(r"(?m)^Ran (\d+) tests in ([0-9.]+)s\r?$", text)
    assert match[0] == "510" and re.search(r"(?m)^OK\r?$", text)
    assert not re.search(r"(?m)^FAILED(?:\s|\()", text)
    native_path = "b204-integration-native-" + ("v1" if not suffix else "v2") + "/results.json"
    result = load(native_path)
    assert result["snapshot"] == snapshot and len(result["commands"]) == 6
    assert [r["exitCode"] for r in result["commands"]] == [0, 0, 0, 0, 0, 1]
    assert all(r["exitCode"] == r["expectedExitCode"] for r in result["commands"])
    assert result["commands"][-1]["result"] == "result\t5801\t2\t128\t114"
    package_prefix = "b204-integrated-packages-" + snapshot[:12]
    assert load(package_prefix + "-command.json")["exitCode"] == 0
    delivery = load("b204-manifest-" + snapshot[:12] + ".json")
    assert delivery["snapshot"] == snapshot
    assert (delivery["verifiedRuntimeHashes"], delivery["addedRuntimePaths"],
            delivery["modifiedRuntimePaths"], delivery["removedRuntimePaths"]) == (11290, 18, 6, 0)
    assert delivery["manifestSha256"] == result["manifestSha256"]
    assert delivery["contentVersion"] == audit["contentVersion"] == result["contentVersion"]
    expected_words = ["words/ちょっと.md", "words/少し.md"] + (["words/遠い.md"] if suffix else [])
    assert delivery["changedSinceLearnerReview"] == expected_words
    validate = "b204-integration" + suffix + "-validate.txt"
    assert (F / validate).read_text("utf-8-sig").strip() == "0 error(s)"
    for name in (validate, "b204-integration" + suffix + "-manifest.txt", test_path,
                 "b204-manifest-" + snapshot[:12] + ".json",
                 package_prefix + ".txt", package_prefix + "-command.json"):
        keep(name)
    native.append({"path": native_path, "archiveName": gate_label + "-results.json",
                   "label": gate_label, "sha256": sha((F / native_path).read_bytes())})
    for row in result["commands"]:
        prefix = str(Path(native_path).parent).replace("\\", "/")
        for ending in ("-stdout.txt", "-stderr.txt"):
            keep(prefix + "/" + row["name"] + ending)
    checks.append({
        "snapshot": snapshot, "baseCommit": audit["baseCommit"],
        "contentVersion": audit["contentVersion"], "gateExitCodes": expected,
        "gateWrapperExitCode": 1, "tests": {"count": 510, "seconds": float(match[1]),
                                          "exitCode": 0, "log": test_path},
        "limits": "Gate wrapper exit1 is the explicitly reconciled legacy lint, not a fully green lint run. Unit-test completion was observed with exit0; its preserved log contains fixture warnings/output. Native exit1 is the expected rejected-Hiei diagnostic, not shipped content.",
    })
diagnostic = load("b204-integrated-v2-diagnostics.json")
assert diagnostic["baseCommit"] == BASE and diagnostic["integratedSnapshot"] == HEAD
assert diagnostic["contentVersion"] == record["contentVersion"]
assert diagnostic["baselineReproduction"] == load("b204-six-review-v1-diagnostics.json")["baselineReproduction"]
keep("b204-integrated-v2-diagnostics.json")
keep("b204-publisher-parent-red.txt")
regression = load("b204-publisher-parent-regression.json")
assert regression["validRepeatedMergeAccepted"] and regression["originalMergeAccepted"]
assert len(regression["rejectedControls"]) == 4 and regression["noAuthenticationCommitOrPushExecuted"]
assert sha((F / "b204-publication-v2-effective.py").read_bytes()) == regression["publisherSha256"]
record.update(
    checks=checks, evidenceFiles=evidence, nativeResults=native,
    gateDirectories=["b204-gates-integrated-v1", "b204-gates-integrated-v2"],
    diagnosticSha256=sha((F / "b204-integrated-v2-diagnostics.json").read_bytes()),
    limits=[
        "All24 independently reviewed runtime blobs remain byte-exact. Three accepted upstream word changes and validator/documentation changes are preserved; the aggregate manifest is regenerated.",
        "Independent reviews/render observations remain bound to0633. Both integration rounds have separately recorded local tests, native inputs, immutable Git exports and package budgets; none is silently relabeled as the other.",
        "Legacy lint remains11 errors/32 warnings with exact baseline/contract dispositions. The current-baseline diagnostic reproduces every reviewed signal and retained-card binding.",
        "Five positive finite native replays pass; the private rejected比叡山 alternative still exposesひえいさん as wrong114/128 times. Source-sliced code is not an Android/device or arbitrary-pool certification.",
        "The publisher parent regression reproduces the old single-merge assumption, accepts both real valid merge graphs after the fix and rejects four invalid metadata/ancestry controls without authenticating or publishing.",
        "This is local integrated evidence only. Signed fast-forward publication, every outgoing GitHub signature, exact public CI, immutable ZIP and anonymous indexed-package verification remain pending.",
    ],
)
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": HEAD, "baseCommit": BASE, "reviewedBlobs": 24,
                  "integrationRounds": len(checks), "latestTests": checks[-1]["tests"],
                  "runtimeHashes": 11290, "runtimePublished": False}))
