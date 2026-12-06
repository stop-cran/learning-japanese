fun main(args: Array<String>) {
    val tagged = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        val result = mutableListOf<Pair<ReadingCard, List<String>>>()
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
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
            result += ReadingCard(id, on, kun, list("quizOnyomi", on),
                list("quizKunyomi", kun), list("distractors")) to list("tags")
        }
        check(result.distinctBy { it.first.kanji }.size == result.size && stream.read() == -1)
        result
    }
    val control = args.getOrNull(1) == "unsafe-control"
    val newIds = setOf("奎", "嬉", "孟", "宏", "宥")
    val all = tagged.map { (card, _) ->
        if (control && card.kanji == "孟") card.copy(distractors = listOf("万", "学", "買")) else card
    }
    val byId = all.associateBy { it.kanji }
    val starter = tagged.filter { "starter" in it.second }.map { byId.getValue(it.first.kanji) }
    val n1 = tagged.filter { (_, tags) ->
        tags.any { it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5") }
    }.map { byId.getValue(it.first.kanji) }
    check(all.size == 2050 && all.count { it.kanji !in newIds } == 2045 && starter.size == 118)
    val on = ReadingKind.entries.first { it.name.equals("on", ignoreCase = true) }
    val kun = ReadingKind.entries.first { it.name.equals("kun", ignoreCase = true) }
    data class Case(val id: String, val kind: ReadingKind, val prompt: String, val extras: Set<String>)
    val cases = listOf(
        Case("奎", on, "けい", setOf("またぐら")),
        Case("嬉", kun, "うれしい", setOf("たわむれる", "よろこぶ", "あそぶ", "うつくしい")),
        Case("孟", on, "もう", setOf("まん", "はじめ", "としかさ")),
        Case("宏", on, "こう", setOf("ひろげる")),
        Case("宥", kun, "なだめる", setOf("すすめる", "たすける", "ゆるめる"))
    )
    var draws = 0
    var failures = 0
    var poolCases = 0
    for (case in cases) {
        val target = byId.getValue(case.id)
        check(target.quizKeys(case.kind) == listOf(case.prompt))
        val inactive = if (case.kind == on) kun else on
        check(target.quizReadings(inactive).isEmpty())
        val forbidden = (target.on + target.kun).map(ReadingKey::key).toSet() + case.extras
        val holders = all.filter { holder ->
            holder.kanji != case.id && holder.ask(case.kind).any {
                ReadingKey.key(it) in forbidden - case.prompt
            }
        }
        val pools = listOf("N1" to n1, "All" to all,
            "Starter+target" to (starter + target).distinctBy { it.kanji }) +
            holders.map { holder ->
                "Starter+target+" + holder.kanji to (starter + target + holder).distinctBy { it.kanji }
            }
        for ((label, pool) in pools) {
            var hits = 0
            var witness = ""
            repeat(64) { seed ->
                val q = checkNotNull(KanjiReadingQuiz.question(target, case.kind, pool,
                    Random(seed), reading = case.prompt))
                check(q.correctKey == case.prompt && q.options.size == 4)
                check(q.options.map { it.key }.distinct().size == 4)
                if (q.options.any { it.key in forbidden && it.key != case.prompt }) {
                    hits++
                    if (witness.isEmpty()) witness = "$seed:" + q.options.joinToString(",") { "${it.key}:${it.label}" }
                }
                draws++
            }
            failures += hits
            poolCases++
            println(listOf("case", label, target.kanji, case.kind.name, case.prompt, hits, witness).joinToString("\t"))
        }
        println(listOf("projection", case.id, case.kind.name, target.quizKeys(case.kind).joinToString(",")).joinToString("\t"))
    }
    println(listOf("result", all.size, starter.size, cases.size, poolCases, draws, failures).joinToString("\t"))
    check(failures == 0) { "Attested alternatives appeared as wrong options in $failures native draws" }
}
