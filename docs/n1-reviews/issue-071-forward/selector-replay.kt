import kotlin.random.Random
enum class StudyMode { KanjiOn, KanjiKun }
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
)

fun hasReadingToLearn(word: String, reading: String) =
    word != reading && word.codePoints().anyMatch(Character::isIdeographic)

data class WordOption(val word: String, val label: String)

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
enum class ReadingKind(val mode: StudyMode, val label: String) {
    On(StudyMode.KanjiOn, "on'yomi"),
    Kun(StudyMode.KanjiKun, "kun'yomi"),
}

/** Readings as written on a card (`イチ`, `ひと.つ`, `ひと-`) in three forms: raw, match key and display. */
object ReadingKey {
    private fun foldChar(c: Char) = if (c in '\u30A1'..'\u30F6') (c.code - 0x60).toChar() else c
    private fun unfoldChar(c: Char) = if (c in '\u3041'..'\u3096') (c.code + 0x60).toChar() else c

    fun fold(s: String) = String(CharArray(s.length) { foldChar(s[it]) })

    /** Kana-folded, with the okurigana dot and attachment dashes removed: used only to compare and de-duplicate. */
    fun key(raw: String) = fold(raw).filter { it != '.' && it != '-' && it != '・' && !it.isWhitespace() }

    /** The kana stem before the okurigana dot (`い.きる` and `い.かす` share `い`): variants of one stem are one reading to learn. */
    fun stem(raw: String) = key(raw.substringBefore('.'))

    /** On'yomi in katakana, kun'yomi in hiragana; the dot goes away and a dash (prefix or suffix form) stays. */
    fun display(raw: String, kind: ReadingKind): String {
        val plain = raw.replace(".", "").trim()
        return if (kind == ReadingKind.On) String(CharArray(plain.length) { unfoldChar(plain[it]) }) else fold(plain)
    }
}

/** Identity of one reading card inside the per-kind state maps: the kanji plus the reading's match key. */
object ReadingId {
    private const val SEP = '\u001F'
    fun of(kanji: String, key: String) = "$kanji$SEP$key"
    fun kanji(id: String) = id.substringBefore(SEP)
    fun key(id: String) = id.substringAfter(SEP, "")
}

/** [on] and [kun] are all the card's readings (used to rule out wrong options); [askOn]/[askKun] are the ones worth asking. */
data class ReadingCard(
    val kanji: String,
    val on: List<String>,
    val kun: List<String>,
    val askOn: List<String> = on,
    val askKun: List<String> = kun,
    val distractors: List<String> = emptyList(),
) {
    fun ask(kind: ReadingKind) = if (kind == ReadingKind.On) askOn else askKun

    /** The readings that become cards: the first [MAX_PER_KIND] distinct stems as listed, in order. */
    fun quizReadings(kind: ReadingKind): List<String> =
        ask(kind).filter { ReadingKey.key(it).isNotEmpty() }.distinctBy { ReadingKey.stem(it) }.distinctBy { ReadingKey.key(it) }.take(MAX_PER_KIND)

    fun quizKeys(kind: ReadingKind): List<String> = quizReadings(kind).map { ReadingKey.key(it) }

    companion object {
        const val MAX_PER_KIND = 3
    }
}

data class ReadingOption(val key: String, val label: String)

/** [correctKey] is the key of the one option that is valid for the target and kind. */
data class ReadingQuestion(val kind: ReadingKind, val options: List<ReadingOption>, val correctKey: String)

/**
 * Options for "pick the on'yomi / kun'yomi of this kanji". Exactly one option is valid: the correct one is a reading of the
 * asked kind of the target, and no other option may be a reading of the target in either kind, or a voicing / long-vowel /
 * small-っ variant of one (rendaku makes those plausible in real words). Options are distinct by key. Fewer than `count`
 * options are returned when too few safe candidates exist, and null when fewer than two.
 */
object KanjiReadingQuiz {
    fun excludedKeys(target: ReadingCard): Set<String> {
        val out = HashSet<String>()
        for (r in target.on + target.kun) {
            val k = ReadingKey.key(r)
            out += k
            out += ReadingOptions.mutations(k)
        }
        return out
    }

    /** [reading] is the match key of the card's reading; when null (or unknown) a random reading of the kind is asked. */
    fun question(target: ReadingCard, kind: ReadingKind, all: List<ReadingCard>, random: Random, count: Int = 4, reading: String? = null): ReadingQuestion? {
        val correctRaw = reading?.let { r -> target.ask(kind).firstOrNull { ReadingKey.key(it) == r } } ?: target.ask(kind).randomOrNull(random) ?: return null
        val correctKey = ReadingKey.key(correctRaw)
        if (correctKey.isEmpty()) return null
        val excluded = excludedKeys(target)
        val used = hashSetOf(correctKey)
        val chosen = ArrayList<ReadingOption>()
        fun add(raw: String) {
            val k = ReadingKey.key(raw)
            if (chosen.size < count - 1 && k.isNotEmpty() && k !in excluded && used.add(k)) chosen += ReadingOption(k, ReadingKey.display(raw, kind))
        }
        fun closeness(raw: String): Int {
            val k = ReadingKey.key(raw)
            return (if (kotlin.math.abs(k.length - correctKey.length) <= 1) 2 else 0) +
                (if (k.last() == correctKey.last()) 1 else 0) + (if (k.first() == correctKey.first()) 1 else 0)
        }
        fun usable(c: ReadingCard) = c.ask(kind).filter { ReadingKey.key(it).isNotEmpty() }
        val byKanji = all.associateBy { it.kanji }
        val others = all.filter { it.kanji != target.kanji && usable(it).isNotEmpty() }
        target.distractors.mapNotNull { byKanji[it] }.filter { it.kanji != target.kanji }.forEach { c -> usable(c).randomOrNull(random)?.let(::add) }
        others.shuffled(random).mapNotNull { c -> usable(c).maxByOrNull { closeness(it) } }.sortedByDescending { closeness(it) }.forEach(::add)
        others.shuffled(random).forEach { c -> usable(c).forEach(::add) }
        if (chosen.isEmpty()) return null
        val options = (chosen + ReadingOption(correctKey, ReadingKey.display(correctRaw, kind))).shuffled(random)
        return ReadingQuestion(kind, options, correctKey)
    }
}



fun main(args: Array<String>) {
    val cards = mutableListOf<ReadingCard>()
    val tags = mutableMapOf<String, List<String>>()
    for (line in java.io.File(args[0]).readLines(Charsets.UTF_8)) {
        val f = line.split('\t', limit=7)
        fun col(i: Int) = f[i].split('\u001f').filter { it.isNotEmpty() }
        cards += ReadingCard(f[0], col(1), col(2), col(3), col(4), col(5))
        tags[f[0]] = col(6)
    }
    val gu = cards.single { it.kanji == "虞" }
    val before = gu.copy(askOn=emptyList())
    require(before.quizKeys(ReadingKind.On).isEmpty())
    require(gu.quizKeys(ReadingKind.On) == listOf("ぐ"))
    require(before.quizKeys(ReadingKind.Kun) == gu.quizKeys(ReadingKind.Kun))
    val pools = mapOf(
        "All" to cards,
        "N1" to cards.filter { c -> tags.getValue(c.kanji).any { it in (1..5).map { n -> "jlpt-n$n" } } },
        "Starter+target" to cards.filter { "starter" in tags.getValue(it.kanji) || it.kanji == "虞" }
    )
    for ((name, pool) in pools) {
        val oldPool = pool.map { if(it.kanji == "虞") before else it }
        val observed = sortedSetOf<String>()
        for (seed in 0 until 512) {
            require(KanjiReadingQuiz.question(before, ReadingKind.On, oldPool, Random(seed)) == null)
            val q = checkNotNull(KanjiReadingQuiz.question(gu, ReadingKind.On, pool, Random(seed), reading="ぐ"))
            require(q.correctKey == "ぐ" && q.options.size == 4 && q.options.map { it.key }.distinct().size == 4)
            require(q.options.count { it.key == "ぐ" } == 1)
            observed += q.options.map { it.label }
            require(KanjiReadingQuiz.question(before, ReadingKind.Kun, oldPool, Random(seed), reading="おそれ") ==
                KanjiReadingQuiz.question(gu, ReadingKind.Kun, pool, Random(seed), reading="おそれ"))
        }
        println("kanji\t$name\t${pool.size}\t512\t${observed.joinToString("/")}\tkun-identical")
    }
    val words = java.io.File(args[1]).readLines(Charsets.UTF_8).map { line ->
        val f = line.split('\t', limit=8)
        fun col(i: Int) = f[i].split('\u001f').filter { it.isNotEmpty() }
        WordCard(f[0], f[1], f[2], f[3].ifEmpty { null }, col(4), col(5),
            quizExclusions=col(6), quizDistractors=col(7))
    }
    val byId = words.associateBy { it.word }
    val target = byId.getValue("虞美人草")
    val readingKeys = sortedSetOf<String>()
    for (seed in 0 until 512) {
        val q = ReadingOptions.build(target, words, Random(seed))
        require(q.size == 4 && q.map { it.word }.distinct().size == 4)
        require(q.count { it.word == "ぐびじんそう" } == 1)
        require(q.none { it.word == "グビジンソウ" })
        readingKeys += q.map { it.word }
    }
    println("word-reading\t${words.size}\t512\t${readingKeys.joinToString("/")}")
    val directions = listOf(WordDirection.JpToEn, WordDirection.EnToJp)
    fun excluded(a: WordCard, b: WordCard) = b.word in a.quizExclusions || a.word in b.quizExclusions
    for (t in listOf(target) + target.quizExclusions.map { byId.getValue(it) }) {
        for (direction in directions) {
            val observed = sortedSetOf<String>()
            for (seed in 0 until 128) {
                val q = WordQuizBuilder.options(t, words, direction, Random(seed))
                require(q.size == 4 && q.map { it.word }.distinct().size == 4 && q.any { it.word == t.word })
                for (a in q) for (b in q) if(a.word != b.word) require(!excluded(byId.getValue(a.word), byId.getValue(b.word)))
                observed += q.map { "${it.word}=${it.label}" }
            }
            println("meaning\t${t.word}\t${direction.name}\t128\t${observed.joinToString("/")}")
        }
    }
    for (id in target.quizExclusions) {
        val other = byId.getValue(id)
        val neutral = byId.getValue("駅")
        val pool = listOf(target, other, neutral, byId.getValue("机"))
        for (t in listOf(target, other, neutral)) for (direction in directions) {
            for (seed in 0 until 64) {
                val q = WordQuizBuilder.options(t, pool, direction, Random(seed))
                require(q.size == 3 && q.any { it.word == t.word })
                require(!(q.any { it.word == target.word } && q.any { it.word == other.word }))
            }
        }
        println("partial-pair\t${target.word}\t$id\t384\tboth-targets-and-neutral")
    }
    for (line in java.io.File(args[2]).readLines(Charsets.UTF_8)) {
        val id = line
        val t = cards.single { it.kanji == id }
        val seen = sortedSetOf<String>()
        for ((poolName, pool0) in pools) {
            val pool = (pool0 + t).distinctBy { it.kanji }
            val oldPool = pool.map { if (it.kanji == "虞") before else it }
            for (key in t.quizKeys(ReadingKind.On)) for(seed in 0 until 128) {
                val oldQ = KanjiReadingQuiz.question(t, ReadingKind.On, oldPool, Random(seed), reading=key)
                val newQ = KanjiReadingQuiz.question(t, ReadingKind.On, pool, Random(seed), reading=key)
                val newHit = newQ?.options?.any { it.key == "ぐ" && it.key != key } == true
                val oldHit = oldQ?.options?.any { it.key == "ぐ" && it.key != key } == true
                require(!newHit || oldHit) { "new attested wrong key for $id/$key in $poolName seed $seed" }
                seen += "$poolName/$key"
            }
        }
        println("reverse-kanji\t$id\t${seen.joinToString("/")}\tno-new-attested-gu")
    }
}
