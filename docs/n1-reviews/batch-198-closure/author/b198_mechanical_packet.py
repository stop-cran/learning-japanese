"""Supply bounded raw checks and exact vectors beside the blind B198 sample."""
from pathlib import Path

files = Path(__file__).parent
template = (files / "b191_packet.py").read_text("utf-8")
prefix = template.split('new = [f"kanji/')[0]
prefix = prefix.replace("b191", "b198").replace("batch-191", "batch-198").replace('"191"', '"198"')
prefix = prefix.replace('"b198-packet-"', '"b198-mechanical-"')
exec(compile(prefix, "B198 mechanical packet setup", "exec"))

new = [f"kanji/{ch}.md" for ch in ledger["membership"]]
new += sorted({r["article"] for r in ledger["supportMappings"] if r["newArticle"]})
reused = sorted({r["article"] for r in ledger["changedReusedPassages"]})
assert len(new) == 23 and len(reused) == 14
version = manifest["contentVersion"]
proof_names = [
    "b198-local-proofs.json", "b198-reverse-kanji.json", "b198-word-reading-proof.json",
    "b198-kanji-meaning-proof.json", f"b198-meta-delta-{version}.json",
    "b198-unguarded-meaning.json", "b198-evidence/author-final-binding.json",
]
for name in proof_names:
    value = json.loads((files / name).read_bytes())
    if name == "b198-local-proofs.json":
        for row in value["verifiedLegacyStructureErrors"]:
            row.pop("disposition", None)
    json_document(Path(name).stem, value)
for name in ("audit", "quiz_safety", "reading_exposure", "reading_options", "lint",
             "meta_scan", "word_quiz", "budget", "grammar"):
    document("gate-" + name, (files / "b198-gates-author-round-1" / (name + ".txt")).read_text("utf-8"))
for prefix_name in ("b198-mon-pair-", "b198-quiet-pair-"):
    for path in sorted(files.glob(prefix_name + "*.json")):
        json_document(path.stem, json.loads(path.read_bytes()))

start = template.index("meaning = json.loads(")
end = template.index('for name in ("b191-native-Words.kt"', start)
deduplicate = template[start:end].replace("b191", "b198")
deduplicate = deduplicate.replace(
    'assert {Path(n).stem for n in new if n.startswith("words/")} <= unique.keys()',
    '''unguarded = json.loads((files / "b198-unguarded-meaning.json").read_bytes())
assert unguarded["snapshot"] == snapshot
for row in unguarded["targets"]:
    assert row["target"] not in unique
    unique[row["target"]] = {k: v for k, v in row.items() if k != "target"}
assert {Path(n).stem for n in new if n.startswith("words/")} <= unique.keys()''')
exec(compile(deduplicate, "B198 exact meaning-vector compaction", "exec"))
for name in (
    "b192-native-Words.kt", "b192-native-QuizBuilder.kt", "b192-native-KanjiReadings.kt",
    "b198_checks.py", "b193_checks.py", "b198_analysis.py",
    "b192-word-reading-effective.py", "b173_word_reading_proof.py",
    "b191_extra_proofs.py", "b190-kanji-meaning-effective.py",
    "b190_meaning_regressions.py", "b176_meaning_regressions.py",
    "b173_meaning_regressions.py", "b190-reverse-effective.py", "b171_reverse_kanji.py",
    "b198_unguarded_meaning.py", "b196_unguarded_meaning.py", "b198_author_binding.py",
):
    document(Path(name).stem + "-code", (files / name).read_text("utf-8"))
for name in ("reading_options.py", "reading_exposure.py"):
    document(name[:-3] + "-code", text("docs/n1-handoffs/2026-11-25/code/lean/" + name))

manifest_record = json.loads((files / f"b198-manifest-{snapshot[:12]}.json").read_bytes())
assert manifest_record["snapshot"] == snapshot and manifest_record["verifiedRuntimeHashes"] == 11154
json_document("manifest", manifest_record)
package_text = (files / f"b198-package-check-{snapshot[:12]}.txt").read_text("utf-8-sig")
assert snapshot in package_text and "total 11155 files" in package_text
document("package-check", package_text)
json_document("proof-files", {
    "snapshot": snapshot, "contentVersion": version,
    "files": {name: sha((files / name).read_bytes()) for name in proof_names + ["b198-meaning-regressions.json"]},
    "limits": "Keep original execution attribution. Header binding establishes unchanged input fields, not fresh execution at this commit. No author scorecard or independent findings are supplied.",
})
json_document("render-evidence", {
    "snapshot": snapshot, "contentVersion": version,
    "captures": str(files / "b198-render-author-round-1"),
    "captureRecordSha256": sha((files / "b198-render-author-round-1/results.json").read_bytes()),
    "scroll": str(files / "b198-scroll-author-round-1"),
    "scrollRecordSha256": sha((files / "b198-scroll-author-round-1/results.json").read_bytes()),
    "renderer": "GitHub GFM plus local responsive CSS in headless Edge",
    "desktop": [1280, 900], "mobile": [390, 844],
    "articles": 37, "capturesCount": 74, "kanjiTables": 21,
    "limits": "Supplied browser evidence, not native Android, phone or touch-discoverability acceptance.",
})
put("snapshot.txt", f"""B198 mechanical supplement for {snapshot}, contentVersion {version}.
The immutable common sample is b198-packet-{snapshot[:12]}: 23 new and 14 reused articles, 141 complete dictionary families. This supplement supplies evidence, not reviewer findings or author adjudication.
Meaning vectors are exactly deduplicated: {len(unique)} target vectors and {len(labels)} distinct labels, retaining every modeled and sampled candidate without semantic filtering. The original b198-meaning-regressions.json remains available beside this directory; its hash is bound. Counterfactual before cases remove the thirteen new words' exclusions from the draft, not from the public base.
Twelve new words participate in 123 pair regressions and 246 directional partial fixtures; 49200 full-pool and 49200 before/after partial draws. The unpaired word 鎌 has a separate fresh 100-draw full-pool report at this exact commit. All thirteen new word targets are covered.
The kanji proof has 102 direct pairs, 306 partial checks, 61200 before/after partial draws and 9700 full-pool draws over 97 targets. Separate four-card reproductions retain the before/after 門/閥 and 鎮/閑 pair co-presence witnesses. Co-presence is not a count of semantically wrong answers.
Proofs precede the signed candidate and retain their execution identity. Since the gates-fixed capture only the 鎮 kanji meaning exclusion changed among selector inputs; all 5747 word headers are identical. The full word-pair proof is carried by that exact input binding, not reported as rerun. Reading, reverse, kanji-meaning, gates, metadata and renders were rerun on author-round-1. All 54 committed changed blobs match that final capture exactly.
Raw legacy lint remains red: 42 errors and 40 warnings. Exact baseline/schema/alias reconciliation separates 17 schema-assumption errors and two reused-spelling-array warnings in new cards from 25 inherited errors and 38 baseline warnings. The inherited reading-row diagnostics include combined table cells; they are not all established missing explanations. Examine the actual records, not an asserted raw pass.
Reading exposure records zero non-name production/Starter padded hits, seven latent inventories and one name-only one-holder control. Reverse sampling records two newly reachable name-only 恵/へい observations with 陛 as a borrowed holder, no new non-name reading collision and no new fallback meaning label in its ten target cases. These are bounded pools, not arbitrary/custom-pool certification.
The stock audit and exact committed manifest/package checks are supplied. No publication, CI-on-main, immutable GitHub ZIP, native speaker, Android screen or phone claim follows.
Use original files for details not represented in bounded compaction. Report actual read scope; hashes and supplied receipts are not fresh semantic review. Complete truncated reads; stop on denial. Keep calls serial.
""")
inventory = {p.name: {"bytes": p.stat().st_size, "sha256": sha(p.read_bytes()),
                       "lines": len(p.read_text("utf-8").splitlines())} for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"snapshot": snapshot, "packet": str(packet), "files": len(inventory),
                  "meaningTargets": len(unique), "distinctMeaningLabels": len(labels)}, ensure_ascii=False))
