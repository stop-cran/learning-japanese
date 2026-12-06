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
    check(all.size == 5812)
    check(!hasReadingToLearn(byWord.getValue("うれしい").word, byWord.getValue("うれしい").reading))
    val expected = linkedMapOf(
        "奎" to ("けい" to setOf("けい")),
        "孟子" to ("もうし" to setOf("もうし", "もうじ")),
        "宏壮" to ("こうそう" to setOf("こうそう")),
        "宥める" to ("なだめる" to setOf("なだめる"))
    )
    var violations = 0
    var draws = 0
    var pools = 0
    for ((word, pair) in expected) {
        val target = byWord.getValue(word)
        check(target.reading == pair.first)
        println(listOf("mutations", word, target.reading,
            ReadingOptions.mutations(target.reading).joinToString(",")).joinToString("\t"))
        for ((name, pool) in listOf(
            "All+four-private" to all,
            "Small+猫+犬+山" to listOf(target, byWord.getValue("猫"), byWord.getValue("犬"), byWord.getValue("山")),
            "Undersized-diagnostic+camera+hotel" to listOf(target, byWord.getValue("カメラ"), byWord.getValue("ホテル"))
        )) {
            var hits = 0
            var witness = ""
            val observedSizes = sortedSetOf<Int>()
            repeat(64) { seed ->
                val options = ReadingOptions.build(target, pool, Random(seed))
                observedSizes += options.size
                if (name.startsWith("Undersized-diagnostic")) check(options.size in 2..4)
                else check(options.size == 4) { "$word in $name produced ${options.size} options" }
                check(options.map { it.word }.distinct().size == options.size)
                check(options.any { it.word == target.reading })
                if (options.any { it.word in pair.second && it.word != target.reading }) {
                    hits++
                    if (witness.isEmpty()) witness = "$seed:" + options.joinToString(",") { "${it.word}:${it.label}" }
                }
                draws++
            }
            violations += hits
            pools++
            println(listOf("case", word, name, 64, hits, observedSizes.joinToString(","), witness).joinToString("\t"))
        }
    }
    println(listOf("result", all.size, expected.size, pools, draws, violations).joinToString("\t"))
    check(violations == 0) { "Attested alternatives offered as wrong-option keys: $violations" }
}
