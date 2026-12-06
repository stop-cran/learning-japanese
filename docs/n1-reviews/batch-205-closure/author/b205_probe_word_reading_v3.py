"""Preserve the undersized-pool diagnostic and add a real four-choice small pool."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b205-probe-word-reading-v2-effective.py").read_text("utf-8")
changes = {
    'OUT = F / "b205-native-preselection-word-reading-v2"':
        'OUT = F / "b205-native-preselection-word-reading-v3"',
    'harness = (F / "b205_probe_word_reading-v2.kt").read_bytes()':
        'harness = (F / "b205_probe_word_reading-v3.kt").read_bytes()',
    '    "typingMetadata": {card["word"]:':
        '    "priorNativeAttempt": {"directory": "b205-native-preselection-word-reading-v2", "exitCode": 1, "reason": "The small pool used two kana-only words, which hasReadingToLearn excludes. The test incorrectly required four options even when only one generated mutation and the correct answer existed. V3 retains this exact pool as an undersized diagnostic and independently requires four choices with three eligible ideographic words."},\n'
        '    "typingMetadata": {card["word"]:',
    '        "64 Kotlin seeds in the complete candidate pool and one deliberately small fixture pool; not exhaustive random reachability.",':
        '        "64 Kotlin seeds in the complete candidate pool, a four-choice small pool with 猫/犬/山, and the original undersized camera/hotel diagnostic. Counts are recorded separately; this is not exhaustive random reachability.",',
}
for old, new in changes.items():
    assert source.count(old) == 1, old
    source = source.replace(old, new)
harness = (F / "b205_probe_word_reading-v2.kt").read_text("utf-8")
changes = {
    '            "Private-small+camera+hotel" to listOf(target, byWord.getValue("カメラ"), byWord.getValue("ホテル"))':
        '            "Private-small+猫+犬+山" to listOf(target, byWord.getValue("猫"), byWord.getValue("犬"), byWord.getValue("山")),\n'
        '            "Undersized-diagnostic+camera+hotel" to listOf(target, byWord.getValue("カメラ"), byWord.getValue("ホテル"))',
    '            var witness = ""':
        '            var witness = ""\n            val observedSizes = sortedSetOf<Int>()',
    '                check(options.size == 4 && options.map { it.word }.distinct().size == 4)':
        '                observedSizes += options.size\n'
        '                if (name.startsWith("Undersized-diagnostic")) check(options.size in 2..4)\n'
        '                else check(options.size == 4) { "$word in $name produced ${options.size} options" }\n'
        '                check(options.map { it.word }.distinct().size == options.size)',
    '            println(listOf("case", word, name, 64, hits, witness).joinToString("\\t"))':
        '            println(listOf("case", word, name, 64, hits, observedSizes.joinToString(","), witness).joinToString("\\t"))',
}
for old, new in changes.items():
    assert harness.count(old) == 1, old
    harness = harness.replace(old, new)
generated = F / "b205_probe_word_reading-v3.kt"
assert not generated.exists()
generated.write_text(harness, "utf-8", newline="\n")
effective = F / "b205-probe-word-reading-v3-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
