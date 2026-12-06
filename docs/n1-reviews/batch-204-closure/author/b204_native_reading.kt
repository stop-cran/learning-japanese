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
    val all = tagged.map { it.first }
    val byId = all.associateBy { it.kanji }
    val starter = tagged.filter { "starter" in it.second }.map { it.first }
    val n1 = tagged.filter { (_, tags) ->
        tags.any { it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5") }
    }.map { it.first }
    val on = ReadingKind.entries.first { it.name.equals("on", ignoreCase = true) }
    val kun = ReadingKind.entries.first { it.name.equals("kun", ignoreCase = true) }
    data class Case(val id: String, val kind: ReadingKind, val prompt: String, val attested: Set<String>)
    val cases = listOf(
        Case("佑", on, "ゆう", setOf("ゆう", "う", "たすける", "たすけ")),
        Case("倖", on, "こう", setOf("こう", "しあわせ", "さいわい", "へつらう")),
        Case("倭", on, "わ", setOf("わ", "い", "やまと", "したがう")),
        Case("偲", kun, "しのぶ", setOf("さい", "し", "しのぶ")),
        Case("匡", on, "きょう", setOf("きょう", "おう", "すくう", "ただす")),
        Case("叡", on, "えい", setOf("えい", "あきらか", "かしこい"))
    )
    var draws = 0
    var failures = 0
    var poolCases = 0
    fun exercise(label: String, target: ReadingCard, kind: ReadingKind, correct: String,
                 forbidden: Set<String>, pool: List<ReadingCard>) {
        var hits = 0
        var witness = ""
        repeat(64) { seed ->
            val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = correct))
            check(q.correctKey == correct && q.options.size == 4)
            check(q.options.map { it.key }.distinct().size == 4)
            if (q.options.any { it.key in forbidden && it.key != correct }) {
                hits++
                if (witness.isEmpty()) witness = "$seed:" + q.options.joinToString(",") { "${it.key}:${it.label}" }
            }
            draws++
        }
        failures += hits
        poolCases++
        println(listOf("case", label, target.kanji, kind.name, correct, hits, witness).joinToString("\t"))
    }
    for (case in cases) {
        val target = byId.getValue(case.id)
        check(target.quizReadings(case.kind).map(ReadingKey::key) == listOf(case.prompt))
        val inactive = if (case.kind == on) kun else on
        check(target.quizReadings(inactive).isEmpty())
        val holders = all.filter { holder ->
            holder.kanji != case.id && holder.quizReadings(case.kind).any {
                ReadingKey.key(it) in case.attested - case.prompt
            }
        }
        val pools = listOf("N1" to n1, "All" to all,
            "Starter+target" to (starter + target).distinctBy { it.kanji }) +
            holders.map { holder ->
                "Starter+target+" + holder.kanji to (starter + target + holder).distinctBy { it.kanji }
            }
        for ((label, pool) in pools) exercise(label, target, case.kind, case.prompt, case.attested, pool)
    }
    val added = cases.map { byId.getValue(it.id) }
    val baseline = all.filter { card -> cases.none { it.id == card.kanji } }
    check("只" !in byId)
    for ((id, prompt) in listOf("但" to "ただし", "徒" to "いたずら", "徒" to "あだ")) {
        val target = byId.getValue(id)
        check(prompt in target.quizReadings(kun).map(ReadingKey::key))
        for ((label, pool) in listOf(
            "Baseline-All" to baseline, "Current-All" to all,
            "Baseline-Starter+target" to (starter + target).distinctBy { it.kanji },
            "Current-Starter+target+six" to (starter + target + added).distinctBy { it.kanji }
        )) exercise(label, target, kun, prompt, setOf("ただ"), pool)
    }
    println(listOf("result", all.size, starter.size, cases.size, poolCases, draws, failures).joinToString("\t"))
    check(failures == 0) { "Attested alternatives appeared as wrong options in $failures native draws" }
}
