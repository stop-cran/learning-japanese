"""Replay the literal 伍 alternatives in full and bounded Starter pools."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b202_native_reading.py").read_text("utf-8")
source = source.replace("b202-native-reading", "b203-native-reading")
source = source.replace("布", "伍").replace("の", "い").replace('byId.getValue("之")', 'byId.getValue("伊")')
before = '''    val pools = listOf("N1" to n1, "All" to all, "Starter+伍" to (starter + target),
        "Starter+伍+之" to (starter + target + byId.getValue("伊")))
'''
after = '''    val onKind = ReadingKind.entries.first { it.name.equals("on", ignoreCase = true) }
    val holders = all.filter { card ->
        card.kanji != target.kanji && card.quizReadings(onKind).any { ReadingKey.key(it) == "い" }
    }
    check(holders.any { it.kanji == "伊" })
    val pools = listOf("N1" to n1, "All" to all, "Starter+伍" to (starter + target)) +
        holders.map { holder -> ("Starter+伍+" + holder.kanji) to
            (starter + target + holder).distinctBy { it.kanji } }
'''
assert source.count(before) == 1
source = source.replace(before, after)
source = source.replace('it.key == "い" && it.key != correct',
                        'it.key in setOf("い", "いつ") && it.key != correct')
source = source.replace('"neverWrongKey": "い", "source": "JMdict 2671670"',
                        '"neverWrongKeys": ["い", "いつ"], "source": "JMdict1268060 unrestricted alternate readings; conservative non-name inventory, not new teaching"')
source = source.replace("All shipped kanji parsed; five 伍 prompts in four pools, 64 Kotlin seeds each.",
                        "All shipped kanji parsed; one selected 伍 prompt in N1/All/Starter and each Starter-plus-one-イ-holder pool, 64 Kotlin seeds each.")
effective = F / "b203-native-reading-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
