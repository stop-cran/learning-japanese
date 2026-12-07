"""Replay the corrected literal guard sets through the existing native witnesses."""
from pathlib import Path
import hashlib
import json
import sys

F = Path(__file__).parent
kind = sys.argv.pop(1)
assert kind in ("kanji", "words")


def retain(path, text):
    if path.exists():
        assert path.read_text("utf-8") == text
    else:
        path.write_text(text, "utf-8", newline="\n")


if kind == "kanji":
    driver = (F / "b208_native_kanji_v3.kt").read_text("utf-8")
    for old, new in (
        ('"居", "屋")', '"居", "屋", "館")'),
        ('"幅", "敷", "頒")', '"幅", "敷", "頒", "布")'),
        ('"睦", "明", "趣")', '"睦", "明", "趣", "粋")'),
    ):
        assert driver.count(old) == 1
        driver = driver.replace(old, new)
    retain(F / "b208_native_kanji_final.kt", driver)
    source = (F / "b208_native_kanji_v2.py").read_text("utf-8")
    source = source.replace("b208-native-kanji-v2", "b208-native-kanji-final")
    source = source.replace("b208_native_kanji_v2.kt", "b208_native_kanji_final.kt")
    source = source.replace(
        "No unsupported extra reading is invented as a control; all frozen source readings are protected in the candidate trials.",
        "All eighteen frozen readings plus five named publisher-recognized supplemental keys are protected. Supplemental keys do not alter runtime metadata, curation or the selector.")
    source = source.replace(
        "Meaning covers literal direct pairs in two partial-pool orders and two full-pool orders. Sparse pools legitimately offer fewer choices.",
        "Meaning covers all 65 literal direct pairs, including 彬/粋, 庄/館 and 弘/布, in both partial and full orders. Sparse pools legitimately offer fewer choices.")
else:
    original_cases = F / "b208-word-cases-v2.json"
    cases = json.loads(original_cases.read_bytes())
    assert cases["uniquePairCount"] == 24 and "掲示" not in cases["directGuards"]["広報"]
    cases["directGuards"]["広報"].append("掲示")
    cases["uniquePairCount"] = 25
    cases["priorCasesSha256"] = hashlib.sha256(original_cases.read_bytes()).hexdigest()
    cases["scope"] += " The corrected set adds only the adjudicated 広報/掲示 notice/bulletin guard, not a Type alternative."
    retain(F / "b208-word-cases-final.json", json.dumps(cases, ensure_ascii=False, indent=2) + "\n")
    driver = (F / "b208_native_words_v2.kt").read_text("utf-8")
    assert driver.count("check(pairs.size == 24)") == 1
    driver = driver.replace("check(pairs.size == 24)", "check(pairs.size == 25)")
    retain(F / "b208_native_words_final.kt", driver)
    source = (F / "b208_native_words_v2.py").read_text("utf-8")
    source = source.replace("b208-native-words-v2", "b208-native-words-final")
    source = source.replace("b208_native_words_v2.kt", "b208_native_words_final.kt")
    source = source.replace("b208-word-cases-v2.json", "b208-word-cases-final.json")
    assert source.count('== cases["uniquePairCount"] == 24') == 1
    source = source.replace('== cases["uniquePairCount"] == 24', '== cases["uniquePairCount"] == 25')
exec(compile(source, str(F / f"b208-native-{kind}-final-effective.py"), "exec"))
