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
    val pairs = listOf("丞" to "佑",
        "丞" to "匡",
        "亮" to "叡",
        "佐" to "佑",
        "佐" to "匡",
        "佑" to "保",
        "佑" to "助",
        "佑" to "匡",
        "佑" to "守",
        "佑" to "扶",
        "佑" to "援",
        "佑" to "擁",
        "佑" to "支",
        "佑" to "救",
        "佑" to "衛",
        "佑" to "護",
        "佑" to "防",
        "佑" to "陪",
        "保" to "匡",
        "修" to "匡",
        "倖" to "吉",
        "倖" to "幸",
        "倖" to "恵",
        "倖" to "祉",
        "倖" to "祥",
        "倖" to "福",
        "倖" to "運",
        "倭" to "和",
        "倭" to "邦",
        "偲" to "念",
        "偲" to "思",
        "偲" to "恋",
        "偲" to "想",
        "偲" to "慕",
        "偲" to "憶",
        "偲" to "懐",
        "冴" to "叡",
        "助" to "匡",
        "匡" to "守",
        "匡" to "扶",
        "匡" to "援",
        "匡" to "擁",
        "匡" to "支",
        "匡" to "改",
        "匡" to "救",
        "匡" to "整",
        "匡" to "是",
        "匡" to "正",
        "匡" to "直",
        "匡" to "矯",
        "匡" to "衛",
        "匡" to "訂",
        "匡" to "護",
        "匡" to "防",
        "匡" to "陪",
        "匡" to "革",
        "叡" to "哲",
        "叡" to "帝",
        "叡" to "弁",
        "叡" to "御",
        "叡" to "敏",
        "叡" to "明",
        "叡" to "昭",
        "叡" to "朗",
        "叡" to "皇",
        "叡" to "眼",
        "叡" to "瞭",
        "叡" to "知",
        "叡" to "賢",
        "叡" to "鋭")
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
    check(failures == 0) { "Literal B204 meaning safeguards failed in $failures native draws" }
}
