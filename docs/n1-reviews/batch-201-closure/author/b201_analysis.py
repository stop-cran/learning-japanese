"""Compare B201 with exact-base diagnostics while retaining raw failures."""
import sys
from pathlib import Path

F = Path(__file__).parent
kind = sys.argv.pop(1)
if kind == "local":
    source = (F / "b192-local-effective.py").read_text("utf-8")
    source = source.replace("b192-", "b201-").replace("batch-192", "batch-201")
    a = source.index("expected_aliases =")
    b = source.index("assert set(expected_components)", a)
    source = source[:a] + '''
expected_aliases = {
    "魂": ("御霊", "御魂", "たま"),
    "麗": ("きれい", "綺麗", "レイ"),
}
expected_warnings = {
    f"kanji/{ch}.md: {raw} example {word} does not declare {ch} in kanji:"
    for ch, (word, spelling, raw) in expected_aliases.items()
}
expected_components = {"騰": None, "髄": "遀", "魂": "云", "麗": "丽", "麻": None}
''' + source[b:]
    a, b = source.index("    structure = {"), source.index("    grade =")
    source = source[:a] + '    structure = ["compound" if ch == "麻" else "phonetic-compound"]\n' + source[b:]
    source = source.replace(
        'entry["formation"]',
        '"See the inspected Kanjipedia account in batch-201-external-evidence.json."',
    ).replace("== 15", "== 8")
    a = source.index("resolved_baseline_errors =")
    b = source.index('assert set(baseline_reports["draft"]["warnings"])', a)
    source = source[:a] + '''
resolved_baseline_errors = []
assert baseline_reports["base"]["errors"] == baseline_reports["draft"]["errors"], baseline_reports
for reused in ledger["changedReusedPassages"]:
    name = Path(reused["article"]).stem
    before_cards, after_cards = (base_k, kc) if reused["article"].startswith("kanji/") else (base_w, wc)
    assert before_cards[name][0] == after_cards[name][0], reused["article"]
''' + source[b:]
    source = source.replace("assert len(stroke_rows) == 10", "assert len(stroke_rows) == 5")
    source = source.replace('"tenRuntimeStrokeHashesMatchPinnedConversion": True',
                            '"runtimeStrokeHashesMatchPinnedConversion": True, "runtimeStrokeCount": 5')
elif kind == "meta":
    source = (F / "b200_analysis.py").read_text("utf-8")
    source = source.replace("b200", "b201").replace("batch-200", "batch-201")
    sys.argv.insert(1, kind)
else:
    raise ValueError(kind)
effective = F / ("b201-" + kind + "-adapter-effective.py")
effective.write_text(source, encoding="utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
