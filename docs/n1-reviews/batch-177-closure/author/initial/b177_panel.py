"""Freeze B177's common evidence and run fresh serial facet reviewers."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b176_panel.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
exec(compile(adapter, str(files / "b176-panel-adapter.py"), "exec"))
source = source.replace("b176", "b177").replace("B176", "B177").replace("batch-176", "batch-177")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change("assert len(paths) == 21", "assert len(paths) == 18")
change("all 21 kanji-*.md", "all 18 kanji-*.md")
change("b177-gates-initial", "b177-gates-corrected")
change(
    "Ten new kanji: 枠 枢 某 核 栽 桟 棄 棟 棺 楼. Eleven new word articles, seven changed reused articles, 17 reciprocal pairs, 21 frozen reading dispositions and 11 selected raw readings/keys. All selected support spellings qualify by priority tags; no untagged exception. Existing 捨てる remains the teaching spelling; 棄てる is recognition-only. 鐘 retains its original reading metadata and curation.",
    "Ten new kanji: 槽 欺 款 殉 殖 殴 江 没 沼 沿. Eight new word articles, ten changed reused articles, 15 reciprocal pairs, 23 frozen reading dispositions and ten selected raw readings/keys. All selected support spellings qualify by priority tags; no untagged exception. Existing 増える and kana-headed なぐる are reused through 殖える and 殴る; their identity, levels and kanji arrays are unchanged. The adopted source packet contains 120 complete families.",
)
change("778 of 1228 additions delivered, 450 absent", "788 of 1228 additions delivered, 440 absent")
change(
    'for key in ("exceptionalSupport", "reuseDecisions", "additionalWordReadings", "limits")',
    'for key in ("additionalWordReadings", "limits")',
)
change(
    '    chunks(packet, "external", [json.dumps(record, ensure_ascii=False, indent=1) for record in external["records"]])',
    '''    external_records = external["entries"] + [
        {"kanji": key, **value} for key, value in external["characterEntries"].items()]
    chunks(packet, "external", [json.dumps(record, ensure_ascii=False, indent=1) for record in external_records])''',
)
change(
    'assert not proof["newArticleLintErrors"] and not proof["newArticleLintWarnings"]',
    'assert not proof["newArticleLintErrors"] and not proof["newUnqualifiedLintWarnings"] '
    'and len(proof["qualifiedSpellingReuseWarnings"]) == 2',
)
start = source.index("    rx = re.compile(")
end = source.index("\n    labels = []", start)
source = source[:start] + r'''    rx = re.compile(r"tank|vat|trough|vessel|aquarium|fish|pond|lake|swamp|marsh|river|inlet|bay|coast|shore|water|deceiv|delud|cheat|trick|fraud|fals|clause|article|provis|terms|contract|agree|promis|condit|death|die|dead|duty|sacrific|increase|multiply|breed|propagat|grow|plant|cultur|cultiv|raise|nurtur|rear|hit|beat|strik|punch|blow|Edo|Tokyo|capital|sunset|sundown|dusk|evening|sink|disappear|vanish|follow|along|comply|conform|obey|imitat|respond|edge|border|rim|side", re.I)''' + source[end:]
start = source.index("All 21 new articles are lint-clean.")
end = source.index(" These models do not certify every future pool.", start)
source = source[:start] + (
    "The eighteen new articles have zero lint errors and exactly two qualified legacy-helper warnings: "
    "the selected alternative spellings in 増える and kana-headed なぐる do not belong in those articles' unchanged written-kanji arrays. "
    "The exact-base comparison retains four old omissions (約: つづ.まる, つづ.める, つづま.やか; 職: ソク) and 55 old warnings. "
    "The kanji safety report has zero errors and thirty note-mention warnings. Five latent kanji reading collisions are not drawable in the inspected production, Starter or one-holder pools. "
    "The word proof adds separately verified 水槽/みずぶね and 日没/にちもつ readings to the pinned dictionary evidence. "
    "The sixteen direct word pairs have 6400 full-pool and 3200 four-word partial-pool counterfactual draws; excluded choices are not restored just to fill a slot."
) + source[end:]
change(
    'assert launcher.count("b171-review-runs") == 1',
    '''launcher = launcher.replace(
    "Use ONE read or fetch per response, serially; never parallel calls.",
    "Use exactly ONE tool call per assistant response: read one file or fetch one page, wait for the result, then read the next. Never batch independent reads and never make parallel calls."
)
assert launcher.count("b171-review-runs") == 1''',
)
exec(compile(source, str(files / "b177-panel-effective.py"), "exec"))
