"""Freeze current quiz deltas separately from the already-reviewed confirmation packet."""
from pathlib import Path

F = Path(__file__).parent
assert (F / "b202-confirm-check-recovery" / "original-recovery.json").is_file()
source = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/')[0]
source = source.replace("b191", "b202").replace("B191", "B202").replace("batch-191", "batch-202").replace('"191"', '"202"')
source = source.replace('"b202-packet-"', '"b202-confirm-mechanical-"')
exec(compile(source, "B202 current mechanical packet setup", "exec"))
assert snapshot == "02e92033219e8703616b1aa7d8e0fde3e32565da"
assert manifest["contentVersion"] == "d120cecf5f4d0fdc"
initial = "92667b1f6e4b3459db0bc38f0417984b0c548886"
bound = {}


def load(name):
    raw = (F / name).read_bytes()
    bound[name] = sha(raw)
    return json.loads(raw)


def supplied(prefix, name):
    raw = (F / name).read_bytes()
    bound[name] = sha(raw)
    document(prefix, raw.decode("utf-8-sig"))


old_bindings = load("b202-mechanical-92667b1f6e4b/proof-bindings-01.txt")
old = load("b202-meaning-regressions.json")
assert bound["b202-meaning-regressions.json"] == old_bindings["inputs"]["b202-meaning-regressions.json"]
current = load("b202-confirm-meaning-regressions.json")
assert len(old["pairs"]) == 29 and len(current["pairs"]) == 30
assert len(current["partialPoolChecks"]) == 60
assert {tuple(pair) for pair in current["pairs"]} - {tuple(pair) for pair in old["pairs"]} == {("一之宮", "神宮")}
assert set(map(tuple, old["pairs"])) <= set(map(tuple, current["pairs"]))
json_document("word-pairs", {key: value for key, value in current.items() if key != "targets"})
vector_fields = ("currentModeledTier", "newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier")


def per_target(record):
    result = {}
    for row in record["targets"]:
        vector = {key: row[key] for key in vector_fields}
        target = row["target"]
        if target in result:
            assert result[target] == vector
        else:
            result[target] = vector
    return result


prior_vectors, current_vectors = per_target(old), per_target(current)
assert set(prior_vectors) <= set(current_vectors)
deltas = [
    {"target": target, "previous": prior_vectors.get(target), "current": vectors}
    for target, vectors in sorted(current_vectors.items())
    if prior_vectors.get(target) != vectors
]
documents("word-target-delta", [
    "TARGET " + row["target"] + "\n" + json.dumps(row, ensure_ascii=False, indent=1)
    for row in deltas
])
unchanged = sorted(target for target in current_vectors if prior_vectors.get(target) == current_vectors[target])
json_document("word-target-index", {
    "snapshot": snapshot, "initial": initial,
    "currentTargets": len(current_vectors), "previousTargets": len(prior_vectors),
    "changedTargets": [row["target"] for row in deltas], "unchangedTargets": unchanged,
    "fieldsCompared": vector_fields,
    "method": "All fresh guarded-port target vectors compared with the byte-recovered initial report, whose SHA matches the frozen initial packet. Repeated target rows agree exactly.",
    "limits": "Modeled cutoff tiers are approximate and fixed-seed draws are finite. Unchanged vectors preserve earlier evidence, not a new linguistic review. Full raw current report remains available at its bound path.",
})
reading = load("b202-confirm-word-reading-proof.json")
assert reading["contentVersion"] == manifest["contentVersion"] and not reading["problems"]
json_document("word-reading", reading)
for prefix, name in (
    ("kanji-meaning", "b202-confirm-kanji-meaning-proof.json"),
    ("reverse-kanji", "b202-confirm-reverse-kanji.json"),
    ("manifest", "b202-confirm-manifest-02e92033219e.json"),
    ("output-regression", "b202-confirm-check-recovery/regression.json"),
    ("proof-recovery", "b202-confirm-check-recovery/original-recovery.json"),
):
    json_document(prefix, load(name))

for label, expected_version in (
    ("initial-red-92667b1f", "2a7f0bb8ad5cb0e3"),
    ("corrected-draft-1", "f832d64c1089f13e"),
    ("confirmation-02e920332", manifest["contentVersion"]),
):
    directory = "b202-review-native-guards/" + label
    native = load(directory + "/report.json")
    words = native.pop("allWordHashes")
    assert native["contentVersion"] == expected_version
    assert len(words) == 5791
    if label == "confirmation-02e920332":
        assert native["observedHead"] == snapshot and not native["uncommittedChangesIncluded"]
        assert words == {name: digest for name, digest in manifest["files"].items() if name.startswith("words/")}
        assert native["exitCode"] == 0
    for filename, key in (("stdout.tsv", "stdoutSha256"), ("stderr.txt", "stderrSha256")):
        raw = (F / directory / filename).read_bytes()
        assert sha(raw) == native[key]
        supplied("native-" + label + "-" + filename.split(".")[0], directory + "/" + filename)
    native.update(rawReportSha256=bound[directory + "/report.json"], verifiedWordInputCount=len(words))
    json_document("native-" + label, native)
supplied("native-literal-cases", "b202-review-word-cases.json")

exits = load("b202-confirm-gates-candidate/results.json")
assert exits == {"audit": 0, "quiz_safety": 0, "reading_exposure": 0, "reading_options": 1,
                 "lint": 1, "meta_scan": 0, "word_quiz": 0, "budget": 0, "grammar": 0}
json_document("gate-exits", exits)
for name in exits:
    supplied("gate-" + name, "b202-confirm-gates-candidate/" + name + ".txt")
for prefix, name in (
    ("current-validator", "b202-review-validator-2.txt"),
    ("current-manifest-build", "b202-review-build-manifest-2.txt"),
    ("current-batch-audit", "b202-review-audit-2.txt"),
):
    supplied(prefix, name)
for name in ("b202_confirm_checks.py", "b202_review_checks.py", "b202_check_output_regression.py",
             "b202_restore_original_meaning.py"):
    supplied(Path(name).stem + "-code", name)
json_document("bindings", {
    "snapshot": snapshot, "initial": initial, "baseCommit": ledger["baseCommit"],
    "contentVersion": manifest["contentVersion"], "inputs": bound,
    "limits": "The misrouted raw proof was explicitly recovered, not continuously preserved; its earlier frozen packet stayed unchanged. Wrapper isolation now passes. No report, private event transcript or author linguistic verdict is included.",
})
put("overview.txt", f"""B202 confirmation mechanical supplement: {snapshot}
ContentVersion {manifest['contentVersion']}; integrated base {ledger['baseCommit']}.
The complete five-article diff and revised texts remain in b202-confirm-{snapshot[:12]}; that existing packet is unchanged.
The only new direct word pair is 一之宮/神宮. Current port proof has30 pairs,60 partial fixtures,12000 full-pool and12000 before/after partial draws. The literal30-case extracted-JVM witness preserves the initial RED, intermediate GREEN and exact-clean-commit GREEN separately. Current native stdout reports1920 partial and1088 full-corpus draws with zero failures; inspect actual records rather than treating sampling as universal safety.
word-target-index names all changes to the earlier guarded vectors. Read every word-target-delta shard, both previous and current vectors; unchanged target vectors are explicit carryover. The full raw report is bound in bindings. Initial unguarded labels and reverse-exposure evidence remain in the initial mechanical packet; no curated label is a universal option pool.
Fresh word-reading proof covers five targets and500 draws. The empty attested inventory for the kana-headed target remains an explicit limitation, not independent evidence that alternative readings were exhaustively checked. Kanji/reverse proofs and their existing name-only/partial-pool limits remain separate.
Raw gates retain reading_options=1 and lint=1; do not relabel them green. Exact-base diagnostics in the original packet explain the inherited errors and conservative signals. The exact committed archive check verifies11258 runtime hashes; public delivery is still pending.
A nested filename rewrite initially wrote the old convenience proof name and its footer failed. The failed output was preserved; corrected wrapper replay passed with240 frozen packet files unchanged. The displaced initial raw report was reconstructed only after its whole-file SHA matched the pre-existing frozen SHA. proof-recovery records this custody limit. The earlier packet and complete review reports were not overwritten.
No peer review findings are supplied. Use your own original findings, the actual diff/current evidence and existing source packet. Keep ONE tool call per response and await completion before the next; complete truncated reads. Normal permissions apply, and denial is not a reason to use another tool/path. No edits or publication.
""")
inventory = {
    path.name: {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir())
}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
print(json.dumps({"packet": str(packet), "files": len(inventory),
                  "changedTargets": [row["target"] for row in deltas], "unchangedTargets": len(unchanged)},
                 ensure_ascii=False))
