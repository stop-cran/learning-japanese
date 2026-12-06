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
    val pairs = listOf("享" to "嬉",
        "伯" to "孟",
        "元" to "孟",
        "兄" to "孟",
        "先" to "孟",
        "免" to "宥",
        "初" to "孟",
        "博" to "宏",
        "和" to "宥",
        "喜" to "嬉",
        "壮" to "宏",
        "大" to "宏",
        "奎" to "星",
        "姉" to "孟",
        "始" to "孟",
        "娯" to "嬉",
        "嬉" to "幸",
        "嬉" to "快",
        "嬉" to "悦",
        "嬉" to "愉",
        "嬉" to "慶",
        "嬉" to "戯",
        "嬉" to "朗",
        "嬉" to "楽",
        "嬉" to "歓",
        "嬉" to "興",
        "嬉" to "遊",
        "孟" to "序",
        "孟" to "緒",
        "孟" to "長",
        "孟" to "頭",
        "安" to "宥",
        "宏" to "寛",
        "宏" to "展",
        "宏" to "巨",
        "宏" to "広",
        "宏" to "拡",
        "宏" to "泰",
        "宏" to "洪",
        "宏" to "膨",
        "宏" to "鴻",
        "宥" to "容",
        "宥" to "寂",
        "宥" to "寛",
        "宥" to "寧",
        "宥" to "平",
        "宥" to "慰",
        "宥" to "泰",
        "宥" to "甘",
        "宥" to "穏",
        "宥" to "緩",
        "宥" to "許",
        "宥" to "赦",
        "宥" to "鎮",
        "宥" to "閑",
        "宥" to "静")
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
    check(failures == 0) { "Literal B206 meaning safeguards failed in $failures native draws" }
}
