import kotlin.random.Random
enum class WordDirection { JpToEn, EnToJp, Reading, Type, Picture, WordToPicture }

data class WordCard(
    val word: String,
    val reading: String,
    val title: String,
    val type: String?,
    val kanji: List<String>,
    val tags: List<String> = emptyList(),
    val jlpt: Int? = null,
    val quizExclusions: List<String> = emptyList(),
    /** Curated wrong options (word IDs), used before the scored candidates. */
    val quizDistractors: List<String> = emptyList(),
    /** images/<name>.webp of the scene picture, or null. */
    val image: String? = null,
    /** Exact written-word IDs accepted only for this word's Type prompt. */
    val typingAlternatives: List<String> = emptyList(),
)


fun hasReadingToLearn(word: String, reading: String) =
    word != reading && word.codePoints().anyMatch(Character::isIdeographic)


data class WordOption(val word: String, val label: String)


object WordQuizBuilder {
    fun options(
        target: WordCard, all: List<WordCard>, direction: WordDirection, random: Random, count: Int = 4,
    ): List<WordOption> {
        if (direction == WordDirection.Reading) return ReadingOptions.build(target, all, random, count)
        return select(target, all, random, count).map { WordOption(it.word, label(it, direction)) }
    }

    internal fun select(
        target: WordCard, all: List<WordCard>, random: Random, count: Int = 4,
        acceptCandidate: (WordCard) -> Boolean = { true },
    ): List<WordCard> {
        val usedTitles = hashSetOf(target.title)
        val usedWords = hashSetOf(target.word)
        val chosen = ArrayList<WordCard>()
        fun excluded(a: WordCard, b: WordCard) = b.word in a.quizExclusions || a.word in b.quizExclusions
        fun tryAdd(c: WordCard) {
            if (chosen.size >= count - 1 || c.word in usedWords || c.title in usedTitles) return
            if (excluded(target, c) || chosen.any { excluded(it, c) }) return
            if (!acceptCandidate(c)) return
            usedTitles += c.title
            usedWords += c.word
            chosen += c
        }
        curatedDistractors(target, all, random, (count - 2).coerceAtLeast(0)).forEach(::tryAdd)
        all.filter { it.word != target.word }.shuffled(random).sortedByDescending { score(target, it) }.forEach(::tryAdd)
        return (chosen + target).shuffled(random)
    }

    private fun score(target: WordCard, c: WordCard) =
        2 * c.tags.count { it in target.tags } + (if (c.type != null && c.type == target.type) 1 else 0) +
            (if (c.kanji.any { it in target.kanji }) 1 else 0)

    /** Curated distractors come first, but at most [limit] of them so a slot is always left to the scored candidates and the options still vary. */
    private fun curatedDistractors(target: WordCard, all: List<WordCard>, random: Random, limit: Int): List<WordCard> {
        val byWord = all.associateBy { it.word }
        return target.quizDistractors.shuffled(random).mapNotNull { byWord[it] }
            .filter { it.word != target.word && it.word !in target.quizExclusions && target.word !in it.quizExclusions }
            .take(limit)
    }

    fun label(c: WordCard, direction: WordDirection): String = when (direction) {
        WordDirection.JpToEn -> c.title
        WordDirection.EnToJp, WordDirection.Type, WordDirection.Picture, WordDirection.WordToPicture ->
            if (c.word == c.reading) c.word else "${c.word} (${c.reading})"
        WordDirection.Reading -> c.reading
    }
}


object ReadingOptions {
    private val voicing = mapOf(
        'か' to "が", 'き' to "ぎ", 'く' to "ぐ", 'け' to "げ", 'こ' to "ご", 'さ' to "ざ", 'し' to "じ", 'す' to "ず", 'せ' to "ぜ", 'そ' to "ぞ",
        'た' to "だ", 'ち' to "じ", 'つ' to "ず", 'て' to "で", 'と' to "ど", 'は' to "ばぱ", 'ひ' to "びぴ", 'ふ' to "ぶぷ", 'へ' to "べぺ", 'ほ' to "ぼぽ",
        'が' to "か", 'ぎ' to "き", 'ぐ' to "く", 'げ' to "け", 'ご' to "こ", 'ざ' to "さ", 'じ' to "し", 'ず' to "す", 'ぜ' to "せ", 'ぞ' to "そ",
        'だ' to "た", 'で' to "て", 'ど' to "と", 'ば' to "は", 'び' to "ひ", 'ぶ' to "ふ", 'べ' to "へ", 'ぼ' to "ほ",
        'ぱ' to "は", 'ぴ' to "ひ", 'ぷ' to "ふ", 'ぺ' to "へ", 'ぽ' to "ほ",
    )
    private const val LONG_O = "おこそとのほもよろごぞどぼぽょ"
    private const val LONG_U = "ゅくすつぬふむゆるぐずぶぷ"
    private const val DOUBLING_NEXT = "かきくけこさしすせそたちつてとぱぴぷぺぽ"

    fun mutations(reading: String): List<String> {
        val out = linkedSetOf<String>()
        for (i in reading.indices) {
            val c = reading[i]
            voicing[c]?.forEach { out += reading.replaceRange(i, i + 1, it.toString()) }
            if (c == 'っ') out += reading.removeRange(i, i + 1)
            else if (i > 0 && i < reading.lastIndex && reading[i - 1] != 'っ' && c in DOUBLING_NEXT) out += reading.substring(0, i) + "っ" + reading.substring(i)
            if (c == 'う' && i > 0 && (reading[i - 1] in LONG_O || reading[i - 1] in LONG_U)) out += reading.removeRange(i, i + 1)
            else if (c in LONG_O && (i == reading.lastIndex || reading[i + 1] != 'う')) out += reading.substring(0, i + 1) + "う" + reading.substring(i + 1)
        }
        out.remove(reading)
        return out.filter { it.length >= 2 }
    }

    private fun closeness(target: WordCard, c: WordCard): Int {
        val d = kotlin.math.abs(c.reading.length - target.reading.length)
        return (if (c.kanji.any { it in target.kanji }) 3 else 0) +
            (if (d <= 1) 2 else 0) +
            (if (c.reading.last() == target.reading.last()) 1 else 0) +
            (if (c.reading.first() == target.reading.first()) 1 else 0)
    }

    fun build(target: WordCard, all: List<WordCard>, random: Random, count: Int = 4): List<WordOption> {
        val used = hashSetOf(target.reading)
        val chosen = ArrayList<String>()
        fun add(r: String) {
            if (chosen.size < count - 1 && used.add(r)) chosen += r
        }
        val generated = mutations(target.reading).shuffled(random)
        generated.take(2).forEach(::add)
        all.filter { it.word != target.word && hasReadingToLearn(it.word, it.reading) && it.reading.isNotEmpty() }
            .shuffled(random).sortedByDescending { closeness(target, it) }.forEach { add(it.reading) }
        generated.drop(2).forEach(::add)
        return (chosen + target.reading).map { WordOption(it, it) }.shuffled(random)
    }
}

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
        "忠恕" to ("ちゅうじょ" to setOf("ちゅうじょ")),
        "悌" to ("てい" to setOf("てい")),
        "惇厚" to ("とんこう" to setOf("とんこう")),
        "思惟" to ("しい" to setOf("しい", "しゆい")),
        "惣菜" to ("そうざい" to setOf("そうざい")),
        "慧眼" to ("けいがん" to setOf("けいがん", "えげん"))
    )
    val newIds = expected.keys
    check(all.size == 5830)
    if (args[1] == "reading") {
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
                violations += hits
                cases++
                println(listOf("reading", word, name, 64, hits, sizes.joinToString(","),
                    witness, seen.joinToString("|")).joinToString("\t"))
            }
        }
        println(listOf("result", "reading", all.size, expected.size, cases, draws, violations).joinToString("\t"))
        check(violations == 0) { "Attested alternatives offered as wrong reading options: $violations" }
        return
    }
    check(args[1] == "meaning")
    val pairs = listOf("おかず" to "惣菜",
        "亮察" to "忠恕",
        "仁" to "忠恕",
        "仁" to "悌",
        "仁" to "惇厚",
        "優しい" to "忠恕",
        "優しい" to "惇厚",
        "利口" to "慧眼",
        "反省" to "思惟",
        "叡知" to "慧眼",
        "孝行" to "悌",
        "尊敬" to "悌",
        "尊重" to "悌",
        "座禅" to "思惟",
        "忠実" to "忠恕",
        "忠恕" to "惇厚",
        "忠恕" to "衷心",
        "忠恕" to "親切",
        "忠恕" to "誠実",
        "思う" to "思惟",
        "思惟" to "思想",
        "思惟" to "検討",
        "思惟" to "発想",
        "思惟" to "禅",
        "思惟" to "考え",
        "思惟" to "考える",
        "思惟" to "考慮",
        "恭しい" to "悌",
        "悌" to "敬う",
        "悌" to "敬意",
        "悌" to "素直",
        "惇厚" to "正直",
        "惇厚" to "穏やか",
        "惇厚" to "素直",
        "惇厚" to "衷心",
        "惇厚" to "親切",
        "惇厚" to "誠実",
        "惣菜" to "料理",
        "慧眼" to "知恵",
        "慧眼" to "賢い",
        "慧眼" to "鋭い")
    check(pairs.size == 41)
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
    check(failures == 0) { "Literal B209 word-meaning pairs appeared together: $failures" }
}
