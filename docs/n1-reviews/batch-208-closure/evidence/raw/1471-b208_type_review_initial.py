"""Record the initial native grades for concrete alternatives raised in review."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_type_cues_v3.py").read_text("utf-8")
source = source.replace('"b208-native-type-v3"', '"b208-native-type-review-initial"')
anchor = '    ("ちょっと", "少し"), ("にわたって", "に亘って"),'
assert source.count(anchor) == 1
source = source.replace(anchor, """    ("巽位", "辰巳"), ("巽位", "巽"), ("巽位", "たつみ"),
    ("庄屋", "名主"), ("庄屋", "なぬし"),
    ("俊彦", "しゅんそく"), ("俊彦", "駿足"),
    ("俊足", "俊彦"), ("俊足", "しゅんげん"),
    ("俊足", "俊足"), ("俊足", "しゅんそく"),
    ("広報", "掲示"), ("広報", "けいじ"), ("掲示", "広報"),
""" + anchor)
source = source.replace("Seventeen supplied inputs", "Thirty-one supplied inputs")
source = source.replace(
    "PASS: all 17 sampled grades unchanged; five actual Type-only hints parsed. Inspect the separate 俊彦/俊足 result for the cue boundary.",
    "RECORDED: 31 initial Type inputs with and without five hints. Grade equality is mechanical evidence, not approval of the rejected alternatives.")
exec(compile(source, str(F / "b208-type-review-initial-effective.py"), "exec"))
