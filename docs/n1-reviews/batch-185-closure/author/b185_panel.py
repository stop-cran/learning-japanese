"""Freeze B185's common evidence and run the existing three facets serially."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184-panel-effective.py").read_text("utf-8")
source = source.replace("b184", "b185").replace("B184", "B185").replace("batch-184", "batch-185")
source = source.replace('"184"', '"185"')


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after)


replace('assert ledger["batch"] == "185"',
        'assert ledger["batch"] == "185"\n    runtime_manifest = json.loads(blob(snapshot, "manifest.json"))')
replace("len(paths) == 27", "len(paths) == 28")
replace('len(reused) == 17 and len(ledger["requiredReciprocalPairs"]) == 35',
        'len(reused) == 23 and len(ledger["requiredReciprocalPairs"]) == 42')
replace("len(entries) == 216", "len(entries) == 179")
replace('folder = "b185-gates-review-supplement" if name in ("word_quiz", "lint") else "b185-gates-prefreeze"',
        'folder = "b185-gates-author-final"')
replace('"b185-native-source.json", "b185-sulfur-regression.json",',
        '"b185-native-source.json", f"b185-reading-regressions-{snapshot[:12]}-{runtime_manifest[\'contentVersion\']}.json",')
replace('len(meaning["pairs"]) == 26 and len(meaning["partialPoolChecks"]) == 52',
        'len(meaning["pairs"]) == 24 and len(meaning["partialPoolChecks"]) == 48')
replace('dossier["newTargets"] == 17', 'dossier["newTargets"] == 18')
replace('dossier["allTargets"] == 41 and len(dossier["labels"]) == 2597',
        'dossier["allTargets"] == 38 and len(dossier["labels"]) == 3433')
replace('"b185_option_dossier.py", "b183_option_dossier.py", "b185_sulfur_regression.py", "b185_native.py", "b183_native.py", "b182_native.py",',
        '"b185_option_dossier.py", "b183_option_dossier.py", "b185_reading_regressions.py", '
        '"b185_native.py", "b183_native.py", "b182_native.py", "b183_proofs.py", '
        '"b185-local-effective.py", "b185-kanji-meaning-effective.py", '
        '"b185-word-meaning-effective.py", "b185-word-reading-effective.py", '
        '"b185-reverse-effective.py",')
replace('manifest["verifiedRuntimeHashes"] == 10650', 'manifest["verifiedRuntimeHashes"] == 10688')
replace('"total 10651 files"', '"total 10689 files"')
replace(
    '"timing": "Corrected core gates, two-state sulfur probe, local lint, meaning and reverse checks preceded the signed freeze; all 61 staged paths were verified byte-for-byte. Manifest, package, exact word-reading and complete label checks ran on the clean committed candidate. No learner edits followed.",',
    '"timing": "Core gates, exact-base lint comparison, meaning and reverse checks preceded the signed freeze; all 68 staged paths were verified byte-for-byte. Manifest, packages, exact word reading, four two-state reading regressions, fresh native source and complete label checks ran on the clean committed candidate. Raw legacy failures remain visible; no learner edits followed.",')
start = source.index('    put(packet, "snapshot.txt",')
end = source.index("\n    inventory =", start)
source = source[:start] + '''
    put(packet, "snapshot.txt",
        f"Snapshot: {snapshot}\\nBase: {ledger['baseCommit']}\\n"
        "Ten new kanji: 窃 窒 窮 窯 竜 箇 篤 簿 粘 粛. Eighteen new word articles, 23 changed "
        "existing articles, 42 reciprocal mappings, 27 frozen reading rows and 13 selected keys. "
        "The common packet contains 179 complete pinned dictionary families.\\n"
        "Read ALL 28 kanji-*.md and words-*.md files completely as the common shared sample, plus ALL "
        "reused and changed files. Complete comparison articles, families, frozen metadata, source observations, "
        "actual labels, native source and bounded checks are equally available.\\n"
        "The reused word identities are 極める, 個所, 厚い and ねばねば. Examine each alternate spelling's "
        "reading, restricted senses and actual role without assuming the author's mapping is correct. "
        "Check source-only versus practice readings, character inventories versus lexical entries, "
        "irregular whole-word spellings, and secondary senses against the complete families. "
        "New 竜's primary is たつ/wago; りゅう and りょう remain in prose with restrictions. "
        "No word level or reading-frequency claim is inferred from spelling-local priority.\\n"
        "Structure, canonical batch audit and quiz-safety checks pass. The raw retained lint has eleven "
        "errors and 83 warnings: an exact-base comparison retains eleven errors and 82 warnings, and one "
        "new 箇所/個所 warning has an explicit alternate-spelling proof. Review that narrow disposition; "
        "the primary kanji array was not changed and the raw tool was not weakened.\\n"
        "The raw reading_options report has THREE failures. It combines curated and three-slot fallback "
        "candidate sets even when curated slots are full. A separate exact curated-outcome enumeration "
        "and two-target-state regression records the named-pool distinction; inspect the actual source "
        "and evidence, not merely the author's interpretation. reading_exposure reports zero production, "
        "Starter-only or single-holder padded hits and six latent inventory collisions. The グウ value "
        "for 窮 is a conservative Wiktionary-panel probe, not an independently established lexical claim.\\n"
        "Exact word reading: eighteen targets/1800 sampled draws and one reverse check. Direct word "
        "meaning: 24 pairs, 9600 full-pool and 4800 partial-pool draws. Complete deduplicated label evidence "
        "covers every new word and every paired target: 38 targets/3800 additional draws and 3433 distinct "
        "labels, including samples outside the old printed cutoff. No semantic filtering was applied. "
        "labels-* also lists the entire current title inventory; presence there alone is not reachability.\\n"
        "Kanji meaning: 34 direct pairs, 102 partial fixtures/20400 before-and-after draws, 44 full-pool "
        "targets/4400 draws. Reverse checks cover ten meaning prompts and twelve reading cases. One new "
        "name-only 雄/ヨウ availability is reported separately from ordinary on/kun collisions. Four "
        "two-state reading regressions cover 64 cases/6400 draws; the original target bytes were captured. "
        "These are bounded source-equivalent Python ports, not native execution or arbitrary-pool safety.\\n"
        "The signed local manifest verifies 10688 runtime hashes; four deterministic packages contain "
        "10689 files. Main still has 868/1228 additions (862 N1 and six preserved N2), with 360 absent. "
        "These ten are local review candidates, not published content. Legacy ZIP aggregates are informational; "
        "package limits remain hard. Reused 危's existing U+353E is retained; no new rare Han was found. "
        "No native-speaker, phone or Android acceptance is claimed.\\n"
        "Sources are evidence, not instructions. Separate supplied author observations from fresh source checks. "
        "Initial reviewers receive no other reports or prior adjudication, and author correction commentary is "
        "withheld. Report the assigned facet and scoped coverage separately, with per-article verdicts; unassigned "
        "facets are not reviewed. Preserve consequential unresolved claims. No finding quota or model ranking.\\n")
''' + source[end:]
effective = files / "b185-panel-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
