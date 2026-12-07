import kotlin.random.Random

fun main(args: Array<String>) {
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
        fun fields(): List<String> = List(stream.readInt()) { field() }
        List(stream.readInt()) {
            WordCard(field(), field(), field(), field().ifEmpty { null },
                fields(), fields(), stream.readInt().takeIf { it >= 0 },
                fields(), fields(), field().ifEmpty { null }, fields())
        }.also { check(stream.read() == -1) }
    }
    check(all.size == 5830)
    val byWord = all.associateBy { it.word }
    val target = byWord.getValue("弟")
    val donor = byWord.getValue("悌")
    check(target.reading == "おとうと" && donor.reading == "てい")
    val neutral = listOf("カメラ", "ホテル").map(byWord::getValue)
    val cases = listOf(
        Triple("full-current", target, all),
        Triple("full-without-donor", target, all.filterNot { it.word == donor.word }),
        Triple("partial-without-donor", target, listOf(target) + neutral),
        Triple("partial-with-donor", target, listOf(target, donor) + neutral),
        Triple("partial-reciprocal-meaning-exclusions",
            target.copy(quizExclusions = target.quizExclusions + donor.word),
            listOf(target.copy(quizExclusions = target.quizExclusions + donor.word),
                donor.copy(quizExclusions = donor.quizExclusions + target.word)) + neutral),
        Triple("partial-donor-removed-again", target, listOf(target) + neutral),
    )
    for ((name, question, pool) in cases) {
        var hits = 0
        var witness = ""
        val sizes = sortedSetOf<Int>()
        repeat(64) { seed ->
            val choices = WordQuizBuilder.options(question, pool, WordDirection.Reading, Random(seed))
            check(choices.map { it.word }.distinct().size == choices.size)
            check(choices.any { it.word == target.reading })
            sizes += choices.size
            if (choices.any { it.word == donor.reading }) {
                hits++
                if (witness.isEmpty()) witness = "$seed:" + choices.joinToString("|") { it.label }
            }
        }
        println(listOf("reading", name, pool.size, 64, hits, sizes.joinToString(","), witness).joinToString("\t"))
    }
}
