import io.github.stopcran.kanji.core.reading.*
import io.github.stopcran.kanji.core.srs.Stacks
import kotlin.random.Random

fun main() {
    val tagged = generateSequence(::readlnOrNull).map { line ->
        val a = line.split('\t')
        fun list(i: Int) = a[i].split(',').filter(String::isNotEmpty)
        ReadingCard(a[0], list(1), list(2), list(3), list(4), list(5)) to list(6)
    }.toList()
    val cards = tagged.map { it.first }
    val index = cards.associateBy { it.kanji }
    check(cards.size == 2050 && index.size == cards.size)
    val target = index.getValue("嬉")
    val kind = ReadingKind.Kun
    val key = target.quizKeys(kind).single()
    val bad = "うつくしい"
    check(key == "うれしい" && target.distractors == listOf("女","子","母"))
    val excluded = KanjiReadingQuiz.excludedKeys(target)
    check(bad !in excluded)
    val holders = cards.filter { bad in it.ask(kind).map(ReadingKey::key) }
    check(holders.map { it.kanji } == listOf("美"))
    val protected = setOf("たわむれる","よろこぶ","あそぶ",bad,"うらし","うれし")
    val donors = target.distractors.map(index::getValue)
    val sets = donors.map { c -> c.ask(kind).map(ReadingKey::key).toSet() }
    check(sets.all { s -> s.isNotEmpty() && s.none { it.isEmpty() || it in excluded || it in protected } })
    val triples = sets[0].flatMap { a -> sets[1].flatMap { b -> sets[2].map { c -> listOf(a,b,c) } } }
    check(triples.all { it.toSet().size == 3 })
    println("donor-sets\t${donors.zip(sets).joinToString(";") { (c,s) -> c.kanji + "=" + s.sorted().joinToString(",") }}\t${triples.size} distinct-key triples")
    val stacks = Stacks.available(tagged.map { it.second }).associate { stack ->
        stack.id to tagged.filter { Stacks.includes(stack, it.second) }.map { it.first }
    }
    val own = stacks.filterValues { target in it }
    check(own.keys == setOf("jlpt-n1","all") && stacks.getValue("starter").size == 118)
    fun draw(t: ReadingCard, pool: List<ReadingCard>, seed: Int): List<String> {
        val q = checkNotNull(KanjiReadingQuiz.question(t,kind,pool,Random(seed),reading=key))
        val keys = q.options.map { it.key }
        check(q.correctKey == key && keys.distinct().size == 4 && key in keys)
        return keys
    }
    val starterWithHolder = (stacks.getValue("starter") + target + holders).distinct()
    for ((label,pool) in own + ("starter+嬉+美" to starterWithHolder)) {
        check(donors.all { it in pool } && holders.single() in pool)
        val got = (0 until 64).map { draw(target,pool,it) }
        check(got.all { q -> triples.any { it.toSet() == q.toSet() - key } })
        println("installed\t$label\t${pool.size}\t0/64\t${got.first().joinToString(",")}")
    }
    for (missing in target.distractors) {
        // Leave the entire real option pool in place. Only withhold one preferred slot from this control target.
        val control = target.copy(distractors=target.distractors - missing)
        val got = (0 until 128).map { draw(control,cards,it) }
        val first = got.indexOfFirst { bad in it }
        check(first >= 0)
        println("missing-preference\t$missing\t${cards.size}\t${got.count { bad in it }}/128\t$first\t${got[first].joinToString(",")}")
    }
}
