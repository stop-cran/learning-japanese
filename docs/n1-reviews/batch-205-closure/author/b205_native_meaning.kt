fun main(args: Array<String>) {
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        val cards = mutableListOf<QuizCard>()
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
            val id = field()
            val fields = checkNotNull(FrontMatter.parse(field())).fields
            fun list(key: String): List<String> {
                val value = fields[key] ?: return emptyList()
                check(value is List<*>)
                return value.map { check(it is String); it }
            }
            check(fields["kanji"] == id)
            cards += QuizCard(id, fields.getValue("title") as String,
                list("tags"), list("distractors"), list("quiz_exclusions"))
        }
        check(cards.distinctBy { it.kanji }.size == cards.size && stream.read() == -1)
        cards
    }
    val byId = all.associateBy { it.kanji }
    val pairs = listOf("与" to "叶",
        "也" to "哉",
        "佳" to "嘉",
        "協" to "叶",
        "叶" to "合",
        "叶" to "和",
        "叶" to "成",
        "叶" to "授",
        "叶" to "遂",
        "叶" to "達",
        "吉" to "嘉",
        "哉" to "嘆",
        "啄" to "突",
        "善" to "嘉",
        "喬" to "尊",
        "喬" to "崇",
        "喬" to "慢",
        "喬" to "誇",
        "喬" to "高",
        "嘉" to "幸",
        "嘉" to "慶",
        "嘉" to "祥",
        "嘉" to "福",
        "嘉" to "称",
        "嘉" to "良",
        "嘉" to "褒",
        "嘉" to "賛",
        "嘉" to "賞",
        "圭" to "玉")
    val neutral = listOf("土", "犬")
    var partialDraws = 0
    var fullDraws = 0
    var failures = 0
    for ((a, b) in pairs) {
        val ids = listOf(a, b) + neutral
        for ((order, poolIds) in listOf(ids, ids.reversed()).withIndex()) {
            val pool = poolIds.map(byId::getValue)
            for (target in listOf(a, b, "土")) {
                var hits = 0
                var witness = ""
                val seen = sortedSetOf<String>()
                repeat(64) { seed ->
                    val options = QuizBuilder.options(byId.getValue(target), pool, Random(seed))
                    val selected = options.map { it.kanji }.toSet()
                    check(target in selected && options.map { it.title }.distinct().size == options.size)
                    check(options.all { it.title == byId.getValue(it.kanji).title })
                    val expected = if (target == a || target == b) setOf(target, "土", "犬") else null
                    val safe = if (expected != null) selected == expected else
                        selected.size == 3 && neutral.all { it in selected } &&
                            listOf(a, b).count { it in selected } == 1
                    if (!safe) {
                        hits++
                        if (witness.isEmpty()) witness = "$seed:" + options.joinToString("|") { "${it.kanji}:${it.title}" }
                    }
                    seen += options.map { "${it.kanji}:${it.title}" }
                    partialDraws++
                }
                failures += hits
                println(listOf("partial", a, b, order, target, 64, hits, witness, seen.joinToString("|")).joinToString("\t"))
            }
        }
    }
    for (target in pairs.flatMap { listOf(it.first, it.second) }.distinct()) {
        for ((order, pool) in listOf(all, all.reversed()).withIndex()) {
            var hits = 0
            val seen = sortedSetOf<String>()
            repeat(64) { seed ->
                val options = QuizBuilder.options(byId.getValue(target), pool, Random(seed))
                val ids = options.map { it.kanji }.toSet()
                check(target in ids && options.size == 4 && options.map { it.title }.distinct().size == 4)
                if (pairs.any { (a, b) -> a in ids && b in ids }) hits++
                seen += options.map { "${it.kanji}:${it.title}" }
                fullDraws++
            }
            failures += hits
            println(listOf("full", target, order, 64, hits, seen.joinToString("|")).joinToString("\t"))
        }
    }
    println(listOf("result", all.size, pairs.size, partialDraws, fullDraws, failures).joinToString("\t"))
    check(failures == 0) { "Literal B205 meaning safeguards failed in $failures native draws" }
}
