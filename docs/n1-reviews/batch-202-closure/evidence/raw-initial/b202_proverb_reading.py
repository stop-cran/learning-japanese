"""Exercise the intended 亦 practice change through the retained native selector."""
from pathlib import Path

files = Path(__file__).parent
template = (files / "b202_native_reading.py").read_text("utf-8")
start = template.index("HARNESS = r'''")
parser_end = template.index('    val target = byId.getValue("布")', start)
end = template.index("\nlabel = sys.argv[1]", parser_end)
replacement = template[start:parser_end] + r"""
    val target = byId.getValue("亦")
    val starter = tagged.filter { "starter" in it.second }.map { it.first }
    val n1 = tagged.filter { (_, tags) -> tags.any { it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5") } }.map { it.first }
    val pools = listOf("N1" to n1, "All" to all, "Starter+亦" to (starter + target),
        "Curated" to listOf("亦", "赤", "交", "変").map(byId::getValue))
    var draws = 0
    var failures = 0
    for ((label, pool) in pools) for (kind in ReadingKind.entries) {
        var hits = 0
        var witness = ""
        repeat(64) { seed ->
            val q = KanjiReadingQuiz.question(target, kind, pool, Random(seed))
            val bad = when {
                kind == ReadingKind.On -> q != null
                q == null -> true
                else -> q.correctKey != "また" || q.options.size != 4 ||
                    q.options.map { it.key }.distinct().size != 4 ||
                    q.options.any { it.key in setOf("えき", "やく") && it.key != q.correctKey }
            }
            if (bad) {
                hits++
                witness = "$seed:" + (q?.let { it.correctKey + ":" +
                    it.options.joinToString(",") { option -> "${option.key}:${option.label}" } } ?: "null")
            }
            draws++
        }
        failures += hits
        println(listOf("case", label, kind.name, hits, witness).joinToString("\t"))
    }
    println(listOf("result", all.size, starter.size, pools.size, draws, failures).joinToString("\t"))
    check(failures == 0) { "Expected Kun/また questions and no On practice for the revised proverb support; $failures mismatches" }
}
'''
"""
script = template[:start] + replacement + template[end:]
script = script.replace('OUT = F / "b202-native-reading"', 'OUT = F / "b202-native-proverb-reading"')
script = script.replace(
    '"expectedCase": {"target": "布", "neverWrongKey": "の", "source": "JMdict 2671670"},',
    '"expectedCase": {"target": "亦", "askedKind": "Kun", "correctKey": "また", '
    '"disabledKind": "On", "neverWrongKeys": ["えき", "やく"], "source": "JMdict2850822 and frozen source row18"},'
)
script = script.replace(
    '"All shipped kanji parsed; five 布 prompts in four pools, 64 Kotlin seeds each.",',
    '"All shipped kanji parsed; both kinds of 亦 in four pools,64 Kotlin seeds each. On must return null; Kun must return four distinct choices with また correct.",'
)
script = script.replace(
    '"Not the full KanjiEntity/import/database/UI/Android device path; no arbitrary-pool or linguistic certification.",',
    '"A source-selection change, not a claim that the old ヤク reading was linguistically invalid. Not the full importer/queue/UI/device path or arbitrary-pool certification.",'
)
effective = files / "b202-proverb-reading-effective.py"
effective.write_text(script, "utf-8", newline="\n")
exec(compile(script, str(effective), "exec"))
