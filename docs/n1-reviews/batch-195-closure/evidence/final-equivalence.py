"""Verify the exact source-name-only correction without relabelling earlier executions."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
OLD = "78a7e23033119d306e842fc7bfc65ad1d7c92723"
FINAL = "2b25bc17b11d565c6683d2bce9ae79d79c09f74b"
INITIAL = "ff8843d33e3df69a78b28bdb05475bc7ea859cfd"
BASE = "409bf86e6db7e641f5fdf9eb4b2676a6e6c57e1b"
git = lambda *a: subprocess.check_output(["git", "-c", "core.quotepath=false", *a])
sha = lambda b: hashlib.sha256(b).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert git("rev-parse", "HEAD").decode().strip() == FINAL and not git("status", "--porcelain")
assert git("rev-parse", FINAL + "^").decode().strip() == OLD
changed = set(git("diff", "--name-only", "-z", OLD, FINAL).decode().split("\0")[:-1])
assert changed == {"kanji/逐.md", "kanji/遵.md", "manifest.json"}
for ch in "逐遵":
    name = f"kanji/{ch}.md"
    before = git("show", OLD + ":" + name)
    after = git("show", FINAL + ":" + name)
    old = b"KANJIDIC2 and Kanjipedia also list the on reading "
    new = b"Kanjipedia also lists the on reading "
    assert before.count(old) == 1 and before.replace(old, new) == after
    assert before.split(b"---", 2)[1] == after.split(b"---", 2)[1]
manifest_bytes = git("show", FINAL + ":manifest.json")
manifest = json.loads(manifest_bytes)
old_manifest = json.loads(git("show", OLD + ":manifest.json"))
assert manifest["contentVersion"] == "b4e676e19df1aa28"
assert manifest.keys() == old_manifest.keys()
assert set(manifest["files"]) == set(old_manifest["files"])
assert {p for p, h in manifest["files"].items() if h != old_manifest["files"][p]} == {
    "kanji/逐.md", "kanji/遵.md"}
for key in manifest:
    if key not in {"files", "contentVersion"}:
        assert manifest[key] == old_manifest[key], key
proof_names = ["b195-meaning-regressions.json", "b195-meaning-all-targets.json",
               "b195-kanji-meaning-proof.json", "b195-word-reading-proof.json",
               "b195-reverse-kanji.json"]
prior_audit = json.loads((F / "b195-integrated-audit.json").read_bytes())
assert prior_audit["snapshot"] == OLD and prior_audit["stockBatchAudit"]["manifestFresh"]
record = dict(
    snapshot=FINAL, proofExecutionSnapshot=OLD, contentVersion=manifest["contentVersion"],
    manifestSha256=sha(manifest_bytes), exactChangedPaths=sorted(changed),
    correction="Only the source name in two existing Notes sentences changes: "
               "KANJIDIC2 and Kanjipedia -> Kanjipedia. The frozen metadata does not establish "
               "the extra readings; the independently inspected Kanjipedia entries do.",
    allQuizFrontMatterByteIdentical=True, allWordArticleBlobsByteIdentical=True,
    allOtherSourceAndRuntimeBlobsByteIdentical=True,
    priorComposedAuditSha256=sha((F / "b195-integrated-audit.json").read_bytes()),
    priorComposedRuntimeDelta=prior_audit["composedRuntimeDelta"],
    proofFiles={p: sha((F / p).read_bytes()) for p in proof_names},
    limits="The expensive selector proofs were executed on 78a7e230, not rerun or relabelled. "
           "Their complete word inputs, kanji front matter, selector code and source records are "
           "byte-identical at this final snapshot. New prose/source attribution is separately "
           "reviewed and rerendered. The exact two replacements are additional checked steps "
           "after the preserved composed batch-plus-correction audit.",
)
(F / "b195-final-equivalence.json").write_bytes(encode(record))
P = F / ("b195-confirm-" + FINAL[:12])
P.mkdir(exist_ok=True)


def save(name, value):
    p = P / name
    if p.exists():
        assert p.read_bytes() == value, name
    else:
        p.write_bytes(value)


old_packet = F / ("b195-confirm-" + OLD[:12])
for name in ["sources.diff", "sources.txt", "correction-families.xml", "quiz-delta.json",
             "integration.diff", "integration-articles.txt", "integration-audit.json", "integration-audit.py"]:
    save(name, (old_packet / name).read_bytes())
save("proof-equivalence.json", encode(record))
runtime = git("diff", "--name-only", "-z", INITIAL, "77ef93f46d47e922c18170c961f77454fe8422e3",
              "--", "kanji", "words").decode().split("\0")[:-1]
assert len(runtime) == 14
save("learner.diff", git("diff", "--no-color", "--unified=5", INITIAL, FINAL, "--", *runtime))
save("attribution.diff", git("diff", "--no-color", "--unified=5", OLD, FINAL, "--", "kanji/逐.md", "kanji/遵.md"))
save("articles.txt", b"\n".join(b"FILE " + p.encode() + b"\n" + git("show", FINAL + ":" + p)
                                for p in runtime))
save("reconciliation.md", (F / "b195_reconciliation.md").read_bytes())
save("overview.txt", (
    f"B195 final bounded confirmation: initial {INITIAL}; integrated proof execution {OLD}; final {FINAL}.\n"
    f"Base/publication baseline {BASE}; final contentVersion {manifest['contentVersion']}.\n"
    "learner.diff is the complete B195 reconciliation against the original blind snapshot. "
    "attribution.diff is only the latest two-line source-name correction from the first correctness confirmation.\n"
    "Kanjipedia, not the frozen KANJIDIC2 record, supports supplemental 逐ジク and 遵シュン. "
    "Both Notes now name only Kanjipedia; no reading, title, distractor, exclusion, word, identity or study key changes.\n"
    "The 94-file original blind packet and all B195 source/membership files remain unchanged. "
    "The separate issue-71 repair is unchanged and retains its own independent review.\n"
    "quiz-delta.json and integration-audit.json retain their actual 78a7e230 execution snapshot; "
    "proof-equivalence.json verifies exact two body replacements and unchanged complete quiz inputs at the final snapshot. "
    "No old run is relabelled. Final render and package checks are separate fresh runs.\n"
    "The stock single-batch audit still rejects the separate repair. Its unchanged audit on exact77ef93f4, "
    "the exact disjoint #71 delta and union, and the final two source-only replacements form the explicit composition.\n"
    "978 additions physically present, only968 published; after acceptance B195 delivers ten, leaving250 "
    "(55 Joyo +195 name-use). #71 adds one separately owned word and zero kanji.\n"
).encode())
print(json.dumps(record, ensure_ascii=False))
