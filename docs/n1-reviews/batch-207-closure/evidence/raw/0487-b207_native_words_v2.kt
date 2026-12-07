fun main(args: Array<String>) {
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
        fun fields(): List<String> = List(stream.readInt()) { field() }
        val result = List(stream.readInt()) {
            WordCard(field(), field(), field(), field().ifEmpty { null },
                fields(), fields(), stream.readInt().takeIf { it >= 0 },
                fields(), fields(), field().ifEmpty { null }, fields())
        }
        check(result.distinctBy { it.word }.size == result.size && stream.read() == -1)
        result
    }
    val byWord = all.associateBy { it.word }
    val expected = linkedMapOf(
        "尭尭" to ("ぎょうぎょう" to setOf("ぎょうぎょう")),
        "峻別" to ("しゅんべつ" to setOf("しゅんべつ")),
        "嵩" to ("かさ" to setOf("かさ")),
        "嵩む" to ("かさむ" to setOf("かさむ")),
        "分水嶺" to ("ぶんすいれい" to setOf("ぶんすいれい")),
        "巌壁" to ("がんぺき" to setOf("がんぺき")),
        "巌" to ("いわお" to setOf("いわお", "いわ")),
        "岩" to ("いわ" to setOf("いわ")),
        "峰" to ("みね" to setOf("みね", "ね"))
    )
    val newIds = setOf("尭尭", "峻別", "嵩", "嵩む", "分水嶺", "巌壁", "巌")
    check(all.size == 5819)
    if (args[1] == "reading") {
        var retainedPeakHits = 0
        var violations = 0
        var draws = 0
        var cases = 0
        for ((word, pair) in expected) {
            val target = byWord.getValue(word)
            check(target.reading == pair.first)
            val holders = all.filter {
                it.word != word && it.reading in pair.second - target.reading
            }
            val pools = listOf(
                "All" to all,
                "All-reversed" to all.reversed(),
                "Small+猫+犬+山" to listOf(target, byWord.getValue("猫"), byWord.getValue("犬"), byWord.getValue("山")),
                "Undersized+camera+hotel" to listOf(target, byWord.getValue("カメラ"), byWord.getValue("ホテル"))
            ) + holders.map { holder ->
                "Small+holder+" + holder.word to listOf(
                    target, holder, byWord.getValue("猫"), byWord.getValue("犬"))
            }
            for ((name, pool) in pools) {
                var hits = 0
                var witness = ""
                val sizes = sortedSetOf<Int>()
                val seen = sortedSetOf<String>()
                repeat(64) { seed ->
                    val options = WordQuizBuilder.options(target, pool, WordDirection.Reading, Random(seed))
                    sizes += options.size
                    if (name.startsWith("Undersized")) check(options.size in 1..4)
                    else check(options.size == 4) { "$word in $name produced ${options.size} options" }
                    check(options.map { it.word }.distinct().size == options.size)
                    check(options.any { it.word == target.reading })
                    check(options.all { it.word == it.label })
                    if (options.any { it.word in pair.second && it.word != target.reading }) {
                        hits++
                        if (witness.isEmpty()) witness = "$seed:" + options.joinToString("|") { "${it.word}:${it.label}" }
                    }
                    seen += options.map { it.word }
                    draws++
                }
                if (word == "峰") retainedPeakHits += hits else violations += hits
                cases++
                println(listOf("reading", word, name, 64, hits, sizes.joinToString(","),
                    witness, seen.joinToString("|")).joinToString("\t"))
            }
        }
        println(listOf("result", "reading", all.size, expected.size, cases, draws, violations, retainedPeakHits).joinToString("\t"))
        check(violations == 0) { "Attested alternatives offered as wrong reading options: $violations" }
        return
    }
    check(args[1] == "meaning")
    val pairs = listOf(/* LITERAL_PAIRS */)
    check(pairs.size == 24)
    val neutral = listOf("カメラ", "ホテル")
    val counterfactual = all.associate { card ->
        card.word to if (card.word in newIds) card.copy(quizExclusions = emptyList()) else card
    }
    var beforeDraws = 0
    var afterDraws = 0
    var fullDraws = 0
    var failures = 0
    val directions = listOf(WordDirection.JpToEn, WordDirection.EnToJp)
    fun labelsMatch(options: List<WordOption>, direction: WordDirection): Boolean = options.all { option ->
        val card = byWord.getValue(option.word)
        option.label == if (direction == WordDirection.JpToEn) card.title
            else if (card.word == card.reading) card.word else "${card.word} (${card.reading})"
    }
    for ((a, b) in pairs) {
        val ids = listOf(a, b) + neutral
        for ((order, poolIds) in listOf(ids, ids.reversed()).withIndex()) {
            val before = poolIds.map(counterfactual::getValue)
            val after = poolIds.map(byWord::getValue)
            for (target in listOf(a, b, neutral[0])) {
                for (direction in directions) {
                    var hits = 0
                    var witness = ""
                    val seen = sortedSetOf<String>()
                    repeat(64) { seed ->
                        val old = WordQuizBuilder.options(counterfactual.getValue(target), before, direction, Random(seed))
                        check(old.map { it.word }.toSet() == ids.toSet())
                        check(old.size == 4 && labelsMatch(old, direction))
                        beforeDraws++
                        val options = WordQuizBuilder.options(byWord.getValue(target), after, direction, Random(seed))
                        val selected = options.map { it.word }.toSet()
                        check(target in selected && options.size == selected.size && labelsMatch(options, direction))
                        val safe = if (target == a || target == b)
                            selected == setOf(target, *neutral.toTypedArray())
                        else selected.size == 3 && neutral.all { it in selected } &&
                            listOf(a, b).count { it in selected } == 1
                        if (!safe) {
                            hits++
                            if (witness.isEmpty()) witness = "$seed:" + options.joinToString("|") { "${it.word}:${it.label}" }
                        }
                        seen += options.map { "${it.word}:${it.label}" }
                        afterDraws++
                    }
                    failures += hits
                    println(listOf("partial", a, b, order, target, direction.name, 64, hits,
                        witness, seen.joinToString("|")).joinToString("\t"))
                }
            }
        }
    }
    val targets = (expected.keys + pairs.flatMap { listOf(it.first, it.second) }).toSet().sorted()
    for (target in targets) {
        for ((order, pool) in listOf(all, all.reversed()).withIndex()) {
            for (direction in directions) {
                var hits = 0
                val seen = sortedSetOf<String>()
                repeat(64) { seed ->
                    val options = WordQuizBuilder.options(byWord.getValue(target), pool, direction, Random(seed))
                    val selected = options.map { it.word }.toSet()
                    check(target in selected && selected.size == 4 && options.size == 4)
                    check(options.map { byWord.getValue(it.word).title }.distinct().size == 4)
                    check(labelsMatch(options, direction))
                    if (pairs.any { (a, b) -> a in selected && b in selected }) hits++
                    seen += options.map { "${it.word}:${it.label}" }
                    fullDraws++
                }
                failures += hits
                println(listOf("full", target, order, direction.name, 64, hits, seen.joinToString("|")).joinToString("\t"))
            }
        }
    }
    println(listOf("result", "meaning", all.size, pairs.size, targets.size,
        beforeDraws, afterDraws, fullDraws, failures).joinToString("\t"))
    check(failures == 0) { "Literal B207 word-meaning pairs appeared together: $failures" }
}
