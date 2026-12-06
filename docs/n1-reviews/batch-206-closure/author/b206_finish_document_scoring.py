"""Close the observed formatting trials without asserting a rubric pass."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
S = F / "b206-document-scores"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
lint = Path(r"C:\Users\romanko\AppData\Local\agency\plugins\sessions\agency-plugin-dYNBCCzNvCf0qdn8.p29100\root-1\ada-katana\lib\ada_readability.py")
assessed = load(S / "round-2-render-assessment.json")
retained = assessed["correctedScores"]["1"]
snapshot = load(S / "round-1.json")["snapshot"]
assert all(sha((ROOT / name).read_bytes()) == row["rawSha256"] for name, row in snapshot.items())
trial = F / "b206-format-trial3"
capture = load(trial / "capture.json")
assert sha((trial / "孟春.md").read_bytes()) == capture["sourceSha256"]
assert all(sha((trial / row["image"]).read_bytes()) == row["sha256"] for row in capture["captures"])
result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(lint), "lint", "--file",
                         str(trial / "孟春.md"), "--kind", "doc"], capture_output=True)
assert result.returncode == 0
record = {
    "round": 3, "scores": retained, "snapshot": snapshot,
    "testedArticle": "words/孟春.md", "installed": False,
    "attempt": "Separate the same four comparison statements into bullets; no lexical change.",
    "observation": "The actual desktop and 390px mobile images are readable without horizontal travel. The generic comparison-table hard check still fails, and the other nine dimensions retain their preceding ratings. No scored gain is claimed.",
    "decision": "reject-no-gain", "readability": result.stdout.decode("utf-8-sig"),
    "captureSha256": sha((trial / "capture.json").read_bytes()),
    "actuallyViewedImages": {row["image"]: row["sha256"] for row in capture["captures"]},
    "stoppingReason": "Two consecutive formatting trials without a retained gain. Keep the 奎 clarity correction from round 1 and stop the formatting experiment below target.",
    "finalAverage": sum(map(sum, retained.values())) / 90,
    "targetMet": False,
    "belowTarget": "All nine new articles retain scannability 3 under the strict generic comparison-table check; each averages 4.4. This does not establish a linguistic or native-reader defect, nor exhaust all possible presentations.",
    "renderPending": "Final candidate coverage still requires the remaining unchanged mobile/table images and the corrected 奎 desktop/mobile views.",
}
assert not (S / "round-3.json").exists()
(S / "round-3.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

logs = F / "b206-author-final-gates-v1"
rows = load(logs / "readability.json")
failed = [row for row in rows if row["exitCode"]]
assert len(rows) == 12 and len(failed) == 1 and failed[0]["article"] == "kanji/壮.md"
base = subprocess.check_output(["git", "show", "12d2748770667f2a39a975d090d441b1b11e4733:kanji/壮.md"])
baseline = logs / "baseline-壮.md"
assert not baseline.exists()
baseline.write_bytes(base)
old = subprocess.run([sys.executable, "-B", "-X", "utf8", str(lint), "lint", "--file",
                      str(baseline), "--kind", "doc"], capture_output=True)
assert old.returncode == 1 and b"FAIL  filler        robust" in old.stdout
current = (ROOT / "kanji" / "壮.md").read_text("utf-8")
original = base.decode().replace("\r\n", "\n")
before_robust = [line for line in original.splitlines() if "robust" in line]
after_robust = [line for line in current.splitlines() if "robust" in line]
assert before_robust == after_robust
disposition = {
    "originalHelperExitCode": 1,
    "canonicalValidate": "0 errors", "canonicalAudit": load(logs / "audit.txt"),
    "newArticleReadability": {"articles": 9, "checksPassed": 18},
    "wholeChangedArticleReadability": {"articles": 12, "passingArticles": 11, "failingArticles": 1},
    "retainedFailure": {"article": "kanji/壮.md", "current": failed[0], "baselineExitCode": old.returncode,
                        "baselineOutput": old.stdout.decode("utf-8-sig"), "baselineGitBlobSha256": sha(base),
                        "identicalFlaggedLines": before_robust,
                        "disposition": "The generic filler pattern flags the literal inherited sense word robust. The same lines fail on the accepted base; B206 only adds the 宏壮 backlink/example. Preserve this valid existing gloss and raw failure rather than changing the article or weakening the checker."},
    "scope": "The finalizer's assumption that all twelve whole articles would pass was false. Its already-written v3 seal, validator, manifest and canonical audit are intact; this follow-up classifies the exact preserved-baseline failure, not a rerun or fabricated all-green result.",
}
(logs / "readability-disposition.json").write_text(json.dumps(disposition, ensure_ascii=False, indent=2) + "\n",
                                                 "utf-8", newline="\n")
print(json.dumps({"retainedAverage": record["finalAverage"], "targetMet": False,
                  "formattingTrialsRejected": 2, "newArticleReadability": "18/18",
                  "retainedDiagnostic": "壮: robust; baseline unchanged"}))
