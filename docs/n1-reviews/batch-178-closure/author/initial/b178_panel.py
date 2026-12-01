"""Freeze B178's complete shared sample for fresh serial blind facet reviews."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b176_panel.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
exec(compile(adapter, str(files / "b176-panel-adapter.py"), "exec"))
source = source.replace("b176", "b178").replace("B176", "B178").replace("batch-176", "batch-178")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change(
    "Ten new kanji: 枠 枢 某 核 栽 桟 棄 棟 棺 楼. Eleven new word articles, seven changed reused articles, 17 reciprocal pairs, 21 frozen reading dispositions and 11 selected raw readings/keys. All selected support spellings qualify by priority tags; no untagged exception. Existing 捨てる remains the teaching spelling; 棄てる is recognition-only. 鐘 retains its original reading metadata and curation.",
    "Ten new kanji: 泌 泰 洞 津 洪 浄 浜 浦 浪 浸. Eleven new word articles, nine changed reused articles, 18 reciprocal pairs and 21 frozen reading dispositions. Eleven selected raw rows yield ten prompts under the native distinct-stem cap; 浸す and 浸る share ひた. All selected principal support spellings qualify by priority tags; no spelling reuse or untagged exception. The packet contains 133 complete dictionary families.",
)
change("778 of 1228 additions delivered, 450 absent", "798 of 1228 additions delivered, 430 absent")
change("b178-gates-initial", "b178-gates-corrected")
change(
    '    for name in ("reading_exposure", "reading_options", "quiz_safety", "word_quiz", "meta_scan", "lint"):\n        chunks(packet, "gate-" + name, (FILES / "b178-gates-corrected" / (name + ".txt")).read_text("utf-8").splitlines())',
    '''    for name in ("reading_exposure", "reading_options", "quiz_safety", "word_quiz", "meta_scan", "lint"):
        folder = "b178-gates-word-corrected" if name == "word_quiz" else "b178-gates-corrected"
        chunks(packet, "gate-" + name, (FILES / folder / (name + ".txt")).read_text("utf-8").splitlines())''',
)
change('for key in ("exceptionalSupport", "reuseDecisions", "additionalWordReadings", "limits")',
       'for key in ("additionalWordReadings", "limits")')
change(
    '    chunks(packet, "external", [json.dumps(record, ensure_ascii=False, indent=1) for record in external["records"]])',
    '''    external_records = external["entries"] + [
        {"kanji": key, **value} for key, value in external["characterEntries"].items()]
    chunks(packet, "external", [json.dumps(record, ensure_ascii=False, indent=1) for record in external_records])''',
)
start = source.index("    rx = re.compile(")
end = source.index("\n    labels = []", start)
source = source[:start] + r'''    rx = re.compile(r"secret|ooz|seep|flow|discharg|emiss|expel|peace|calm|safe|secur|stabl|stabil|quiet|cave|hollow|cavit|hole|empty|harbou?r|port|ferry|cross|flood|deluge|wave|tide|water|purif|cleans|clean|pure|wash|pollut|beach|shore|coast|inlet|bay|land|wander|reckless|wast|extravag|spend|consum|expend|immers|soak|moist|damp|wet|absorb|permeat|pickle", re.I)''' + source[end:]
start = source.index(" All 21 new articles are lint-clean.")
end = source.index(" Their complete outputs", start)
source = source[:start] + (
    " All 21 new articles have no lint errors or warnings; exact-base retained diagnostics are in local-proofs.json. "
    "The older reading-options superset and exact pool-specific reachability are separate evidence: "
    "inspect classical 浸す/かす, the full/Starter/one-holder before-and-after checks, and actual curated availability. "
    "The word proof includes classical 浸す/かす and the pinned 分泌/ぶんぴ alternative; "
    "the printed 香水/こうずい flag is also compared against the pre-addition word pool. "
    "Three new KANJIDIC2 name-only reverse observations are disclosed, not promoted as ordinary on/kun readings. "
    "The 27 direct meaning pairs have 10800 full-pool and 5400 four-word partial-pool draws; "
    "excluded choices are not restored just to fill a slot. These ports do not certify every future pool or native execution."
) + source[end:]
change(
    'for path in ("b178_meaning_regressions.py", "b173_meaning_regressions.py"):',
    'for path in ("b178_meaning_regressions.py", "b176_meaning_regressions.py", "b173_meaning_regressions.py", '
    '"b178_word_reading_proof.py", "b177_word_reading_proof.py", "b173_word_reading_proof.py"):',
)
change(
    'assert launcher.count("b171-review-runs") == 1',
    '''launcher = launcher.replace(
    "Use ONE read or fetch per response, serially; never parallel calls.",
    "Use exactly ONE tool call per assistant response: read one file or fetch one page, wait for the result, then read the next. Never batch independent reads and never make parallel calls."
)
assert launcher.count("b171-review-runs") == 1''',
)
exec(compile(source, str(files / "b178-panel-effective.py"), "exec"))
