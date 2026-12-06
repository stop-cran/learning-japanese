fun main(args: Array<String>) {
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
        fun fields(): List<String> = List(stream.readInt()) { field() }
        val result = List(stream.readInt()) {
            WordCard(field(), field(), field(), field().ifEmpty { null },
                fields(), fields(), stream.readInt().takeIf { it >= 0 },
                fields(), fields(), field().ifEmpty { null })
        }
        check(result.distinctBy { it.word }.size == result.size && stream.read() == -1)
        result
    }
    val byWord = all.associateBy { it.word }
    val expected = linkedMapOf(
        "叶える" to ("かなえる" to setOf("かなえる")),
        "叶う" to ("かなう" to setOf("かなう")),
        "快哉" to ("かいさい" to setOf("かいさい")),
        "啄木" to ("たくぼく" to setOf("たくぼく")),
        "喬木" to ("きょうぼく" to setOf("きょうぼく", "たかぎ")),
        "嘉納" to ("かのう" to setOf("かのう")),
        "圭角" to ("けいかく" to setOf("けいかく"))
    )
    check(all.size == 5808)
    var violations = 0
    var draws = 0
    var pools = 0
    for ((word, pair) in expected) {
        val target = byWord.getValue(word)
        check(target.reading == pair.first)
        println(listOf("mutations", word, target.reading,
            ReadingOptions.mutations(target.reading).joinToString(",")).joinToString("\t"))
        for ((name, pool) in listOf(
            "All+seven-private" to all,
            "Private-small+camera+hotel" to listOf(target, byWord.getValue("カメラ"), byWord.getValue("ホテル"))
        )) {
            var hits = 0
            var witness = ""
            repeat(64) { seed ->
                val options = ReadingOptions.build(target, pool, Random(seed))
                check(options.size == 4 && options.map { it.word }.distinct().size == 4)
                check(options.any { it.word == target.reading })
                if (options.any { it.word in pair.second && it.word != target.reading }) {
                    hits++
                    if (witness.isEmpty()) witness = "$seed:" + options.joinToString(",") { "${it.word}:${it.label}" }
                }
                draws++
            }
            violations += hits
            pools++
            println(listOf("case", word, name, 64, hits, witness).joinToString("\t"))
        }
    }
    println(listOf("result", all.size, expected.size, pools, draws, violations).joinToString("\t"))
    check(violations == 0) { "Attested alternatives offered as wrong-option keys: $violations" }
}
