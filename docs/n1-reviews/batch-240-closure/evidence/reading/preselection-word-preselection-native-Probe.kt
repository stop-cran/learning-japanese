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
    check(all.size == 5954)
    val byWord = all.associateBy { it.word }
    val candidates = listOf(WordCard("勺", "しゃく", "shaku (traditional volume unit)", "kango", listOf<String>("勺"), listOf<String>("kango", "noun"), null, emptyList(), emptyList(), null, emptyList()) to listOf<String>("しゃく", "せき"), WordCard("一勺", "いっしゃく", "one shaku (about 18 ml)", "kango", listOf<String>("一", "勺"), listOf<String>("kango", "noun"), null, emptyList(), emptyList(), null, emptyList()) to listOf<String>("いっしゃく", "いっせき"), WordCard("只今", "ただいま", "I'm home!; right now; just now", "kango", listOf<String>("只", "今"), listOf<String>("kango", "noun"), null, emptyList(), emptyList(), null, emptyList()) to listOf<String>("ただいま", "しこん"))
    var total = 0
    for ((target, protected) in candidates) {
        check(target.word !in byWord && protected.first() == target.reading)
        val deck = all + target
        val holders = all.filter { it.reading in protected - target.reading }
        val pools = listOf(
            "All" to deck, "All-reversed" to deck.reversed(),
            "Small+猫+犬+山" to listOf(target, byWord.getValue("猫"), byWord.getValue("犬"), byWord.getValue("山")),
            "Undersized+camera+hotel" to listOf(target, byWord.getValue("カメラ"), byWord.getValue("ホテル"))
        ) + holders.map { h -> "Small+holder+" + h.word to listOf(target, h, byWord.getValue("猫"), byWord.getValue("犬")) }
        for ((name, pool) in pools) {
            var hits = 0
            var witness = ""
            val seen = sortedSetOf<String>()
            repeat(64) { seed ->
                val options = WordQuizBuilder.options(target, pool, WordDirection.Reading, Random(seed))
                check(options.any { it.word == target.reading })
                if (options.any { it.word in protected && it.word != target.reading }) {
                    hits++
                    if (witness.isEmpty()) witness = "$seed:" + options.joinToString("|") { it.word }
                }
                seen += options.map { it.word }
            }
            total += hits
            println(listOf("reading", target.word, name, 64, hits, witness, seen.joinToString("|")).joinToString("\t"))
        }
    }
    println(listOf("result", total).joinToString("\t"))
}
