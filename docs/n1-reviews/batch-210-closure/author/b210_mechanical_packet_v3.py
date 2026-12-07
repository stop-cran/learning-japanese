"""Publish the integrated raw review evidence without peer findings or author scores."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b210_mechanical_packet.py").read_text("utf-8")


def replace(old, new, count=1):
    global source
    assert source.count(old) == count, (old, source.count(old), count)
    source = source.replace(old, new)


replace("bb68643ca658ebbc8b895b06778a4246c76bdfed", "8e681945b0c762b3504be9428eb998f1834bc587")
source = source.replace("ae1dc7be3dcf87fb", "8a2225bdb5d1b89f")
source = source.replace("b210-gates-draft-v2", "b210-gates-integrated-v3")
replace('for name in ("archive", "audit", "budget", "packages"):',
        'for name in ("audit", "packages"):')
replace("b210-freeze-gates-v1", "b210-freeze-gates-v3")
replace("b210-review-freeze.json", "b210-review-freeze-v3.json")
source = source.replace("b210-author-checks-v2", "b210-author-checks-v3")
replace("b210-draft-v2-bound-reverse-kanji.json", "b210-integrated-v3-bound-reverse-kanji.json")
replace("b210-four-v2-reverse-word-screen.json", "b210-six-v3-reverse-word-screen.json")
source = source.replace("b210-native-kanji-v1", "b210-native-kanji-v2")
source = source.replace("b210-native-words-v1", "b210-native-words-v2")
replace('mode + "-draft-v2"', 'mode + "-integrated-v3"')
replace('"b210-" + category + "-cases-v1.json"', '"b210-" + category + "-cases-v2.json"')
replace('json_document("literal-" + category + "-cases", cases)',
    '''json_document("literal-" + category + "-cases", {
        "directGuards": cases["directGuards"], "uniquePairCount": cases["uniquePairCount"],
        "projection": "Exact executed pair values. Authored provenance commentary is withheld for blind review; raw input hash remains in proof-bindings.",
    })''')
replace("b210-native-type-draft-v2", "b210-native-type-integrated-v3")
source = source.replace("5833", "5835")
replace('type_report["casesPerStage"] == 36', 'type_report["casesPerStage"] == 62')
replace('json_document("native-type-report", type_report)',
    'assert len(type_report["changes"]) == 25 and len(type_report["gradeChanges"]) == 12\n'
    'json_document("native-type-report", type_report)')
start = source.index('for name in ("b210_checks.py"')
end = source.index('for name in ("reading_options.py"', start)
source = source[:start] + '''for name in ("b210_integrated_gates.py", "b171_legacy_check.py",
             "b210-integrated-v3-reverse-expanded.py", "b171_reverse_kanji.py",
             "b210_native_kanji_v2.py", "b210_native_words_v2.py",
             "b210_native_words_v2.kt", "b210_native_type_v2.py", "b210_reverse_word_screen_v3.py"):
    supplied_text(Path(name).stem + "-code", name)
''' + source[end:]
start = source.index('staged = load("b210-staged-verification.json")')
end = source.index("manifest_record = ", start)
source = source[:start] + '''candidate = load("b210-candidate-bindings-v3.json")
assert candidate["snapshot"] == snapshot and len(candidate["bindings"]) == 33
for name, row in candidate["bindings"].items():
    raw = blob(name)
    assert sha(raw) == row["sha256"] and len(raw) == row["bytes"], name
candidate["freshCommitComparison"] = {"snapshot": snapshot, "matchingBlobs": 33}
json_document("candidate-committed-blobs", candidate)
supplied_text("full-tools-tests", "b210-integrated-v3-unittest.txt")
''' + source[end:]
source = source.replace("11386", "11388")
replace("(14, 9, 0)", "(16, 10, 0)")
source = source.replace("b210-author-v2-render", "b210-author-v3-render")
source = source.replace("b210-author-v2-preview", "b210-author-v3-preview")
replace('len(render["captures"]) == 36', 'len(render["captures"]) == 42')
replace("len(images) == 47", "len(images) == 54")
replace("len(sources) == 18", "len(sources) == 21")
source = source.replace("All eighteen displayed bodies", "All twenty-one displayed bodies")
source = source.replace("Text scan of eighteen active articles", "Text scan of twenty-one active articles")
replace(
    "Native witnesses ran before signing; every installed input hash matches the signed manifest. Archive/audit/budget/packages ran at the signed commit.",
    "Expanded native witnesses, canonical/readability checks, full tools tests, renders and committed archive/package checks ran on this signed integrated tree; every installed input hash matches its manifest.")
start = source.index('put("snapshot.txt", f"""')
end = source.index("inventory = {", start)
source = source[:start] + '''put("snapshot.txt", f"""B210 integrated mechanical supplement: {snapshot}; contentVersion {version}.
Shared sample: b210-packet-{snapshot[:12]}. Eleven new and ten retained articles;120 complete committed JMdict families plus four additional reverse-screen families;172 complete comparison articles; unfiltered2071-kanji/5835-word catalogs. Evidence here is not writer or peer acceptance.
The integrated base is1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359; selection remains5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873. Both signed candidate ancestors are preserved, and upstream使/用 blobs are unchanged. Metadata/reading source-index files equal the integrated base. This is a local signed candidate, not publication.
Current-content JVM witnesses: Kanji Reading five selected keys,143 pools,9152 draws,zero measured violations; Kanji Meaning46 direct pairs,17664 partial and6528 full draws,zero measured violations. Word Reading six targets,24 pools,1536 draws,zero measured violations. Word Meaning28 direct pairs,29 targets,21504 counterfactual and21504 installed partial draws plus7424 full draws,zero final measured violations. Consult source for sparse-pool limits and exact operations.
Android revision: fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20. Kanji and Type use the real core; Word selectors use exact native fragments, all eleven WordCard fields and a disclosed six-value WordDirection stand-in. Real Type parses5835 words and62 selected cases per stage. The current-corpus control strips Type declarations from nine eligible target identities; six actually have declarations. Twenty-five whole rows differ, including hints; twelve verdicts change. KanaOnly is not full correct recall. Four earlier controls remain unchanged. Actual grades do not establish linguistic exclusivity.
Exact-base reverse kanji port: ten fallback prompts,zero newly reachable meaning options,eight reading checks,zero new non-name or name-only collisions. The name-only秀/しょう Starter-plus-holder witness already occurs before and after; it is not newly introduced. This is a port, not fresh native reverse execution. The full-pin word join scans219335 families,six new donor keys,5829 retained identities,ten matched families and zero potential retained targets.
Legacy lint remains exit1 with15 errors/35 warnings. All original output and code are supplied. The four added warnings concern retained印's source/curation fields and retained目印's citation line. The errors match the earlier structure-allowlist/inherited-row set; this is not a clean legacy-lint result. The other eight scoped diagnostics exit0; canonical validation reports0 errors. Whole-file readability remains nonzero for unchanged 'simply' in押 and押す. The current full tools suite ran526 tests and returned OK. No client/audit/validator code was changed.
Exact committed archive checking verifies11388 runtime hashes:16 additions,ten modifications,no removals against the integrated base. Four indexed packages contain11389 entries including manifest. All33 candidate blobs are bound. All three unpublished candidate commits have locally valid registered-key signatures with the stop-cran committer identity; remote verification still belongs to publication. Local checks do not substitute for exact-SHA public CI or served-download receipts.
Rendering:42 full-page images and12 mobile table-right-edge captures for all21 articles. Headers and bodies bind8a2225bdb5d1b89f. The renderer is GitHub GFM/local CSS in headless Edge at1280x900 and390x844, not native Android or physical-phone evidence. Inspect appropriate images and report exact actual coverage; generation, hashes and layout assertions are not visual review.
No author rubric, selection adjudication or peer findings are supplied. Review the assigned facet and scoped coverage separately. Tools remain strictly serial, one direct call per response; finish truncated reads and stop on denial. No edits, publication, nested agents or persistent processes.
""")
''' + source[end:]
replace('"typeCases": 36', '"typeCases": 62')
effective = F / "b210-mechanical-v3-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
