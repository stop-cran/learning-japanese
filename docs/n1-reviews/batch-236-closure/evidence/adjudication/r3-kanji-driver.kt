import io.github.stopcran.kanji.core.content.FrontMatter
import io.github.stopcran.kanji.core.reading.*
import io.github.stopcran.kanji.core.quiz.*
import kotlin.random.Random

fun main(args: Array<String>) {
    data class Card(val reading: ReadingCard, val meaning: QuizCard)
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        fun field() = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
        val cards = List(stream.readInt()) {
            val id = field()
            val m = checkNotNull(FrontMatter.parse(field())).fields
            fun list(name: String, fallback: List<String> = emptyList()): List<String> {
                val value = m[name] ?: return fallback
                check(value is List<*>)
                return value.map { check(it is String); it }
            }
            check(m["kanji"] == id)
            val on = list("onyomi")
            val kun = list("kunyomi")
            Card(ReadingCard(id, on, kun, list("quizOnyomi", on), list("quizKunyomi", kun),
                list("distractors")), QuizCard(id, m["title"] as String,
                list("tags"), list("distractors"), list("quiz_exclusions")))
        }
        check(cards.distinctBy { it.reading.kanji }.size == cards.size && stream.read() == -1)
        cards
    }
    check(all.size == 2180)
    val ids = setOf("阿", "霞", "靖", "鞠", "頌")
    if (args[1] == "meaning") {
        val cards = all.map { it.meaning }
        val byId = cards.associateBy { it.kanji }
        val guards = linkedMapOf("阿" to listOf("隅", "角", "曲", "屈"), "霞" to listOf("霧", "雰", "煙", "雲", "曇"), "靖" to listOf("安", "寧", "平", "泰", "穏", "鎮", "静", "凪"), "鞠" to listOf("毬", "球", "玉"), "頌" to listOf("賛", "褒", "称", "嘉", "彰"))
        val pairs = guards.flatMap { (a, others) -> others.map { b -> listOf(a, b).sorted() } }.distinct()
        check(pairs.size == 25)
        val neutral = listOf("土", "犬")
        var partial = 0
        var full = 0
        var failures = 0
        for ((a, b) in pairs) {
            val poolIds = listOf(a, b) + neutral
            for ((order, orderIds) in listOf(poolIds, poolIds.reversed()).withIndex()) {
                val pool = orderIds.map(byId::getValue)
                for (target in listOf(a, b, neutral[0])) {
                    var hits = 0
                    repeat(64) { seed ->
                        val choices = QuizBuilder.options(byId.getValue(target), pool, Random(seed))
                        val selected = choices.map { it.kanji }.toSet()
                        check(choices.all { it.title == byId.getValue(it.kanji).title })
                        check(choices.map { it.title }.distinct().size == choices.size)
                        val safe = if (target == a || target == b)
                            selected == setOf(target, *neutral.toTypedArray())
                        else selected.size == 3 && neutral.all { it in selected } &&
                            listOf(a, b).count { it in selected } == 1
                        if (!safe) hits++
                        partial++
                    }
                    failures += hits
                    println(listOf("partial", a, b, order, target, 64, hits).joinToString("\t"))
                }
            }
        }
        for (target in pairs.flatten().distinct()) {
            for ((order, pool) in listOf(cards, cards.reversed()).withIndex()) {
                var hits = 0
                repeat(64) { seed ->
                    val choices = QuizBuilder.options(byId.getValue(target), pool, Random(seed))
                    val selected = choices.map { it.kanji }.toSet()
                    check(target in selected && choices.size == 4 && selected.size == 4)
                    check(choices.map { it.title }.distinct().size == 4)
                    if (pairs.any { (a, b) -> a in selected && b in selected }) hits++
                    full++
                }
                failures += hits
                println(listOf("full", target, order, 64, hits).joinToString("\t"))
            }
        }
        println(listOf("result", "meaning", cards.size, pairs.size, partial, full, failures).joinToString("\t"))
        check(failures == 0)
        return
    }
    check(args[1] == "reading")
    val cards = all.map { it.reading }
    val byId = cards.associateBy { it.kanji }
    val starter = all.filter { "starter" in it.meaning.tags }.map { byId.getValue(it.reading.kanji) }
    val n1 = all.filter { c -> c.meaning.tags.any {
        it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5")
    } }.map { byId.getValue(it.reading.kanji) }
    val restricted = all.filter { "jlpt-n1" in it.meaning.tags }.map { it.reading }
    check(ids.all { id -> restricted.any { it.kanji == id } } && restricted.size < n1.size)
    println(listOf("pool-sizes", "N1-only", restricted.size, "N1-and-easier", n1.size, "All", cards.size, "Starter", starter.size).joinToString("\t"))
    check(starter.size == 118)
    val expected = linkedMapOf("阿" to (listOf<String>("あ") to listOf<String>()), "霞" to (listOf<String>() to listOf<String>("かすみ")), "靖" to (listOf<String>() to listOf<String>()), "鞠" to (listOf<String>() to listOf<String>()), "頌" to (listOf<String>("しょう") to listOf<String>()))
    val extras = mapOf("阿" to setOf<String>("あ", "あうん", "あしゅく", "あ・うん", "お", "おもねる", "きし", "きた", "くま", "こびる", "したがふ", "しなやか", "のき", "ひさし", "まがれるきし", "やのむね", "よる", "アウン", "クマ"), "霞" to setOf<String>("かすみ", "かすむ", "たなひく"), "靖" to setOf<String>("あきなふ", "うたがふ", "おどろく", "かまふ", "ことわる", "しづかに", "しづむ", "たつ", "つばびらかなり", "まさし", "やすい", "やすし", "やすんずる", "やはらかなり", "をさむ"), "鞠" to setOf<String>("おさなし", "かがむ", "かたし", "きはむ", "きびし", "けまり", "しらべる", "たかし", "たもつ", "つく", "つくす", "つぐ", "つつしむ", "とふ", "とぶらふ", "とりしらべる", "はぐくむ", "まり", "みつ", "やしなう", "やしなふ", "をさなし", "をしふ", "をす"), "頌" to setOf<String>("いわいうた", "うたふ", "かたち", "しょう", "しょうする", "じゅ", "たたえる", "ほむ", "ゆるやか"))
    for ((id, keys) in extras) {
        println(listOf("supplementary", id, keys.sorted().joinToString(",")).joinToString("\t"))
    }
    var cases = 0
    var draws = 0
    var failures = 0
    var promptCount = 0
    for (id in ids) {
        val target = byId.getValue(id)
        for (kind in ReadingKind.entries) {
            val keys = if (kind == ReadingKind.On) expected.getValue(id).first else expected.getValue(id).second
            check(target.quizKeys(kind) == keys)
            println(listOf("projection", id, kind.name, target.ask(kind).joinToString(","),
                keys.joinToString(",")).joinToString("\t"))
            for (key in keys) {
                promptCount++
                val forbidden = (target.on + target.kun).map(ReadingKey::key).toSet() + extras[id].orEmpty()
                val holders = cards.filter { c ->
                    c.kanji != id && c.ask(kind).any { ReadingKey.key(it) in forbidden - key }
                }
                val pools = listOf("N1-only" to restricted, "N1-and-easier" to n1, "All" to cards,
                    "Starter+target" to (starter + target).distinctBy { it.kanji }) +
                    holders.map { holder ->
                        "Starter+target+" + holder.kanji to (starter + target + holder).distinctBy { it.kanji }
                    }
                for ((label, pool) in pools) {
                    var hits = 0
                    var witness = ""
                    repeat(64) { seed ->
                        val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = key))
                        if (seed == 0 && label in setOf("N1-only", "N1-and-easier")) {
                            println(listOf("sample", id, kind.name, key, label, seed, q.options.joinToString("|") { "${it.key}:${it.label}" }).joinToString("\t"))
                        }
                        check(q.correctKey == key && q.options.size == 4)
                        check(q.options.map { it.key }.distinct().size == 4)
                        if (q.options.any { it.key in forbidden - key }) {
                            hits++
                            if (witness.isEmpty()) witness = "$seed:" + q.options.joinToString("|") { "${it.key}:${it.label}" }
                        }
                        draws++
                    }
                    failures += hits
                    cases++
                    println(listOf("reading", id, kind.name, key, label, 64, hits, witness).joinToString("\t"))
                }
                for ((label, pool) in listOf("All" to cards, "Starter" to starter)) {
                    val poolById = pool.associateBy { it.kanji }
                    val excluded = KanjiReadingQuiz.excludedKeys(target)
                    val sets = target.distractors.mapNotNull(poolById::get).map {
                        it.ask(kind).map(ReadingKey::key).filter(String::isNotEmpty)
                    }.filter { it.isNotEmpty() }
                    var choices = listOf(emptySet<String>())
                    for (set in sets) choices = choices.flatMap { prior -> set.map { prior + it } }
                    val minimum = choices.minOfOrNull { (it - excluded).size } ?: 0
                    val earlyForbidden = choices.any { (it - excluded).any { k -> k in forbidden - key } }
                    println(listOf("donor-bound", id, kind.name, key, label, sets.joinToString(";"),
                        minimum, earlyForbidden).joinToString("\t"))
                    check(!earlyForbidden)
                }
            }
        }
    }
    check(promptCount == 3)
    println(listOf("result", "reading", cards.size, starter.size, promptCount, cases, draws, failures).joinToString("\t"))
    check(failures == 0) { "Attested alternatives appeared as wrong options: $failures" }
}
