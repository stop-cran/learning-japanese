"""Freeze the bounded B203 audit-code follow-up, without changing old packets."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
PARENT = "fa83f731a870bb959707f7cd64e4b54c7b8a69bf"
HEAD = "d4454ffa0fe3c8132d6715cc60cba7795e955569"
REVIEWER = "094c176a-b8a5-4f0e-b6d4-975fad117e06"
OUT = F / ("b203-code-followup-" + HEAD[:12])
CHECKS = F / "b203-audit-edge-final-checks"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def blob(name, revision=HEAD):
    return git("show", revision + ":" + name)


assert git("rev-parse", "HEAD").decode().strip() == HEAD
assert not git("status", "--porcelain")
assert git("rev-parse", "HEAD^").decode().strip() == PARENT
changed = set(git("diff", "--name-only", PARENT, HEAD).decode().splitlines())
assert changed == {
    "tools/audit_n1_batch.py", "tools/audit_n1_pilot.py",
    "tools/test_audit_n1_batch.py", "docs/n1-authoring-notes.md",
}
assert git("log", "-1", "--format=%G?").strip() == b"G"
results = json.loads((CHECKS / "results.json").read_bytes())
input_bindings = {}
for name, expected in results["inputs"].items():
    committed = blob(name)
    working = ROOT.joinpath(*name.split("/")).read_bytes()
    assert sha(working) == expected, name
    assert committed.replace(b"\r\n", b"\n") == working.replace(b"\r\n", b"\n"), name
    assert sha(committed) == expected or name == "tools/validate.py", name
    input_bindings[name] = {
        "testedWorkingSha256": expected, "committedSha256": sha(committed),
        "byteIdentical": committed == working, "normalizedTextIdentical": True,
    }
assert blob("manifest.json") == blob("manifest.json", PARENT)
assert json.loads(blob("manifest.json"))["contentVersion"] == "b088cf159de0befb"
OUT.mkdir()
required = []
bindings = {}


def write(name, raw, required_read=False):
    target = OUT / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    if required_read:
        required.append(name)


def shards(stem, raw, source, start=1, end=None, required_read=True):
    original = raw.decode("utf-8-sig").replace("\r\n", "\n").splitlines()
    end = len(original) if end is None else end
    selected = original[start - 1:end]
    bindings[source] = {"sha256": sha(raw), "bytes": len(raw), "lines": len(original)}
    for offset in range(0, len(selected), 120):
        first = start + offset
        rows = selected[offset:offset + 120]
        text = f"SOURCE: {source}; lines {first}-{first + len(rows) - 1}\n\n"
        text += "\n".join(rows) + "\n"
        write(f"{stem}-{offset // 120 + 1:02}.txt", text.encode("utf-8"), required_read)


overview = f"""B203 original consistency reviewer: audit-code follow-up only

Signed local snapshot: {HEAD}
Parent / accepted learner review snapshot: {PARENT}
Accepted delivery base: 32498175e80dfa17a5c3846d5a3c058bcd053bcd
Content version: b088cf159de0befb

Only the four named nonruntime files changed. All learner files, source/ledger
records, strokes, manifest and native/render inputs remain byte-identical to
the parent snapshot. Carry the prior learner verdicts and qualified limits;
this packet does not request another linguistic or visual review.

Close the two original code findings: raw numeric/boolean-looking cues changing
without a separate decision; valid embedded '---' or lone '-'/'?' being rejected
or truncated. The coupled ordinary audit metadata reader used the same old
split/YAML path, so the shared helper now serves it and reuse verification.
Check the documented restriction, exact passage checks, other metadata equality,
raw declaration handling and relevant compatibility, not just the positive cue.

The retained commands ran with dirty parent HEAD before this signed commit;
the four changed files and manifest bind byte-for-byte to this commit. Unchanged
validate.py was tested as a CRLF checkout of its LF Git blob; both hashes and
the exact tested copy are retained, with equality after newline normalization.
The first packet-builder attempt stopped on that strict byte-binding assertion
before creating its output. No test or runtime result was changed. These commands
are not relabeled as fresh post-commit execution.
Reference RED uses original parent batch/pilot modules
with current tests: 42 tests, 11 expected failures. Current 42 tests and the
507-test suite pass. Validator, manifest builder and real B203 audit exit 0.
Old/new metadata is equal across all 7,828 current cards; this corpus comparison
does not replace the synthetic raw-cue regression cases.

All four changed files already had CRLF in the parent's Git blobs. They retain
CRLF and have no trailing spaces/tabs. Default git diff --check calls CR trailing
whitespace; process-only core.whitespace=cr-at-eol passes. No persistent Git
configuration or file-ending normalization was made.

Required reads are listed in bindings.json. Complete code files, raw command
logs and the runner are also retained, with immutable hashes. Use bounded serial
reads; do not infer delivery from an inventory check. No parallel tool calls,
subagents, edits, new publication or device claims. State actual runtime model
and your findings/limits, retaining the original report unchanged.
"""
write("snapshot.txt", overview.encode("utf-8"), True)

for name in sorted(changed | {"tools/validate.py", "tools/test_validate.py"}):
    write("raw/" + name, blob(name))
write("raw/tested-validate.py", (ROOT / "tools" / "validate.py").read_bytes())
shards("batch-reuse", blob("tools/audit_n1_batch.py"), "tools/audit_n1_batch.py", 1, 142)
shards("pilot", blob("tools/audit_n1_pilot.py"), "tools/audit_n1_pilot.py")
shards("tests", blob("tools/test_audit_n1_batch.py"), "tools/test_audit_n1_batch.py")
shards("validator", blob("tools/validate.py"), "tools/validate.py", 74, 219)
shards("delimiter-tests", blob("tools/test_validate.py"), "tools/test_validate.py", 790, 818)
diff = git("diff", "--no-ext-diff", "--no-color", PARENT, HEAD)
write("raw/code.diff", diff)
shards("code-diff", diff, "git diff " + PARENT + ".." + HEAD)
report = (F / "b203-confirmation-runs" / "consistency-report-1.md").read_bytes()
write("raw/original-confirmation.md", report)
shards("original-findings", report, "original consistency confirmation", 39, 43)
write("checks/results.json", (CHECKS / "results.json").read_bytes(), True)
for command in results["commands"]:
    label = command["label"]
    for stream in ("stdout", "stderr"):
        source = CHECKS / f"{label}-{stream}.txt"
        raw = source.read_bytes()
        assert sha(raw) == command[stream + "Sha256"], source
        write("checks/" + source.name, raw)
        if raw and (label in {"reference-red", "targeted-green", "metadata-corpus", "batch-audit"}
                    or label == "full-suite" and stream == "stderr"):
            shards("proof-" + label + "-" + stream, raw, source.name)
runner = (F / "b203_audit_edge_checks.py").read_bytes()
write("raw/verification-runner.py", runner)
shards("verification-runner", runner, "b203_audit_edge_checks.py")
write("bindings.json", (json.dumps({
    "snapshot": HEAD, "parent": PARENT, "changedPaths": sorted(changed),
    "sourceBindings": bindings, "testedInputBindings": input_bindings, "requiredReads": required,
    "limits": "Text shards normalize CRLF and add source/range labels; raw files retain exact bytes.",
}, ensure_ascii=False, indent=2) + "\n").encode())
events = (F.parent.parent / REVIEWER / "events.jsonl").read_bytes()
write("review-prefix.json", (json.dumps({
    "sessionId": REVIEWER, "eventBytes": len(events), "eventSha256": sha(events),
    "scope": "All events before this code follow-up; hash only, no transcript publication.",
}, indent=2) + "\n").encode())
inventory = {}
for path in sorted(OUT.rglob("*")):
    if path.is_file():
        raw = path.read_bytes()
        inventory[path.relative_to(OUT).as_posix()] = {
            "sha256": sha(raw), "bytes": len(raw),
            "lines": len(raw.decode("utf-8-sig").splitlines()),
        }
write("inventory.json", (json.dumps(inventory, ensure_ascii=False, indent=2) + "\n").encode())
print(json.dumps({
    "snapshot": HEAD, "packet": str(OUT), "files": len(inventory),
    "requiredReads": len(required), "inventorySha256": sha((OUT / "inventory.json").read_bytes()),
    "manifestSha256": sha(blob("manifest.json")),
}))
