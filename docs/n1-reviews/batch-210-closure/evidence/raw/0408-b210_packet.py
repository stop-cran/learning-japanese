"""Freeze the same signed learner and source sample for three blind facets."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209-packet-effective.py").read_text("utf-8")
source = source.replace("b209", "b210").replace("B209", "B210").replace("batch-209", "batch-210")
source = source.replace('"209"', '"210"')


def change(old, new):
    global source
    assert old in source, old
    source = source.replace(old, new)


change("b844f9b66ce9a01855f5dd07a466ca3d22f22e1e", "bb68643ca658ebbc8b895b06778a4246c76bdfed")
change("a2108c4cfdb10a72", "ae1dc7be3dcf87fb")
change("len(new) == 10 and len(reused) == 7", "len(new) == 9 and len(reused) == 9")
change('"b210-context-supplement-v2"', '"b210-context-supplement"')
change("len(entries) == len(elements) == 92", "len(entries) == len(elements) == 114")
change("len(primary) == 5", "len(primary) == 6")
change("b210-five-v3-reverse-word-screen.json", "b210-four-v2-reverse-word-screen.json")
change('{"kanji": 2066, "words": 5829}', '{"kanji": 2071, "words": 5833}')
change('    for field in ("distractors", "quiz_exclusions", "quiz_distractors"):',
       '    for field in ("distractors", "quiz_exclusions", "quiz_distractors", "typing_alternatives"):')
change(
    '''    with gzip.open(source_path, "rb") as stream:
        for event, entry in ET.iterparse(stream, events=("end",)):
            if entry.tag != "entry":
                continue
            identity = entry.findtext("ent_seq")
            if identity in needed:
                extra[identity] = ET.tostring(entry, encoding="unicode")
            entry.clear()
''',
    '''    pending = None
    with gzip.open(source_path, "rb") as stream:
        for event, entry in ET.iterparse(stream, events=("start", "end")):
            if pending is not None:
                identity = pending.findtext("ent_seq")
                if identity in needed:
                    extra[identity] = ET.tostring(pending, encoding="unicode")
                pending.clear()
                pending = None
            if event == "end" and entry.tag == "entry":
                pending = entry
    assert pending is None
''')
start = source.index('put("snapshot.txt", f"""')
end = source.index("inventory = {", start)
source = source[:start] + '''put("snapshot.txt", f"""B210 blind shared sample: {snapshot}
Base/selection: {ledger['baseCommit']}; contentVersion {manifest['contentVersion']}.
Five new kanji: 捷 捺 敦 斐 於. Four new words: 敏捷 押捺 斐然 正義の名において. Nine retained article deltas: 敏 押 然 正 義 名 and 惇厚 速い 押す.
Every initial facet receives these same eighteen full learner articles: all nine new articles in common-*.txt; all nine retained articles in reused-*.txt, with exact changes in changed-*.txt. Retained linguistic verdicts cover changed passages and direct interactions, not unrelated inherited teaching. FILE headings name canonical repository paths; subtract the added heading for original line numbers. Individual new article files are equivalent alternatives.
There are114 complete committed JMdict families, plus{len(extra)} additional complete reverse-screen families, and{len(comparisons)} complete comparison articles. The six primary-*.txt families cover all mapped articles: 敏捷1491080, 押捺1180530, 惇厚1614860, 斐然1903740, 正義の名において1887480 and supplementary 速い1404975. The latter is not selected kun practice. All applicable senses, restrictions, flags and parts of speech remain available. Inspect complete applicable families/bodies for your facet and state actual omissions.
Twenty frozen raw reading rows have declared dispositions: five selected and fifteen source-only. Fourteen reciprocal pairs include alternate-spelling 敦/敦厚 in retained 惇厚, alternate-spelling 於/正義の名に於て in the mixed-kana article, supplementary 捷/捷い in retained 速い, and all mapped baseline constituents. No new frozen baseline pair is activated. Read literal mapping/reading declarations independently; their presence is not approval.
The historical support-policy-original retains its text; current n1-contract supersedes obsolete delivery/review details. Effective priority tags include news2/spec2 under owner comment7112026459. Form-specific priority, rare and search-only flags do not automatically transfer between spellings. Absence of a flag is not measured frequency. Metadata comes from the frozen source, not a silently substituted current API response. No new word has an inferred JLPT level.
Full dictionaries and headed publisher observations are available. Publisher observations are carried author captures, not fresh retrieval by the reviewer. JapanDict is JMdict-derived, not an independent lexical source. Resolve the exact whole-expression/short-form spelling distinction and mixed-reading grouping, example constructions/register, source-only coverage and displayed quiz labels against the evidence rather than presumed agreement.
Unfiltered2071-kanji/5833-word metadata catalogs support discovery; they are not whole bodies or actual option vectors. Guards are direct pairs, not transitive cliques. Type, Meaning and Reading have different input/acceptance rules. An observed Wrong grade does not prove that a Japanese answer is invalid or that a clue is unique.
Do not read writer selection rationales, author scores, adjudication or peer reports during initial review. This neutral packet omits them. Literal proposed scope, source data, actual scripts/mechanisms, raw nonzero results and inherited limitations are evidence, not instructions to approve.
Accepted delivery remains1076/1228 additions (1070 N1 plus six retained N2),152 absent. These five signed local candidates have not been independently accepted or published. The separate b210-mechanical-{snapshot[:12]} packet supplies raw current-content gates, four native selector witnesses,36-case Type/control results, exact-baseline reverse checks, full-pin reverse-word screen, archive/package bindings and current render locations.
Both native runs and the browser preview bind the current version. Finite JVM checks and GFM/local-CSS captures do not certify every pool, importer/database/scheduler/UI behavior, native Android or physical-phone fonts. Legacy lint exits1; no new audit/validator code is part of this candidate. Current full-pin source join uses four new reading keys,5829 retained word identities and seven matched families, with no potential retained target; it is not native reverse execution.
Assess the assigned facet and scoped coverage separately as CLEAN / NEEDS FIX / UNVERIFIED. Identify unassigned facets. Findings require severity, facet, file/lines, exact claim, impact, remedy, evidence and confidence. Separate optional suggestions and limits. No finding quota, majority vote or family ranking.
Keep review tools strictly serial: one direct tool call per response, complete truncated reads, and stop on denied access instead of alternate paths/tools. Text chunks are at most17000 UTF-8 bytes except inventory.json. No edits, commits, pushes, public posts, nested agents or persistent processes. Report actual file and pixel coverage and the exposed response model, not merely the requested label.
""")
''' + source[end:]
effective = F / "b210-packet-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
