"""Apply the single historical-count clarification and preserve both earlier drafts."""
import difflib
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
old = F / "b208-checkpoint-review-11b6608ff3a9-v2"
draft = F / "b208-issue-comment.md"
original = (old / "01-draft.md").read_bytes()
assert draft.read_bytes() == original
assert sha(original) == "b012860c7e510b1a28b7935aca7fa337ed750c768a38680367d44b72017653d3"
before = "Its 1,065-delivered/163-absent figures describe the accepted pre-push base."
after = "Its 1,065-delivered/163-absent figures describe the accepted pre-push base (before B208's six new kanji were published)."
assert original.decode().count(before) == 1
revised = original.decode().replace(before, after).encode()
final = old.with_name("b208-checkpoint-review-11b6608ff3a9-v3")
assert not final.exists()
final.mkdir()
inventory = {}
for name, row in json.loads((old / "inventory.json").read_bytes()).items():
    raw = (old / name).read_bytes()
    assert sha(raw) == row["sha256"]
    value = revised if name == "01-draft.md" else raw
    (final / name).write_bytes(value)
    inventory[name] = {"sha256": sha(value), "bytes": len(value), "lines": len(value.splitlines())}
(final / "inventory.json").write_bytes(encode(inventory))
diff = "".join(difflib.unified_diff(original.decode().splitlines(True), revised.decode().splitlines(True),
                                   fromfile="checkpoint-v2", tofile="checkpoint-v3")).encode()
report = F / "b208-checkpoint-reviews" / "comprehensibility-report-1.md"
receipt_path, = (F / "b208-checkpoint-reviews").glob("comprehensibility-*-receipt.json")
receipt = json.loads(receipt_path.read_bytes())
assert sha(report.read_bytes()) == receipt["reports"][0]["sha256"]
confirmation = F / "b208-checkpoint-clarity-correction-11b6608ff3a9"
assert not confirmation.exists()
confirmation.mkdir()
contents = {
    "snapshot.txt": (
        "Receipt/main:11b6608ff3a9f4323d45205699b7cfc57a3a3184\n"
        f"Previous draft:{sha(original)}\nFinal draft:{sha(revised)}\n"
        "Scope: one historical-count parenthetical; all other wording and shared evidence unchanged.\n"
    ).encode(),
    "01-draft.md": revised, "02-draft.diff": diff, "03-original-report.md": report.read_bytes(),
}
for name, raw in contents.items():
    (confirmation / name).write_bytes(raw)
(confirmation / "inventory.json").write_bytes(encode({
    name: {"sha256": sha(raw), "bytes": len(raw), "lines": len(raw.splitlines())}
    for name, raw in contents.items()
}))
proof = {
    "originalDraftSha256": sha(original), "revisedDraftSha256": sha(revised),
    "originalPacketInventorySha256": sha((old / "inventory.json").read_bytes()),
    "revisedPacketInventorySha256": sha((final / "inventory.json").read_bytes()),
    "before": before, "after": after, "otherBytesUnchanged": True,
    "originalReviewReceipt": receipt_path.relative_to(F).as_posix(),
    "originalReviewReceiptSha256": sha(receipt_path.read_bytes()),
    "finding": "checkpoint-C3-F1",
    "disposition": "implemented; original-reviewer confirmation pending",
    "scope": "The historic total already includes six N2 placements. The parenthetical states it predates the six B208 additions; no count, identity or delivery fact changes.",
}
path = F / "b208-checkpoint-clarity-implementation.json"
assert not path.exists()
path.write_bytes(encode(proof))
draft.write_bytes(revised)
print(json.dumps({"draftSha256": sha(revised), "packet": str(final),
                  "inventorySha256": sha((final / "inventory.json").read_bytes()),
                  "confirmationPacket": str(confirmation), "oneReplacementOnly": True}))
