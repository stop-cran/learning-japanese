import io.github.stopcran.kanji.core.content.FrontMatter
import io.github.stopcran.kanji.core.quiz.QuizBuilder
import io.github.stopcran.kanji.core.quiz.QuizCard
import kotlin.random.Random

fun main(args: Array<String>) {
    val cards = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        fun field() = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
        val result = List(stream.readInt()) {
            val id = field()
            val fields = checkNotNull(FrontMatter.parse(field())).fields
            fun list(key: String): List<String> {
                val value = fields[key] ?: return emptyList()
                check(value is List<*>)
                return value.map { check(it is String); it }
            }
            check(fields["kanji"] == id)
            QuizCard(id, fields["title"] as String, list("tags"),
                list("distractors"), list("quiz_exclusions"))
        }
        check(result.size == 2071 && result.distinctBy { it.kanji }.size == result.size)
        check(stream.read() == -1)
        result
    }.associateBy { it.kanji }
    val pair = listOf("敦", "崇")
    val neutral = listOf("卯", "鯉")
    var draws = 0
    var failures = 0
    for ((order, ids) in listOf(pair + neutral, (pair + neutral).reversed()).withIndex()) {
        val pool = ids.map(cards::getValue)
        for (target in pair + neutral.take(1)) {
            var collisions = 0
            var witness = ""
            repeat(64) { seed ->
                val options = QuizBuilder.options(cards.getValue(target), pool, Random(seed))
                val chosen = options.map { it.kanji }.toSet()
                check(target in chosen && options.map { it.title }.distinct().size == options.size)
                if (pair.all { it in chosen }) {
                    collisions++
                    if (witness.isEmpty()) witness = options.joinToString("|") { "${it.kanji}:${it.title}" }
                }
                draws++
            }
            failures += collisions
            println(listOf("pool", order, target, 64, collisions, witness).joinToString("\t"))
        }
    }
    println("result\tmeaning-review\t${cards.size}\t$draws\t$failures")
    check(failures == 0) { "The direct esteem pair still co-occurs." }
}
