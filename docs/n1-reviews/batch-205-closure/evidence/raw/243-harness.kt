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
    val newIds = setOf("叶", "哉", "啄", "喬", "嘉", "圭")
    val baseline = tagged.map { it.first }.filter { it.kanji !in newIds }
    val oldNou = baseline.single { it.kanji == "納" }
    check(oldNou.askOn == listOf("ナッ") && oldNou.askKun == listOf("おさ.める"))
    val all = tagged.map { it.first }
    val currentNou = all.single { it.kanji == "納" }
    check(currentNou == oldNou)
    val byId = all.associateBy { it.kanji }
    val starter = tagged.filter { "starter" in it.second }.map { byId.getValue(it.first.kanji) }
    val n1 = tagged.filter { (_, tags) ->
        tags.any { it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5") }
    }.map { byId.getValue(it.first.kanji) }
    check(baseline.size == 2039 && all.size == 2045)
    val on = ReadingKind.entries.first { it.name.equals("on", ignoreCase = true) }
    val kun = ReadingKind.entries.first { it.name.equals("kun", ignoreCase = true) }
    data class Case(val id: String, val kind: ReadingKind, val prompt: String, val attested: Set<String>)
    val cases = listOf(
        Case("叶", kun, "かなえる", setOf("きょう", "かなえる", "かなう")),
        Case("哉", on, "さい", setOf("さい", "かな", "や", "か")),
        Case("啄", on, "たく", setOf("たく", "つく", "とく", "ついばむ", "つつく")),
        Case("喬", on, "きょう", setOf("きょう", "ぎょう", "たかい", "おごる")),
        Case("嘉", on, "か", setOf("か", "よみする", "よい")),
        Case("圭", on, "けい", setOf("けい", "け"))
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
    check(byId.getValue("叶").askKun == listOf("かな.える", "かな.う"))
    check(currentNou.quizKeys(on) == listOf("なっ"))
    check(currentNou.quizKeys(kun) == listOf("おさめる"))
    check(oldNou.quizKeys(on) == listOf("なっ"))
    val nouReadings = setOf("のう", "なっ", "な", "なん", "とう", "おさめる", "おさまる", "いれる")
    exercise("Baseline-All", oldNou, on, "なっ", nouReadings, baseline)
    exercise("Current-All", currentNou, on, "なっ", nouReadings, all)
    exercise("Current-Starter+納", currentNou, on, "なっ", nouReadings,
        (starter + currentNou).distinctBy { it.kanji })
    exercise("Baseline-All", oldNou, kun, "おさめる", nouReadings, baseline)
    exercise("Current-All", currentNou, kun, "おさめる", nouReadings, all)
    exercise("Current-Starter+納", currentNou, kun, "おさめる", nouReadings,
        (starter + currentNou).distinctBy { it.kanji })
    println(listOf("projection", "叶", 2, byId.getValue("叶").quizKeys(kun).joinToString(",")).joinToString("\t"))
    println(listOf("projection", "納", oldNou.quizKeys(on).joinToString(","), currentNou.quizKeys(on).joinToString(",")).joinToString("\t"))
    println(listOf("result", all.size, starter.size, cases.size, poolCases, draws, failures).joinToString("\t"))
    check(failures == 0) { "Attested alternatives appeared as wrong options in $failures native draws" }
}
