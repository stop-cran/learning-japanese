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
    check(all.size == 2055)
    val ids = setOf("尭", "峻", "嵩", "嶺", "巌")
    if (args[1] == "meaning") {
        val cards = all.map { it.meaning }
        val byId = cards.associateBy { it.kanji }
        val guards = linkedMapOf(
            "尭" to listOf("高", "喬", "崇", "嵩", "峻"),
            "峻" to listOf("高", "喬", "尭", "嵩", "険", "厳", "酷", "急", "巌"),
            "嵩" to listOf("高", "喬", "尭", "峻", "量", "増", "殖", "滋", "累", "積", "膨", "重", "隆"),
            "嶺" to listOf("峰", "頂", "岳", "峠", "山", "棟"),
            "巌" to listOf("岩", "石", "礁", "険", "峻")
        )
        val pairs = guards.flatMap { (a, others) -> others.map { b -> listOf(a, b).sorted() } }.distinct()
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
    val control = args.getOrNull(2) == "unsafe-control"
    val cards = all.map {
        if (control && it.reading.kanji == "嶺")
            it.reading.copy(distractors = listOf("根", "今", "目"))
        else it.reading
    }
    val byId = cards.associateBy { it.kanji }
    val starter = all.filter { "starter" in it.meaning.tags }.map { byId.getValue(it.reading.kanji) }
    val n1 = all.filter { c -> c.meaning.tags.any {
        it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5")
    } }.map { byId.getValue(it.reading.kanji) }
    check(starter.size == 118)
    val expected = linkedMapOf(
        "尭" to (listOf("ぎょう") to emptyList<String>()),
        "峻" to (listOf("しゅん") to emptyList<String>()),
        "嵩" to (emptyList<String>() to listOf("かさ")),
        "嶺" to (listOf("れい") to listOf("みね")),
        "巌" to (listOf("がん") to listOf("いわ"))
    )
    val extras = mapOf(
        "峻" to setOf("きびしい", "おおきい"),
        "嶺" to setOf("ね"),
        "巌" to setOf("がけ")
    )
    check(byId.getValue("嵩").askKun == listOf("かさ", "かさ.む"))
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
                val pools = listOf("N1" to n1, "All" to cards,
                    "Starter+target" to (starter + target).distinctBy { it.kanji }) +
                    holders.map { holder ->
                        "Starter+target+" + holder.kanji to (starter + target + holder).distinctBy { it.kanji }
                    }
                for ((label, pool) in pools) {
                    var hits = 0
                    var witness = ""
                    repeat(64) { seed ->
                        val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = key))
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
                    if (!control) check(!earlyForbidden)
                }
            }
        }
    }
    check(promptCount == 7)
    println(listOf("result", "reading", cards.size, starter.size, promptCount, cases, draws, failures).joinToString("\t"))
    check(failures == 0) { "Attested alternatives appeared as wrong options: $failures" }
}
