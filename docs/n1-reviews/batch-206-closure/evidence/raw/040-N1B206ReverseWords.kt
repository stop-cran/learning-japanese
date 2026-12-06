import io.github.stopcran.kanji.core.words.*
import kotlin.math.abs
import kotlin.random.Random

private fun closeness(t: WordCard, x: WordCard): Int =
    (if (x.kanji.any(t.kanji::contains)) 3 else 0) + (if (abs(t.reading.length - x.reading.length) <= 1) 2 else 0) +
    (if (t.reading.first() == x.reading.first()) 1 else 0) + (if (t.reading.last() == x.reading.last()) 1 else 0)

fun main() {
    val levels = mutableMapOf<String, Int?>()
    val addedLevels = mutableMapOf<String, Int?>()
    val public = mutableListOf<WordCard>()
    val added = mutableListOf<WordCard>()
    generateSequence(::readlnOrNull).forEach {
        val f = it.split('\t')
        when (f[0]) {
            "L", "N" -> (if (f[0] == "L") levels else addedLevels)[f[1]] = f[2].toIntOrNull()
            "W", "C" -> (if (f[0] == "W") public else added) += WordCard(
                f[1], f[2], "", null, f[3].split(',').filter(String::isNotEmpty), f[4].split(',').filter(String::isNotEmpty), f[5].toIntOrNull())
            else -> error("unknown record")
        }
    }
    check(levels.size == 2045 && addedLevels.size == 5 && public.size == 5808 && added.size == 4)
    val known = listOf("兄", "形", "桂", "頃")
    val offered = WordStacks.offered(true, WordStacks.onomatopoeiaCount(public.map { it.tags }))
    check(offered == listOf(WordStacks.n5, WordStacks.n4, WordStacks.all, WordStacks.onomatopoeia))
    val all = (public + added).sortedBy { it.word }
    for (stack in offered) {
        fun stackPool(cards: List<WordCard>, table: Map<String, Int?>) = cards.filter {
            stack.matches(wordLevel(it.kanji, table, it.jlpt), it.tags) && hasReadingToLearn(it.word, it.reading)
        }
        val before = stackPool(public.sortedBy { it.word }, levels)
        val after = stackPool(all, levels + addedLevels)
        if (stack != WordStacks.all) check(before == after)
        println("stack\t${stack.id}\t${before.size}\t${after.size}\t${after.filter { it !in before }.joinToString(",") { it.word }}")
        if (stack != WordStacks.all) continue
        for (name in known) {
            val t = before.single { it.word == name }
            val generators = ReadingOptions.mutations(t.reading)
            val first = minOf(2, generators.size)
            val slots = 3 - first
            for ((stage, pool) in listOf("before" to before, "after" to after, "sparse-control" to listOf(t, added.single { it.word == "奎" }))) {
                val best = pool.filter { it.word != t.word && it.reading != t.reading }
                    .groupBy { it.reading }.mapValues { (_, v) -> v.maxOf { closeness(t, it) } }
                val score = best.getValue("けい")
                val higher = best.filterValues { it > score }.keys
                val minHigher = higher.size - minOf(first, higher.count(generators::contains))
                var hits = 0
                repeat(128) { seed ->
                    val keys = WordQuizBuilder.options(t, pool, WordDirection.Reading, Random(seed)).map { it.word }
                    check(keys.distinct().size == keys.size && t.reading in keys)
                    if ("けい" in keys) hits++
                }
                check("けい" !in generators)
                if (stage == "sparse-control") check(hits == 128) else if (minHigher >= slots) check(hits == 0)
                println(listOf("case", name, t.reading, stage, score, minHigher, slots, hits).joinToString("\t"))
            }
        }
    }
}
