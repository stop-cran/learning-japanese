"""Adapt the read and hash-bound real Type runner to the installed B208 draft."""
from pathlib import Path

F = Path(__file__).parent


def replace(source, old, new):
    assert source.count(old) == 1, (old, source.count(old))
    return source.replace(old, new)


source = (F / "b207_type_cues_v2.py").read_text("utf-8")
source = source.replace("B207", "B208").replace("b207-native-type-v2", "b208-native-type-v2")
start, end = source.index("probes = ["), source.index('manifest_raw = ')
source = source[:start] + '''probes = [
    ("巴", "鞆絵"), ("巴", "ともえ"),
    ("巽位", "巽位"), ("巽位", "そんい"),
    ("庄屋", "荘屋"), ("庄屋", "しょうや"),
    ("広報", "弘報"), ("広報", "こうほう"),
    ("俊彦", "俊彦"), ("俊彦", "しゅんげん"), ("俊彦", "俊足"),
    ("文質彬彬", "文質彬々"), ("文質彬彬", "ぶんしつひんぴん"),
    ("ちょっと", "少し"), ("にわたって", "に亘って"),
    ("ぜひ", "是非"), ("ぜひとも", "是非共"),
]
targets = {"巴": "One kanji", "庄屋": "Start with 庄", "広報": "Start with 広",
           "文質彬彬": "Repeat 彬 without 々"}
''' + source[end:]
source = replace(source, "assert len(names) == 5818", "assert len(names) == 5824")
source = replace(source, 'f"summary\\t5818\\t{len(probes)}"', 'f"summary\\t5824\\t{len(probes)}"')
source = replace(source,
                 "The counterfactual removes only six installed hints from the same current corpus. It is not a published historical baseline.",
                 "The counterfactual removes only four installed hints from the same current corpus. It is not a published historical baseline.")
source = replace(source, "Eighteen supplied inputs", "Seventeen supplied inputs")
source = replace(source,
                 "磐/巖 and 峯 are additional source-family probes, not newly taught primary articles or a claim that the existing shape cues distinguish every conceivable historical spelling.",
                 "The attested alternate spellings remain distinct from the requested primary spellings. 俊彦/俊足 additionally probes a known secondary-sense overlap; the runner reports the actual grade, not a linguistic verdict.")
source = replace(source,
                 "PASS: all 18 sampled grades unchanged; six actual Type-only hints parsed.",
                 "PASS: all 17 sampled grades unchanged; four actual Type-only hints parsed. Inspect the separate 俊彦/俊足 result for the cue boundary.")
target = F / "b208_type_cues_v2.py"
assert not target.exists()
target.write_text(source, "utf-8", newline="\n")
print("Prepared real Type parser/grader probes for the B208 v2 draft.")
