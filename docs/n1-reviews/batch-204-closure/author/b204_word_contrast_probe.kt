fun main(args: Array<String>) {
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        val result = mutableListOf<WordCard>()
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
            val id = field()
            val parsed = Parser.parseWord("words/$id.md", field())
            val entity = parsed.toEntity("b204-contrast-witness")
            check(entity.word == id && entity.tags.splitSep() == parsed.tags)
            result.add(entity.toCard())
        }
        check(result.distinctBy { it.word }.size == result.size && stream.read() == -1)
        result
    }
    val byWord = all.associateBy { it.word }
    val pairs = listOf("天佑" to "運", "天佑" to "幸運")
    var draws = 0
    var failures = 0
    for ((a, b) in pairs) {
        val expected = setOf(a, b, "カメラ", "ホテル")
        val pool = expected.map(byWord::getValue)
        for (target in listOf(a, b)) {
            for (direction in listOf(WordDirection.JpToEn, WordDirection.EnToJp)) {
                var hits = 0
                var witness = ""
                repeat(16) { seed ->
                    val options = WordQuizBuilder.options(byWord.getValue(target), pool, direction, Random(seed))
                    check(options.map { it.word }.distinct().size == options.size)
                    check(options.map { it.label }.distinct().size == options.size)
                    if (options.map { it.word }.toSet() != expected) hits++
                    if (witness.isEmpty()) witness = options.joinToString("|") { "${it.word}:${it.label}" }
                    draws++
                }
                failures += hits
                println(listOf("contrast", target, a, b, direction.name, 16, hits, witness).joinToString("\t"))
            }
        }
    }
    println(listOf("result", all.size, pairs.size, draws, failures).joinToString("\t"))
    check(failures == 0) { "Distinct divine-aid/luck answers were suppressed in $failures native draws" }
}
