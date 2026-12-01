"""Freeze B179's complete common sample for fresh serial blind facet reviews."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b178_panel.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
exec(compile(adapter, str(files / "b178-panel-adapter.py"), "exec"))
source = source.replace("b178", "b179").replace("B178", "B179").replace("batch-178", "batch-179")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change("assert len(paths) == 21", "assert len(paths) == 26")
change("all 21 kanji-*.md", "all 26 kanji-*.md")
change(
    "Ten new kanji: 泌 泰 洞 津 洪 浄 浜 浦 浪 浸. Eleven new word articles, nine changed reused articles, 18 reciprocal pairs and 21 frozen reading dispositions. Eleven selected raw rows yield ten prompts under the native distinct-stem cap; 浸す and 浸る share ひた. All selected principal support spellings qualify by priority tags; no spelling reuse or untagged exception. The packet contains 133 complete dictionary families.",
    "Ten new kanji: 涯 淑 添 渉 渓 渦 溝 滋 漂 漆. Sixteen new word articles, fourteen changed reused articles, 27 reciprocal pairs and 22 frozen reading dispositions. Sixteen selected raw rows yield fifteen offered stems; 添える and 添う share そ. Six rows remain source-only. All selected principal support spellings qualify by priority tags; no spelling reuse or untagged exception. The packet contains 142 complete dictionary families.",
)
change("798 of 1228 additions delivered, 430 absent", "808 of 1228 additions delivered, 420 absent")
change(
    '        folder = "b179-gates-word-corrected" if name == "word_quiz" else "b179-gates-corrected"',
    '        folder = "b179-gates-corrected"',
)
change(
    'for key in ("additionalWordReadings", "limits")',
    'for key in ("additionalWordReadings", "limits", "baselineInspection", "completeFamilyInspection", "authorAccessNotes")',
)
change(
    '{"kanji": key, **value} for key, value in external["characterEntries"].items()]',
    '{"kanji": key, "observation": value} for key, value in external["characterObservations"].items()]',
)
start = source.index("    rx = re.compile(")
end = source.index("\n    labels = []", start)
source = source[:start] + r'''    rx = re.compile(r"edge|shore|end|limit|bound|life|lifelong|lifetime|refin|grace|virtu|good|lady|ladies|woman|women|femal|add|append|attach|supplement|accompan|snug|nestl|close|beside|support|cross|wade|ford|involv|deal|negotiat|bargain|discuss|consult|valley|gorge|ravine|mountain stream|river|vortex|whirl|swirl|spiral|turmoil|trouble|ditch|groove|gutter|channel|trench|rift|gap|sewer|drain|nutrition|nutrient|nourish|cultivat|grow|increase|flourish|drift|float|waft|bleach|lacquer|varnish|coating|paint|black|seven", re.I)''' + source[end:]
start = source.index(" All 21 new articles have no lint errors or warnings;")
end = source.index(" Their complete outputs", start)
source = source[:start] + (
    " All 26 new articles have no lint errors or warnings. The exact-base comparison retains 37 inherited errors "
    "and 54 warnings; five missing-Metadata warnings disappeared. The older reading-options superset prints "
    "漆/しち, while exact N1/All, Starter and one-holder reachability reports no drawable ordinary or name-only "
    "attested alternatives. The eight explicit before/after checks include a counterfactual Starter hit. "
    "The separate word reading port models exact string deduplication and does not use meaning exclusions. "
    "It checks the attested additional 溝 and 漆 readings without changing frozen metadata. The 43 direct "
    "meaning pairs have 17200 full-pool and 8600 four-word partial-pool draws; inspect newly reachable cutoff "
    "labels rather than assuming pair removal cannot affect fallback. Eleven reverse meaning prompts and "
    "22 reverse reading checks found no newly reachable ordinary or name-only collisions. "
    "These ports are bounded evidence, not execution on an Android device or approval of all possible future pools."
) + source[end:]
change(
    '"b179_word_reading_proof.py", "b177_word_reading_proof.py", "b173_word_reading_proof.py"):',
    '"b179_word_reading_proof.py", "b173_word_reading_proof.py"):',
)
exec(compile(source, str(files / "b179-panel-effective.py"), "exec"))
