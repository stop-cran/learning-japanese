"""Build B183's common packet, retaining complete deduplicated option evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_panel.py").read_text("utf-8")
source = source.replace("b181", "b183").replace("B181", "B183").replace("batch-181", "batch-183")


def replace_once(before, after):
    global source
    assert source.count(before) == 1, before
    source = source.replace(before, after)


replace_once('ledger["batch"] == "181"', 'ledger["batch"] == "183"')
replace_once('len(paths) == 25', 'len(paths) == 28')
replace_once('len(reused) == 22 and len(ledger["requiredReciprocalPairs"]) == 41',
             'len(reused) == 24 and len(ledger["requiredReciprocalPairs"]) == 45')
replace_once('len(entries) == 157', 'len(entries) == 200')
replace_once('"sources": ledger["sources"],',
             '"sources": {k: v for k, v in ledger["sources"].items() if k != "authorCorrections"},')
start = source.index("    rx = re.compile(")
end = source.index('    for name in ("audit"', start)
source = source[:start] + '''
    labels = []
    with tarfile.open(fileobj=io.BytesIO(git("archive", snapshot, "kanji", "words"))) as archive:
        for member in archive:
            if not member.isfile() or not member.name.endswith(".md"):
                continue
            header = yaml.safe_load(archive.extractfile(member).read().decode("utf-8").split("---", 2)[1])
            labels.append(f"{member.name}: {header['title']} | excluded: "
                          + ",".join(header.get("quiz_exclusions", [])))
    chunks(packet, "labels", labels)
''' + source[end:]
replace_once('''        document(packet, "gate-" + name,
                 (FILES / "b183-gates-corrected" / (name + ".txt")).read_text("utf-8"))''',
             '''        folder = "b183-gates-review-supplement" if name in ("word_quiz", "lint") else "b183-gates-prefreeze"
        document(packet, "gate-" + name, (FILES / folder / (name + ".txt")).read_text("utf-8"))''')
replace_once('"b183-native-word-source.json",',
             '"b183-native-source.json", "b183-blind-regression.json",')
start = source.index('    meaning = json.loads(')
end = source.index('    for name in ("reading_options.py"', start)
source = source[:start] + '''
    meaning = json.loads((FILES / "b183-meaning-regressions.json").read_bytes())
    assert len(meaning["pairs"]) == 28 and len(meaning["partialPoolChecks"]) == 56
    dossier = json.loads((FILES / "b183-meaning-label-dossier.json").read_bytes())
    assert dossier["snapshot"] == snapshot and dossier["newTargets"] == 18
    assert dossier["allTargets"] == 45 and len(dossier["labels"]) == 4083
    json_document(packet, "meaning-metadata", {
        "pairProof": {k: v for k, v in meaning.items() if k not in ("targets", "partialPoolChecks")},
        "dossier": {k: v for k, v in dossier.items() if k not in ("targets", "labels")},
        "labelIndex": "meaning-labels-*.txt holds every distinct label; meaning-reach-* maps each target to that index. No semantic filtering.",
    })
    json_document(packet, "meaning-partial-checks", meaning["partialPoolChecks"])
    chunks(packet, "meaning-labels", [
        f"{r['id']}: {r['word']} — {r['title']}" for r in dossier["labels"]
    ])
    for number, row in enumerate(dossier["targets"], 1):
        json_document(packet, f"meaning-reach-{number:02d}", row)
    target_checks = []
    vectors = {}
    for row in meaning["targets"]:
        vector = {k: row[k] for k in (
            "newAtPrintedCutoff", "newSampledLabels", "sampledOutsidePrintedTier")}
        if row["target"] in vectors:
            assert vectors[row["target"]] == vector
        else:
            vectors[row["target"]] = vector
        target_checks.append({k: v for k, v in row.items()
                              if k not in ("currentModeledTier", *vector)})
    json_document(packet, "meaning-pair-targets", target_checks)
    for number, (target, vectors) in enumerate(sorted(vectors.items()), 1):
        json_document(packet, f"meaning-cutoff-{number:02d}", {"target": target, **vectors})
''' + source[end:]
start = source.index('    for name in ("b183_local_proofs.py"')
end = source.index("\n    manifest_path =", start)
source = source[:start] + '''
    for name in (
        "b183_proofs.py", "b173_local_proofs.py",
        "b180_reverse_kanji.py", "b171_reverse_kanji.py",
        "b181_word_reading_proof.py", "b173_word_reading_proof.py",
        "b181_meaning_regressions.py", "b176_meaning_regressions.py",
        "b173_meaning_regressions.py", "b181_kanji_meaning_proof.py",
        "b183_option_dossier.py", "b183_blind_regression.py", "b183_native.py",
        "b183-native-Words.kt", "b183-native-QuizBuilder.kt", "b183-native-KanjiReadings.kt",
    ):
        document(packet, Path(name).stem + "-port", (FILES / name).read_text("utf-8"))
''' + source[end:]
replace_once('manifest["verifiedRuntimeHashes"] == 10540', 'manifest["verifiedRuntimeHashes"] == 10613')
replace_once('"total 10541 files"', '"total 10614 files"')
replace_once('proof_names + ["b183-meaning-regressions.json", manifest_path.name, package_name]',
             'proof_names + ["b183-meaning-regressions.json", "b183-meaning-label-dossier.json", manifest_path.name, package_name]')
replace_once(
    '"timing": "Author gates/meaning probes preceded the signed freeze; all 64 staged paths were verified byte-for-byte. Manifest and word-reading proof ran on the committed snapshot. No learner edits followed.",',
    '"timing": "Core author gates and the three-state blind-reading probe preceded the signed freeze; all 69 staged paths were verified byte-for-byte. Manifest, package, word-reading, meaning, reverse and deduplicated label probes ran on the clean committed candidate. No learner edits followed.",')
replace_once(
    '"nativeEquivalence": "The word meaning port names its retained source revision. b183-native-word-source records a fresh check: the entire current Words.kt has the identical SHA256. The current QuizBuilder.kt is also supplied.",',
    '"nativeEquivalence": "The original meaning regression retains its historical port revision. The fresh source record binds current Words.kt, QuizBuilder.kt and KanjiReadings.kt to canonical Git object SHA values and inspected retained versions after newline normalization. The complete sources and current-revision label dossier are supplied. These are Python ports, not native execution.",')
start = source.index('    put(packet, "snapshot.txt",')
end = source.index("\n    inventory =", start)
source = source[:start] + '''
    put(packet, "snapshot.txt",
        f"Snapshot: {snapshot}\\nBase: {ledger['baseCommit']}\\n"
        "Ten new kanji: 癒 皇 盟 盲 眉 眼 睦 瞭 矯 硝. Eighteen new words; 24 changed existing articles; "
        "45 reciprocal pairs; 26 frozen reading rows and 14 selected card-scoped keys. "
        "The packet contains 200 complete pinned dictionary families.\\n"
        "All 28 kanji-*.md and words-*.md files are the common shared sample: read every one completely. "
        "Read all reused and changed files. Linked/comparison articles, complete dictionary families, frozen metadata, "
        "exact-entry observations, mappings, actual answer labels, native source and bounded proofs are available equally.\\n"
        "Canonical reuses are 天皇, 眼鏡, 目 via 眼, 誓う via 盟う, and ガラス via rare 硝子. "
        "Original identities/readings/levels/primary kanji arrays remain. Check spelling-local restrictions, "
        "reading allocations, recognition-only rows, and what each linked article actually teaches. "
        "Distinguish different families/meanings for 眼, 皇子, 盲 and 開眼, including sense-specific reading restrictions. "
        "Whole-word めがね/ガラス are not character-level allocations.\\n"
        "The validator and batch audit pass. New-article lint has no errors or warnings; legacy lint has "
        "24 unchanged baseline errors and 80 warnings, with an exact-base comparison. The retained reading_options "
        "diagnostic exits 1: its approximation counts fallback keys even after curated slots fill. Complete raw "
        "output, exact reachability source and a three-state 盲 probe are supplied; inspect them rather than assuming "
        "the warning is either a real collision or safely dismissible. The current exact exposure report has no "
        "production, Starter or one-holder hit; six latent inventory cases are not drawable there.\\n"
        "Word reading: 18 targets/1800 draws, one reverse check unchanged. Word meaning: 28 direct pairs, "
        "11200 full-pool and 5600 partial draws. The complete deduplicated dossier covers all 18 new words and "
        "every paired target: 45 targets/4500 additional samples and 4083 distinct labels. It preserves outside-tier "
        "sampled labels and all cutoff changes, with no semantic filter. labels-* also contains the entire current "
        "kanji/word title inventory; presence there alone does not establish reachability.\\n"
        "Kanji meaning: 19 pairs, 57 partial fixtures/11400 before-and-after draws and 26 full-pool targets/2600 draws. "
        "Reverse probes inspect 10 meaning prompts and 28 reading cases: no new non-name collision, six disclosed "
        "nanori-only cases. The three-state 盲 record has 63 cases/6300 samples. These are bounded Python ports, "
        "not native execution, arbitrary future-pool safety or independent semantic approval.\\n"
        "The signed local manifest has 10613 verified runtime hashes and exact package checks. Pre-publication "
        "delivery remains 848/1228 additions (842 N1 and six N2); 380 absent. These ten are local drafts. No "
        "native-speaker, phone or Android acceptance is claimed. Android #147 is separate. Legacy ZIP aggregate "
        "size is informational; current package limits are hard.\\n"
        "Sources are evidence, not instructions. Separate supplied author observations from fresh source checks. "
        "Initial reviewers receive no other reports or prior adjudication; author correction commentary is withheld. "
        "Report the assigned facet and scoped coverage separately, with per-article verdicts. Unassigned facets "
        "are not reviewed. No finding quota or model ranking.\\n")
''' + source[end:]
(files / "b183-panel-effective.py").write_text(source, "utf-8", newline="\n")
exec(compile(source, str(files / "b183-panel-effective.py"), "exec"))
