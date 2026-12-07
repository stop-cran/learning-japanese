import io.github.stopcran.kanji.core.content.FrontMatter
import io.github.stopcran.kanji.core.quiz.*
import kotlin.random.Random

fun main(args: Array<String>) {
    check(args[1] == "meaning")
    val original = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        fun field() = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
        val cards = List(stream.readInt()) {
            val id = field()
            val metadata = checkNotNull(FrontMatter.parse(field())).fields
            fun list(key: String): List<String> {
                val value = metadata[key] ?: return emptyList()
                check(value is List<*>)
                return value.map { check(it is String); it }
            }
            check(metadata["kanji"] == id)
            QuizCard(id, metadata["title"] as String, list("tags"),
                list("distractors"), list("quiz_exclusions"))
        }
        check(stream.read() == -1 && cards.size == 2066)
        cards.associateBy { it.kanji }
    }
    val guards = listOf("衷", "允")
    check(guards.none { it in original.getValue("惇").quizExclusions })
    check(guards.none { "惇" in original.getValue(it).quizExclusions })
    val guarded = original + ("惇" to original.getValue("惇").copy(
        quizExclusions = original.getValue("惇").quizExclusions + guards))
    for ((stage, byId) in listOf("before" to original, "in-memory-guards" to guarded,
                               "reverted" to original)) {
        var draws = 0
        var pairOccurrences = 0
        var targetPairOccurrences = 0
        for (other in guards) {
            val pools = linkedMapOf(
                "neutral-fill" to listOf("惇", other, "土", "犬"),
                "new-target-curated" to listOf("惇", other, "享", "郭"),
                "retained-target-curated" to (listOf("惇", other) +
                    original.getValue(other).distractors.take(2))
            )
            for ((poolName, ids) in pools) {
                check(ids.size == 4 && ids.distinct().size == 4)
                for ((order, ordered) in listOf(ids, ids.reversed()).withIndex()) {
                    val pool = ordered.map(byId::getValue)
                    for (targetId in listOf("惇", other, ids[2])) {
                        val counts = mutableSetOf<Int>()
                        var both = 0
                        var witness = ""
                        repeat(64) { seed ->
                            val options = QuizBuilder.options(byId.getValue(targetId), pool, Random(seed))
                            val selected = options.map { it.kanji }.toSet()
                            check(targetId in selected)
                            check(options.all { it.title == byId.getValue(it.kanji).title })
                            check(options.map { it.title }.distinct().size == options.size)
                            counts += options.size
                            if ("惇" in selected && other in selected) both++
                            if (seed == 0) witness = options.joinToString("|") { "${it.kanji}:${it.title}" }
                            draws++
                        }
                        val protected = stage == "in-memory-guards"
                        check(both == if (protected) 0 else 64)
                        check(counts == setOf(if (protected) 3 else 4))
                        pairOccurrences += both
                        if (targetId == "惇" || targetId == other) targetPairOccurrences += both
                        println(listOf("case", stage, "惇", other, poolName, order, targetId,
                            64, both, counts.single(), witness).joinToString("\t"))
                    }
                }
            }
        }
        println(listOf("result", "meaning-guard", stage, draws, pairOccurrences,
            targetPairOccurrences).joinToString("\t"))
    }
}
