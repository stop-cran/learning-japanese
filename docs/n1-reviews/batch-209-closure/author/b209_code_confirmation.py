"""Freeze a bounded code-only confirmation; learner reviews stay at f58."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
FIRST = "f58b959706e0b96ab087a58c9a4fdfcde6e56e03"
FINAL = "a1aa440db479c2d22fb742971b93ef4ebd2d895d"
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
git = lambda *args: subprocess.check_output(
    ["git", "-c", "core.quotepath=false", *args], cwd=ROOT)
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
assert git("rev-parse", "HEAD").decode().strip() == FINAL
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain")
changed = git("diff", "--name-only", FIRST, FINAL).decode().splitlines()
assert set(changed) == {
    "tools/validate.py", "tools/audit_n1_batch.py", "tools/test_validate.py",
    "tools/test_audit_n1_batch.py", "docs/n1-authoring-notes.md",
}
manifest_raw = git("show", FINAL + ":manifest.json")
assert manifest_raw == git("show", FIRST + ":manifest.json")
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "dd8ea675258e6a6f"
ledger = json.loads(git("show", FIRST + ":docs/n1-sources/batch-209-progress.json"))
article_paths = ({f"kanji/{character}.md" for character in ledger["membership"]}
                 | {row["article"] for row in ledger["supportMappings"] if row["newArticle"]}
                 | {row["article"] for row in ledger["changedReusedPassages"]})
assert len(article_paths) == 17
articles = {}
for name in sorted(article_paths):
    current = git("show", FINAL + ":" + name)
    assert current == git("show", FIRST + ":" + name)
    articles[name] = {"rawGitSha256": sha(current), "runtimeSha256": manifest["files"][name],
                      "byteIdenticalToLearnerReviewedSnapshot": True}
native = load(F / "b209-native-strict-list" / "report.json")
code_binding = {}
for name, digest in native["sourceFiles"].items():
    current = (ROOT / name).read_bytes()
    if name.startswith("tools/"):
        assert sha(current) == digest, name
    else:
        assert sha(current.replace(b"parser accepts them", b"parser can split them")) == digest
    committed = git("show", FINAL + ":" + name)
    assert current.replace(b"\r\n", b"\n") == committed.replace(b"\r\n", b"\n")
    code_binding[name] = {
        "executionRawSha256": digest, "currentRawSha256": sha(current),
        "committedSha256": sha(committed), "codeUnchangedAfterProbe": name.startswith("tools/"),
    }
bindings = {
    "snapshot": FINAL, "learnerReviewedSnapshot": FIRST, "baseCommit": BASE,
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "changedPaths": changed, "articles": articles, "nativeProbeBindings": code_binding,
    "postProbeDocumentationChange": "Only 'parser can split them' became 'parser accepts them', "
                                    "to describe the quoted-comma result precisely.",
    "limits": "C1/C2/C3 learner confirmations identify f58; they are carried by exact blob equality, "
              "not represented as fresh article reads at a1aa. The new C2 task concerns code only.",
}
(F / "b209-strict-list-final-bindings.json").write_bytes(encode(bindings))
OUT = F / "b209-code-confirmation-a1aa440db479"
assert not OUT.exists()
OUT.mkdir()
inventory = {}


def emit(name, text):
    chunks, block = [], ""
    for line in text.splitlines(keepends=True):
        if block and len((block + line).encode()) > 16500:
            chunks.append(block)
            block = ""
        block += line
    if block:
        chunks.append(block)
    for index, chunk in enumerate(chunks, 1):
        target = f"{name}-{index:02d}.txt"
        payload = chunk.encode()
        (OUT / target).write_bytes(payload)
        inventory[target] = {"sha256": sha(payload), "bytes": len(payload),
                             "lines": len(chunk.splitlines())}


def excerpt(name, ranges):
    raw = git("show", FINAL + ":" + name)
    lines = raw.decode().splitlines()
    return "".join(
        f"=== {name} @ {FINAL}; lines {first}-{min(last, len(lines))}; "
        f"full blob SHA256 {sha(raw)} ===\n"
        + "\n".join(f"L{i}:{lines[i-1]}" for i in range(first, min(last, len(lines)) + 1)) + "\n\n"
        for first, last in ranges)


snapshot = {
    "snapshot": FINAL, "learnerReviewedSnapshot": FIRST, "baseCommit": BASE,
    "contentVersion": manifest["contentVersion"], "scope": "C2 code/integration F4 confirmation only",
    "readFirst": ["changes-01.txt", "validator-01.txt", "audit-01.txt"],
    "evidence": "Actual audit reproduction: six accepted invalid cases; canonical parser: two more. "
                "The eight failing subtests preceded the implementation. All151 related tests and "
                "526 full tests now pass; canonical validation and actual B209 audit exit0. "
                "A fresh36-case JVM probe uses the pinned real FrontMatter class:14 repository accepts, "
                "15 native accepts; the sole expected subset difference is a quoted comma.",
    "changeScope": "One shared string-syntax helper feeds the N1 reused-alternatives guard and the "
                   "validator's existing list-declaration checks (word exclusions/distractors/alternatives, "
                   "kanji curated readings/exclusions). Generic header projection is intentionally unchanged. "
                   "No blanket claim that every header field now matches every native schema rule.",
    "preserved": "Plain/single declaration checks, decoded field-set equality, old/new raw checks, "
                 "recorded additive order/uniqueness/non-self/identifier decisions, target existence, "
                 "exact passages and unrelated metadata/hints.",
    "limits": "Raw syntax probes are not valid article-ID or full-import certifications. "
              "No new learner edits or current pixels in this code task; existing learner receipts remain at f58. "
              "Full-suite duplicate ZIP and retry messages belong to negative fixtures. Legacy lint remains "
              "the previously recorded failure, not a new green gate. No publication.",
}
(OUT / "snapshot.txt").write_bytes(encode(snapshot))
inventory["snapshot.txt"] = {
    "sha256": sha((OUT / "snapshot.txt").read_bytes()),
    "bytes": (OUT / "snapshot.txt").stat().st_size,
    "lines": len((OUT / "snapshot.txt").read_text("utf-8").splitlines()),
}
emit("changes", git("diff", "--no-ext-diff", FIRST, FINAL).decode())
emit("validator", excerpt("tools/validate.py", [(1, 299)]))
emit("audit", excerpt("tools/audit_n1_batch.py", [(1, 199), (714, 818)]))
emit("audit-tests", excerpt("tools/test_audit_n1_batch.py", [(1, 344)]))
emit("validator-tests", excerpt("tools/test_validate.py", [(1, 111), (650, 735)]))
emit("contract", excerpt("docs/n1-authoring-notes.md", [(437, 466)]))
emit("native-reference", (F / "b209-mechanical-b844f9b66ce9" /
                          "android-FrontMatter-01.txt").read_text("utf-8"))
emit("native-probe", (F / "b209-native-strict-list" / "report.json").read_text("utf-8")
     + "\n=== Executed native source ===\n"
     + (F / "b209-native-strict-list" / "N1StrictStringList.kt").read_text("utf-8")
     + "\n=== Raw native stdout (values Base64-encoded) ===\n"
     + (F / "b209-native-strict-list" / "stdout.tsv").read_text("utf-8"))
emit("red", (F / "b209-strict-list-red.txt").read_text("utf-8"))
emit("green", "".join(
    f"=== {name} ===\n" + (F / name).read_text("utf-8") + "\n"
    for name in ("b209-strict-list-green-targeted.txt", "b209-strict-list-green-full.txt",
                 "b209-strict-list-validate.txt", "b209-strict-list-audit.json")))
emit("bindings", encode(bindings).decode())
emit("prior-c2", (F / "b209-review-runs" / "consistency" /
                  "confirmation-v1" / "report-1.md").read_text("utf-8"))
(OUT / "inventory.json").write_bytes(encode(inventory))
print(json.dumps({"snapshot": FINAL, "packet": str(OUT), "files": len(inventory),
                  "maxTextBytes": max(row["bytes"] for row in inventory.values()),
                  "unchangedLearnerArticles": len(articles)}))
