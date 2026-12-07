"""Witness only the adjudicated 広報/掲示 meaning pair through native fragments."""
from pathlib import Path

F = Path(__file__).parent
harness = (F / "b208_native_words_v2.kt").read_text("utf-8")
assert harness.count("check(pairs.size == 24)") == 1
harness = harness.replace("check(pairs.size == 24)", "check(pairs.size == 1)")
old = "val targets = (expected.keys + pairs.flatMap { listOf(it.first, it.second) }).toSet().sorted()"
new = "val targets = pairs.flatMap { listOf(it.first, it.second) }.toSet().sorted()"
assert harness.count(old) == 1
harness = harness.replace(old, new)
target = F / "b208_native_word_review_pair.kt"
if target.exists():
    assert target.read_text("utf-8") == harness
else:
    target.write_text(harness, "utf-8", newline="\n")
source = (F / "b208_native_words_v2.py").read_text("utf-8")
source = source.replace("b208-native-words-v2", "b208-native-word-review-pair")
source = source.replace("b208-word-cases-v2.json", "b208-word-review-pair.json")
source = source.replace("b208_native_words_v2.kt", "b208_native_word_review_pair.kt")
assert source.count('== cases["uniquePairCount"] == 24') == 1
source = source.replace('== cases["uniquePairCount"] == 24', '== cases["uniquePairCount"] == 1')
source = source.replace(
    "Meaning pairs use both directions, two partial-pool orders and two full-pool orders, with 64 seeds; three safe choices are not four-choice availability.",
    "Only the adjudicated 広報/掲示 meaning pair: both directions, both target orders, neutral-target distractor co-occurrence, and both full-pool orders. Native nonzero initial output is preserved; source adjudication, not co-occurrence alone, establishes the ambiguity.")
exec(compile(source, str(F / "b208-native-word-review-pair-effective.py"), "exec"))
