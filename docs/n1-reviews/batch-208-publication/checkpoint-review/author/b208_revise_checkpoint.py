"""Preserve v1 and apply only the checkpoint review's bounded wording changes."""
import difflib
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
packet = F / "b208-checkpoint-review-11b6608ff3a9"
original = (packet / "01-draft.md").read_bytes()
draft = F / "b208-issue-comment.md"
assert draft.read_bytes() == original
assert sha(original) == "dd800659190775eb10f3c0e73b73647c38be7f221cfc298ab9238c14031f9d48"
replacements = [
    ("The four pre-existing source members and 妖 exception are separate. ", ""),
    ("All five newly pushed commits are GitHub-verified as `stop-cran`.",
     "GitHub reports valid signatures for all five commits; each lists `stop-cran` as author and committer."),
    ("All 21 article scopes are CLEAN in those facets and scoped coverage, not exhaustively certified. Eight unchanged bodies carry earlier verdicts; thirteen changed bodies have the documented confirmations.",
     "All 21 article scopes are CLEAN in those facets and scoped coverage, not exhaustively certified. Retained verdicts cover changed passages and batch interactions only. Eight unchanged bodies carry earlier verdicts; thirteen changed bodies were covered across the confirmation rounds."),
    ("For 俊彦, exact 俊足 now earns one-way alternative credit; しゅんそく earns kana-only credit.",
     "For 俊彦, written 俊足 gets one-way `Alternative` credit; しゅんそく gets `KanaOnly`, matched to 俊足."),
    ("Of 31 supplied Type cases, only the two 俊彦 alternatives change grades; the other 29 do not.",
     "Of 31 supplied Type inputs, only the written 俊足 and kana しゅんそく inputs for 俊彦 change grades; the other 29 do not."),
    ("Next: remaining name-use batches and final reconciliation. Font additions follow N1 content completion; no next kanji batch has started.",
     "Plan: continue the remaining name-use batches and final reconciliation; address font coverage after N1 content completion."),
]
text = original.decode()
for before, after in replacements:
    assert text.count(before) == 1, before
    text = text.replace(before, after)
revised = text.encode()
final_packet = packet.with_name(packet.name + "-v2")
assert not final_packet.exists()
contents = {}
for name, row in json.loads((packet / "inventory.json").read_bytes()).items():
    raw = (packet / name).read_bytes()
    assert sha(raw) == row["sha256"]
    contents[name] = revised if name == "01-draft.md" else raw
final_packet.mkdir()
for name, raw in contents.items():
    (final_packet / name).write_bytes(raw)
inventory = {name: {"sha256": sha(raw), "bytes": len(raw), "lines": len(raw.splitlines())}
             for name, raw in contents.items()}
(final_packet / "inventory.json").write_bytes(encode(inventory))
changes = "".join(difflib.unified_diff(original.decode().splitlines(True), text.splitlines(True),
                                      fromfile="checkpoint-v1", tofile="checkpoint-v2")).encode()
report = F / "b208-checkpoint-reviews" / "consistency-report-1.md"
receipt_path, = (F / "b208-checkpoint-reviews").glob("consistency-*-receipt.json")
receipt = json.loads(receipt_path.read_bytes())
assert len(receipt["reports"]) == 1 and sha(report.read_bytes()) == receipt["reports"][0]["sha256"]
correction = {
    "originalDraftSha256": sha(original), "revisedDraftSha256": sha(revised),
    "originalPacketInventorySha256": sha((packet / "inventory.json").read_bytes()),
    "revisedPacketInventorySha256": sha((final_packet / "inventory.json").read_bytes()),
    "originalReviewReceipt": receipt_path.relative_to(F).as_posix(),
    "originalReviewReceiptSha256": sha(receipt_path.read_bytes()),
    "disposition": "implemented; original-reviewer confirmation pending",
    "otherBytesUnchanged": True,
    "changes": [{"before": before, "after": after} for before, after in replacements],
    "reconciliation": [
        {"id": "checkpoint-C2-F1", "status": "implemented",
         "reason": "Separate GitHub signature validity from author/committer logins; no signing-key owner is inferred."},
        {"id": "checkpoint-C2-F2", "status": "implemented",
         "reason": "Omit unneeded background accounting unsupported by this packet; explicitly label sequencing as a plan and remove the next-batch status claim."},
        {"id": "checkpoint-C2-optional-scope", "status": "implemented",
         "reason": "Clarify retained-passage and across-round confirmation scopes."},
        {"id": "checkpoint-C2-optional-Type", "status": "implemented",
         "reason": "One written alternative and its kana input are distinguished with their actual grades."},
    ],
}
confirmation = F / "b208-checkpoint-correction-11b6608ff3a9"
assert not confirmation.exists()
confirmation.mkdir()
confirmation_files = {
    "snapshot.txt": (
        "Receipt/main:11b6608ff3a9f4323d45205699b7cfc57a3a3184\n"
        f"Original draft:{sha(original)}\nFinal draft:{sha(revised)}\n"
        "Scope: original consistency review's wording confirmation only; unchanged delivery/source evidence carries.\n"
    ).encode(),
    "01-draft.md": revised, "02-draft.diff": changes,
    "03-original-report.md": report.read_bytes(),
}
for name, raw in confirmation_files.items():
    (confirmation / name).write_bytes(raw)
(confirmation / "inventory.json").write_bytes(encode({
    name: {"sha256": sha(raw), "bytes": len(raw), "lines": len(raw.splitlines())}
    for name, raw in confirmation_files.items()
}))
proof_path = F / "b208-checkpoint-correction.json"
assert not proof_path.exists()
proof_path.write_bytes(encode(correction))
draft.write_bytes(revised)
print(json.dumps({"draftSha256": sha(revised),
                  "packet": str(final_packet), "inventorySha256": sha((final_packet / "inventory.json").read_bytes()),
                  "confirmationPacket": str(confirmation), "changes": len(replacements),
                  "otherPacketFilesByteIdentical": len(contents) - 1}))
