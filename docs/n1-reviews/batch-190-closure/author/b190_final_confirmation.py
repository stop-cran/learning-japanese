"""Keep the first confirmation immutable and prepare the final one-line revision."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent
record = json.loads((files / "b190-final-candidate.json").read_bytes())
old_state = json.loads((files / "b190-panel-state.json").read_bytes())
old_packet = Path(old_state["packet"])
packet = files / ("b190-final-packet-" + record["candidate"][:12])
assert not packet.exists()
first = json.loads((files / "b190-review-runs/claude-followup-trace.json").read_bytes())
assert first["snapshot"] == record["firstCorrection"]
assert first["maxConcurrentToolCalls"] == first["maxToolRequestsPerResponse"] == 1
assert not first["confirmationFilesWithoutExactFullReturn"]
assert len(first["confirmationFilesVerified"]) == 22
inventory = json.loads((old_packet / "inventory.json").read_bytes())
state_path = files / "b190-final-panel-state.json"
assert not state_path.exists()
state = {
    **old_state, "packet": str(packet), "initialPacket": str(old_packet),
    "firstCorrectnessReplaySnapshot": first["snapshot"],
    "firstCorrectnessReplayReportSha256": first["reportSha256"],
}
source = (files / "b190-confirmation-effective.py").read_text("utf-8")
source = source.replace("b190-panel-state.json", "b190-final-panel-state.json")
source = source.replace("b190-correction-freeze.json", "b190-residual-freeze.json")
source = source.replace("b190-correction-invariants.json", "b190-final-correction-invariants.json")
source = source.replace('"followup-snapshot"', '"final-snapshot"')
source = source.replace('f"{name}-followup-task.txt"', 'f"{name}-final-task.txt"')
before = '    document("confirm-gate-" + name, (gates / (name + ".txt")).read_text("utf-8"))'
assert source.count(before) == 1
source = source.replace(before, (
    '    gate_dir = files / "b190-gates-final-binding" if name in ("audit", "budget") else gates\n'
    '    document("confirm-gate-" + name, (gate_dir / (name + ".txt")).read_text("utf-8"))'
))
before = (
    "Local/meaning/reverse, actual initial/current meaning delta and26-pool reading checks ran "
    "before the byte-exact12-path freeze. Manifest, packages, word reading, correction invariants "
    "and all unfiltered labels ran on the signed candidate. Seven articles changed, with exactly "
    "two exclusion-header additions. No reading, title, membership or reciprocal mapping changed. "
    "Not native/device execution."
)
assert source.count(before) == 1
source = source.replace(before, (
    "Local/meaning/reverse, actual initial/current meaning delta and26-pool reading checks ran "
    "before the first12-path correction freeze. The later3-path residual changes one Notes "
    "sentence only; exact invariants preserve all selector inputs and other runtime bytes. "
    "Audit/budget, manifest, packages, word reading, final invariants and all unfiltered labels "
    "were refreshed at the final signed candidate. Other raw gates are preserved from the "
    "first correction, not relabelled as fresh runs. Seven articles differ from initial review, "
    "with exactly two exclusion-header additions. No reading, title, membership or reciprocal "
    "mapping changed. Not native/device execution."
))
before = 'common_files = sorted(p.name for prefix in ('
assert source.count(before) == 1
source = source.replace(before, '''
residual_record = json.loads((files / "b190-final-candidate.json").read_bytes())
assert residual_record["candidate"] == head
put("confirm-residual-article.txt", git("show", head + ":kanji/藩.md").decode())
put("confirm-residual-diff.txt", git(
    "diff", "--unified=3", residual_record["firstCorrection"], head, "--", "kanji/藩.md").decode())
put("confirm-residual-source.json", {
    "character": ledger["sources"]["characterEntries"]["藩"],
    "freshObservation": next(row for row in external["reviewSourceEvidence"]["freshObservations"]
                             if row["url"] == "https://www.kanjipedia.jp/kanji/0005771800"),
    "limits": "Previously inspected author evidence, not a fresh independent reviewer fetch.",
})
put("confirm-residual-invariants.json", residual_record)
document("confirm-residual-port", (files / "b190_residual.py").read_text("utf-8"))
''' + before)
before = '    put(f"{name}-final-task.txt", common + "\\n\\n" + specific[name] + "\\n")'
assert source.count(before) == 1
source = source.replace(before, '''
    if name == "claude":
        required = ["confirm-residual-article.txt", "confirm-residual-diff.txt",
                    "confirm-residual-source.json", "confirm-residual-invariants.json"]
        prompt = (
            f"Bounded final correctness confirmation of B190 {head}, after your complete "
            f"serial replay at {residual_record['firstCorrection']}. Remain in the exact "
            f"absolute directory {packet}. Read ONLY the four listed files completely, "
            "one view call per response; no commands, web, delegation, edits or new permissions. "
            "Reconcile residual F3/O6 against the actual complete藩 card, its one-sentence "
            "diff and the same attributed source observation. The final statement now says "
            "the enclosure meaning is listed separately from the domain sense. Exact "
            "invariants establish that all other runtime bytes and selector inputs equal "
            "your complete serial replay; do not repeat that full reading pass or describe "
            "this bounded check as one. Keep correctness and scoped-coverage verdicts "
            "separate and disclose reliance on the previous full pass for unchanged articles. "
            "Retain optional items and genuine limits. The earlier denied dictionary calls "
            "were review fetches, not successful independent verification or new author "
            "refetches; do not misattribute them. No native/device approval. Files:\\n"
            + "\\n".join(str(packet / item) for item in required)
        )
    else:
        required = all_files if name == "gpt" else common_files
        prompt = common + "\\n\\n" + specific[name]
    required_by_reviewer[name] = required
    put(f"{name}-final-task.txt", prompt + "\\n")
''')
before = 'for name in PROFILES:\n'
assert source.count(before) == 1
source = source.replace(before, 'required_by_reviewer = {}\n' + before)
source += '''
state["requiredFinalFiles"] = required_by_reviewer
(files / "b190-final-panel-state.json").write_text(json.dumps(state, indent=2) + "\\n", "utf-8")
'''
effective = files / "b190-final-confirmation-effective.py"
compile(source, str(effective), "exec")
packet.mkdir()
for name, binding in inventory.items():
    raw = (old_packet / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == binding["sha256"]
    (packet / name).write_bytes(raw)
(packet / "inventory.json").write_bytes((old_packet / "inventory.json").read_bytes())
state_path.write_text(json.dumps(state, indent=2) + "\n", "utf-8")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
