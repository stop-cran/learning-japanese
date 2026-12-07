"""Prepare the expanded common sample, withholding author and peer judgments."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b210-packet-effective.py").read_text("utf-8")


def replace(old, new, count=1):
    global source
    assert source.count(old) == count, (old, source.count(old), count)
    source = source.replace(old, new)


replace("bb68643ca658ebbc8b895b06778a4246c76bdfed", "8e681945b0c762b3504be9428eb998f1834bc587")
replace("ae1dc7be3dcf87fb", "8a2225bdb5d1b89f")
replace('for r in ledger["supportMappings"] if r["newArticle"]',
        'for r in ledger["supportMappings"] + ledger["supplementaryMappings"] if r["newArticle"]')
replace("len(new) == 9 and len(reused) == 9", "len(new) == 11 and len(reused) == 10")
replace("len(entries) == len(elements) == 114", "len(entries) == len(elements) == 120")
replace('for row in ledger["supportMappings"] for eid in row["entryIds"]',
        'for row in ledger["supportMappings"] + ledger["supplementaryMappings"] for eid in row["entryIds"]')
replace("len(primary) == 6", "len(primary) == 8")
replace("b210-four-v2-reverse-word-screen.json", "b210-six-v3-reverse-word-screen.json")
replace("92-family committed packet", "120-family committed packet")
replace('{"kanji": 2071, "words": 5833}', '{"kanji": 2071, "words": 5835}')
replace('"b210-panel-state.json"', '"b210-panel-state-v3.json"')
first = source.index('put("snapshot.txt", f"""')
last = source.index("inventory = {", first)
source = source[:first] + '''document("revision-from-initial", git(
    "diff", "--unified=3", "bb68643ca658ebbc8b895b06778a4246c76bdfed", snapshot,
    "--", *(new + reused)).decode("utf-8"))
put("snapshot.txt", f"""B210 expanded common sample: {snapshot}
Integrated base: {ledger['baseCommit']}; selection base: {ledger['selectionBase']}; contentVersion {manifest['contentVersion']}.
Five new kanji: 捷 捺 敦 斐 於. Six new words: 敏捷 押捺 斐然 正義の名において 押印 捺印. Ten retained article deltas: 印 敏 押 然 正 義 名 and 惇厚 速い 押す.
All facets receive the same21 complete learner articles:11 new in common-*.txt and10 retained in reused-*.txt. changed-*.txt compares retained passages against the integrated base; revision-from-initial-*.txt compares this whole learner scope against bb68643c. FILE headings identify canonical paths; subtract the added heading for original line numbers. Retained verdicts cover changed passages and direct interactions, not unrelated inherited teaching.
The two seal-peer articles are new to this review round. Assess their assigned facet independently from the text and sources; no peer report, author score or author adjudication is in these packets. An original reviewer may separately confirm their own earlier findings against the actual diff; this is not a second blind initial review of the unchanged original sample.
There are120 complete committed JMdict families, plus{len(extra)} additional complete reverse-screen families, and{len(comparisons)} complete comparison articles. The eight primary families cover all mapped articles, including1180480 押印 and1459700 捺印. Flags, spelling/reading restrictions, senses and parts of speech are complete. Read complete applicable families and actual comparison bodies for the assigned facet and state omissions.
Twenty frozen raw reading rows have dispositions: five selected and fifteen source-only. Eighteen reciprocal pairs cover all eight mapped articles, including the unchanged 惇/厚 links, the alternate 敦厚 and 正義の名に於て spellings, and supplementary rare 捷い recognition through 速い. No frozen baseline pair is newly activated. Mapping presence is not approval.
Source priority tags include news2/spec2 under owner comment7112026459. Form-specific priority, rare and search-only flags do not automatically transfer between spellings. Absence of a flag is not measured frequency. Metadata comes from the frozen source. No new word has an inferred JLPT level. Current contracts supersede obsolete delivery/review details in the historical support-policy capture.
Publisher observations are carried headed captures, not a fresh fetch by the reviewer. JapanDict is JMdict-derived, not independent lexical corroboration. The short-form/whole-expression distinction and mixed reading allocation remain explicit; dictionary recognition is not idiomatic-frequency evidence. The seal-peer source notes distinguish the JMdict action sense from Digital Daijisen's additional impression sense.
Complete unfiltered2071-kanji/5835-word metadata catalogs support discovery; they are not whole bodies or actual option vectors. Guards are direct pairs, not transitive cliques. Type, Meaning and Reading have different input/acceptance rules. An observed Wrong grade does not itself prove a Japanese answer invalid or an English clue unique.
Accepted delivery remains1076/1228 additions (1070 N1 plus six retained N2),152 absent. These five signed local candidates remain unpublished. The separate b210-mechanical-{snapshot[:12]} packet supplies raw current-content gates, four native selector witnesses,62-case Type/control results, exact-base reverse checks, full-pin reverse-word screen, archive/package bindings and current render locations.
Native runs and rendered bodies bind8a2225bdb5d1b89f. Finite JVM checks and GFM/local-CSS captures do not certify every pool, importer/database/scheduler/UI behavior, native Android or physical-phone fonts. Legacy lint exits1; no new audit/client/validator code belongs to this correction.
Assess the assigned facet and scoped coverage separately as CLEAN / NEEDS FIX / UNVERIFIED. Identify unassigned facets. Findings need severity, facet, file/lines, precise claim, impact, remedy, evidence and confidence. Keep optional suggestions and limits separate. No finding quota, majority vote or family ranking.
Keep review tools strictly serial: one direct tool call per response, complete truncated reads, and stop on denied access instead of alternate paths or tools. Text chunks are at most17000 UTF-8 bytes except inventory.json. No edits, commits, pushes, public posts, nested agents or persistent processes. Report actual file/pixel coverage and the exposed response model, not only the requested label.
""")
''' + source[last:]
effective = F / "b210-packet-v3-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
