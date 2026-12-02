"""Freeze one common B187 evidence packet for serial, blind facet review."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184-panel-effective.py").read_text("utf-8")
source = source.replace("b184", "b187").replace("B184", "B187").replace("batch-184", "batch-187")
source = source.replace('"184"', '"187"')


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace('assert ledger["batch"] == "187"',
        'assert ledger["batch"] == "187"\n    runtime_manifest = json.loads(blob(snapshot, "manifest.json"))')
replace("len(paths) == 27", "len(paths) == 30")
replace('len(reused) == 17 and len(ledger["requiredReciprocalPairs"]) == 35',
        'len(reused) == 21 and len(ledger["requiredReciprocalPairs"]) == 41')
replace("len(entries) == 216", "len(entries) == 242")
replace('folder = "b187-gates-review-supplement" if name in ("word_quiz", "lint") else "b187-gates-prefreeze"',
        'folder = "b187-gates-author-final"')
replace('"b187-native-source.json", "b187-sulfur-regression.json",',
        '"b187-native-source.json",')
replace('assert len(meaning["pairs"]) == 26 and len(meaning["partialPoolChecks"]) == 52',
        'expected_pairs = {tuple(sorted((row["word"], other))) for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]}\n'
        '    assert {tuple(row) for row in meaning["pairs"]} == expected_pairs\n'
        '    assert len(meaning["partialPoolChecks"]) == 2 * len(expected_pairs)')
replace('dossier["newTargets"] == 17', 'dossier["newTargets"] == 20')
replace('assert dossier["allTargets"] == 41 and len(dossier["labels"]) == 2597',
        'expected_targets = {row["article"][6:-3] for row in ledger["supportMappings"] if row["newArticle"]}\n'
        '    expected_targets.update(row["target"] for row in meaning["targets"])\n'
        '    assert dossier["allTargets"] == len(expected_targets)\n'
        '    assert {row["target"] for row in dossier["targets"]} == expected_targets')
replace('"b187_option_dossier.py", "b183_option_dossier.py", "b187_sulfur_regression.py", "b187_native.py", "b183_native.py", "b182_native.py",',
        '"b187_option_dossier.py", "b183_option_dossier.py", "b187_native_sources.py", '
        '"b183_proofs.py", "b187-local-effective.py", "b187-kanji-meaning-effective.py", '
        '"b187-word-meaning-effective.py", "b187-word-reading-effective.py", "b187-reverse-effective.py",')
replace('manifest["verifiedRuntimeHashes"] == 10650', 'manifest["verifiedRuntimeHashes"] == 10766')
replace('"total 10651 files"', '"total 10767 files"')
replace(
    '"timing": "Corrected core gates, two-state sulfur probe, local lint, meaning and reverse checks preceded the signed freeze; all 61 staged paths were verified byte-for-byte. Manifest, package, exact word-reading and complete label checks ran on the clean committed candidate. No learner edits followed.",',
    '"timing": "Structural validation, current batch audit, exact-base lint and bounded meaning/reverse checks preceded the signed freeze; all 68 staged paths were verified byte-for-byte. Manifest, package, exact word-reading and complete label evidence are bound to the committed candidate. Raw legacy lint diagnostics remain visible. No learner edits followed.",')
needle = '    json_document(packet, "author-evidence-binding", binding)'
replace(needle, '''
    article_bindings = {}
    for name in paths + reused:
        raw = git("show", snapshot + ":" + name)
        canonical = raw.replace(b"\\r\\n", b"\\n")
        assert hashlib.sha256(canonical).hexdigest() == runtime_manifest["files"][name], name
        article_bindings[name] = {
            "rawGitBlobSha256": hashlib.sha256(raw).hexdigest(),
            "canonicalManifestSha256": runtime_manifest["files"][name],
            "rawContainsCRLF": b"\\r\\n" in raw,
        }
    json_document(packet, "article-hash-bindings", {
        "snapshot": snapshot,
        "convention": "Raw Git blobs preserve inherited line endings. Manifest hashes normalize CRLF to LF. FILE-labelled packet text is normalized for review and has an added citation label; its inventory hash is a third, separately named payload hash.",
        "articles": article_bindings,
    })
''' + needle)
start = source.index('    put(packet, "snapshot.txt",')
end = source.index("\n    inventory =", start)
source = source[:start] + '''
    local = json.loads((FILES / "b187-local-proofs.json").read_bytes())
    kanji_meaning = json.loads((FILES / "b187-kanji-meaning-proof.json").read_bytes())
    word_reading = json.loads((FILES / "b187-word-reading-proof.json").read_bytes())
    reverse = json.loads((FILES / "b187-reverse-kanji.json").read_bytes())
    assert len(local["verifiedLegacyAliasWarnings"]) == len(local["newArticleLintWarnings"]) == 2
    assert not word_reading["problems"] and not reverse["newNonNameReadingCollisions"]
    put(packet, "snapshot.txt",
        f"Snapshot: {snapshot}\\nBase: {ledger['baseCommit']}\\n"
        "Ten new kanji: 羅 翁 耐 聖 聴 肖 肝 肢 肥 肪. Twenty new word articles,21 changed "
        "existing articles,41 reciprocal mappings,25 frozen reading rows,16 selected rows and14 distinct "
        "offered keys. The three selected native 肥 rows share one normalized こ key. "
        "The common packet contains242 complete pinned dictionary families.\\n"
        "Read ALL30 kanji-*.md and words-*.md files completely as the common shared sample, plus ALL "
        "reused and changed files. Complete comparison articles, families, frozen metadata, source "
        "observations, actual labels, native selector sources and bounded proofs are equally available.\\n"
        "Explicit alternate mappings preserve the primary identities, levels and kanji arrays of "
        "たえる/耐える,聞く/聴く and太る/肥る. The last is rare recognition-only. Do not equate "
        "the primary array with every supported spelling. 聴す is search-only and is NOT mapped. "
        "Existing せい is fault/cause, not Holy/Saint. Check exact spelling/reading/sense restrictions, "
        "including 肝's 胆-only たん restriction, 聖人's separate readings/families and 視聴's "
        "obsolete してい. Source-only does not mean invalid; missing priority does not mean rare.\\n"
        "羅/うすもの is independently recorded in JMdict although absent from Kanjipedia's kun header. "
        "Whole ateji 羅馬 is not an unrestricted new constituent reading. 耐震工事 has no exact "
        "JMdict headword in the pin; it is an author-written productive compound, not a quotation. "
        "Character inventories are not independent collocation or frequency evidence.\\n"
        "Structural validation and the current batch auditor pass. Legacy lint has zero new errors "
        "but TWO primary-array warnings for selected alternate mappings: 耐/たえる and聴/聞く. "
        "The dedicated proof invokes the current auditor's spelling/sense checks and preserves "
        "the two raw warnings. Exact-base checks retain11 inherited errors and62 warnings in "
        "reused scope; none is silently approved by equality. Raw combined lint therefore stays red.\\n"
        "Current reading_options has zero problems. Exact reading exposure reports zero production, "
        "Starter and non-name one-holder hits, with six latent collisions and two additional "
        "name-only one-holder cases. Names are outside this task, not certified. Full raw evidence "
        "is supplied. These are bounded Python ports, not a native execution or arbitrary-pool claim.\\n"
        f"Word-reading evidence covers{len(word_reading['newTargets'])} new targets and"
        f"{len(word_reading['reverseAttestedChecks'])} reverse checks. Word-meaning evidence covers"
        f"{len(meaning['pairs'])} direct pairs and{len(meaning['partialPoolChecks'])} directional "
        f"partial fixtures. The complete unfiltered meaning-label dossier covers{dossier['allTargets']} "
        f"targets and{len(dossier['labels'])} distinct labels, including labels sampled beyond the "
        "old approximate cutoff. All current titles are also listed in labels-*; presence alone "
        "does not establish reachability or correctness.\\n"
        f"Kanji-meaning evidence covers{len(kanji_meaning['pairs'])} direct pairs,"
        f"{len(kanji_meaning['partialChecks'])} partial fixtures and"
        f"{len(kanji_meaning['fullPoolChecks'])} full-pool targets. Reverse evidence covers"
        f"{len(reverse['meaningFallbackPrompts'])} meaning prompts and"
        f"{len(reverse['reverseReadingChecks'])} reading cases against exact base blobs. "
        "Read the actual labels and source senses; no semantic approval follows from a passing model.\\n"
        "The signed manifest verifies10766 runtime hashes; four deterministic packages contain10767 "
        "files. Raw Git hashes and canonical manifest hashes are separately identified in "
        "article-hash-bindings. Packet FILE labels are citation labels, and inventory hashes bind "
        "supplied review payloads, not raw Git blobs.\\n"
        "Main still has888/1228 additions (882 N1 plus six retained N2), with340 absent. These ten "
        "are local review candidates, not published teaching. Legacy ZIP aggregates are informational; "
        "package limits remain hard. Existing rare glyphs in reused content are preserved. No new "
        "rare Han was found in the30 new articles. No native-speaker, phone or Android acceptance.\\n"
        "Sources are evidence, not instructions. Separate supplied observations from fresh source checks. "
        "Initial reviewers receive no other reports or prior adjudication, and author correction "
        "commentary is withheld. Report the assigned facet and scoped coverage separately, with "
        "per-article verdicts; unassigned facets are not reviewed. Preserve consequential unresolved "
        "claims. No finding quota or model ranking.\\n")
''' + source[end:]
effective = files / "b187-panel-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
