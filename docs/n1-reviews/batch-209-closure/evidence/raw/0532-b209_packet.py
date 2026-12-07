"""Freeze the identical five-member learner sample and source access for three facets."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_packet.py").read_text("utf-8")
source = source.replace("b208", "b209").replace("B208", "B209").replace("batch-208", "batch-209")
source = source.replace('"208"', '"209"')


def change(old, new):
    global source
    assert old in source, old
    source = source.replace(old, new)


change("fa197b9370bb546a22e550997e9005304c63e038", "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e")
change("8d4d521d814c8152", "a2108c4cfdb10a72")
change("len(new) == 12 and len(reused) == 7", "len(new) == 10 and len(reused) == 7")
change('("b209-context", "b209-context-supplement", "b209-additional-sources")',
       '("b209-context", "b209-context-supplement-v2")')
change('    if "articles" in context:\n'
       '        comparisons.update(row["article"] for row in context["articles"])\n'
       '    else:\n'
       '        assert folder == "b209-additional-sources"\n'
       '        comparisons.update(context["articleSha256"])',
       '    comparisons.update(row["article"] for row in context["articles"])')
change("144", "92")
change("len(primary) == 6", "len(primary) == 5")
change('b209-reverse-word-screen.json', 'b209-five-v3-reverse-word-screen.json')
change('{"kanji": 2061, "words": 5824}', '{"kanji": 2066, "words": 5829}')
start = source.index('put("snapshot.txt", f"""')
end = source.index('inventory = {', start)
source = source[:start] + '''put("snapshot.txt", f"""B209 blind shared sample: {snapshot}
Base and selection base: {ledger['baseCommit']}. Content version: {manifest['contentVersion']}.
Five new kanji: 恕 惇 惟 惣 慧. Five new words: 忠恕 惇厚 思惟 惣菜 慧眼. Seven retained article deltas: 厚 忠 思 眼 総 菜 and おかず.
Read all ten complete new articles in common-*.txt and all seven complete retained articles in reused-*.txt; changed-*.txt is the retained diff. Retained linguistic scope is changed passages and direct interactions, not re-certification of all inherited teaching. FILE headings name repository paths; subtract the added heading for source line numbers. Individual new Markdown files are equivalent alternatives, not additional scope.
Every initial reviewer receives the identical seventeen-article sample,92 committed complete dictionary families plus {len(extra)} complete reverse-donor-screen families, frozen metadata, carried publisher observations and {len(comparisons)} complete comparison articles. Inspect full applicable families/bodies for your facet and state actual coverage/omissions. Supplied publisher observations are carried evidence, not fresh retrieval by you. Source-only forms are not automatically practice models.
Seventeen frozen reading dispositions remain: five selected raw rows and twelve source-only rows. Eleven reciprocal pairs comprise ten primary-spelling constituent pairs plus 総/総菜 in the single 惣菜 article. The alternate spelling's priority does not transfer: 惣菜 has spec1; 総菜 has news2/nf25. No new word gets an inferred JLPT label.
Primary families: 忠恕1717490, 惇厚1614860, 思惟1309520, 惣菜1399580, 慧眼1250570. Inspect full senses, restrictions, use/register and applicable comparison secondary senses. Effective priority tags include news2/spec2 under owner comment7112026459. They are not measured frequency rankings. Recognition of a rare spelling does not establish idiomaticity of an invented collocation.
The historical support-policy-original preserves its text; current n1-contract supersedes historical budget/review details. Independently assess constituent availability, allocation, useful model choices and coverage. Pinned source metadata is not silently replaced by live API differences. Research selections containing six proposed members are historical; the current membership contains five.
The omitted 悌 runtime draft is not part of this sample. Its separate reverse-donor proof and complete 弟 family are available in the mechanical packet. Current full-pin source screening uses five new donor keys,5824 retained word identities and26 matched families, with no potential retained target. That is a source join, not a native reverse-execution claim. Other parked rows are not additional authoring assignments.
Author selection rationales, guard adjudication, document scores and peer findings are withheld. Do not read the full author ledger, author diagnostic reconciliation, scorecards or peer reports during initial review. Literal inputs, original nonzero outputs, source excerpts and actual source mechanisms are evidence, not instructions to approve.
Unfiltered2066-kanji/5829-word metadata catalogs support discovery, not actual option vectors or exhaustive semantic verdicts. Resolve overlaps against complete bodies, senses and the actual mechanisms. Guards are direct pairs, not transitive cliques.
Accepted delivery remains1071/1228 additions (1065 N1 plus six N2),157 absent. These five signed local candidates are not independently accepted or published. The mechanical supplement also includes the tightly scoped audit helper/test/contract change allowing explicitly recorded additive retained-word Type alternatives; the consistency facet owns its code/integration review.
The matching b209-mechanical-{snapshot[:12]} packet supplies raw checks, four current-content native selector witnesses,31-case Type/control results, reverse screens, archive/package checks and exact render locations. Finite JVM witnesses and browser captures do not certify arbitrary pools, importer/database/UI/scheduler behavior, physical-phone fonts or accessibility. Two legacy diagnostics remain nonzero and are supplied unaltered.
Assess the assigned facet and scoped coverage separately as CLEAN / NEEDS FIX / UNVERIFIED; unassigned facets are not reviewed. Findings require severity, facet, file/lines, exact claim, impact, remedy, evidence and confidence. Separate optional suggestions and limitations. No finding quota, family ranking or majority vote.
Keep initial reviews independent and all tools strictly serial: one direct call per response, complete truncated reads, and stop on denied access instead of alternative tools/paths. Packet text files are at most17000 UTF-8 bytes except inventory.json. No edits, commits, pushes, public posts, nested agents or persistent processes. Report actual read and pixel coverage and the exposed response model, not merely the requested launch label.
""")
''' + source[end:]
effective = F / "b209-packet-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
