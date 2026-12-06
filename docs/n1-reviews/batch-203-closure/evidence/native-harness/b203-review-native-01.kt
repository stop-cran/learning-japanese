import kotlin.random.Random
import java.text.Normalizer

class ContentException(message: String): Exception(message)
annotation class ColumnInfo(val defaultValue: String)

enum class StudyMode { WordJpEn, WordEnJp, WordReading, WordType, WordPicture, WordToPicture }
enum class ReadingKind { On, Kun }

object FrontMatter {
    data class Entry(val key: String, val rawValue: String, val indented: Boolean, val rawLine: String = "")
    data class Parsed(val fields: Map<String, Any>, val body: String, val entries: List<Entry>)
    private val plainKey = Regex("[A-Za-z_][A-Za-z0-9_-]*")

    fun parse(text: String, requirePlainKeys: Boolean = false): Parsed? {
        val normalized = text.removePrefix("\uFEFF").replace("\r\n", "\n")
        if (!normalized.startsWith("---\n")) return null
        // Search from the newline that ends the opening delimiter so an empty header (`---\n---`) is recognised.
        var end = normalized.indexOf("\n---", 3)
        if (!requirePlainKeys) {
            while (end >= 0) {
                val lineEnd = normalized.indexOf('\n', end + 1).let { if (it < 0) normalized.length else it }
                if (normalized.substring(end + 4, lineEnd).isBlank()) break
                end = normalized.indexOf("\n---", end + 1)
            }
        }
        if (end < 0) return null
        val header = if (end <= 4) "" else normalized.substring(4, end)
        val markerEnd = normalized.indexOf('\n', end + 1).let { if (it < 0) normalized.length else it }
        if (requirePlainKeys) {
            // A delimiter prefix must not conceal unsupported keys from word-header validation.
            val suffix = normalized.substring(end + 4, markerEnd)
            if (suffix.isNotBlank() && (!suffix.first().isWhitespace() || !suffix.trimStart().startsWith("#"))) {
                throw ContentException("word front matter must end with a standalone '---' delimiter")
            }
        }
        val afterMarker = if (markerEnd < normalized.length) markerEnd + 1 else markerEnd
        val body = normalized.substring(afterMarker).trimStart('\n')
        val entries = mutableListOf<Entry>()
        for (line in header.split('\n')) {
            if (line.isBlank() || line.trimStart().startsWith("#")) continue
            val colon = line.indexOf(':')
            if (requirePlainKeys && (colon <= 0 || !plainKey.matches(line.substring(0, colon).trimEnd()))) {
                throw ContentException("word header keys must be unquoted, unindented ASCII identifiers matching [A-Za-z_][A-Za-z0-9_-]*")
            }
            if (colon <= 0) return null
            val key = line.substring(0, colon).trim()
            val raw = line.substring(colon + 1).trim()
            entries += Entry(key, raw, line.first().isWhitespace(), line)
        }
        val fields = LinkedHashMap<String, Any>()
        for (entry in entries) fields[entry.key] = parseValue(entry.rawValue)
        return Parsed(fields, body, entries)
    }

    private fun parseValue(raw: String): Any {
        if (raw.startsWith("[") && raw.endsWith("]")) {
            return listItems(raw)?.map(::unquote) ?: raw
        }
        return unquote(raw)
    }

    /** Strict string lists do not coerce YAML scalars or accept syntax this flat reader cannot interpret. */
    fun parseStringList(raw: String): List<String>? {
        if (!raw.startsWith("[") || !raw.endsWith("]")) return null
        return (listItems(raw) ?: return null).map { item ->
            val quoted = item.length >= 2 && (item.first() == '\'' && item.last() == '\'' || item.first() == '"' && item.last() == '"')
            if (quoted) {
                val value = unquote(item)
                if (item.first() in value || '\\' in value) return null
                value
            } else {
                if (item.isEmpty() || item.any { it in "[]{}'\",:&*!#?|>@`\\" } || nonStringScalar.matches(item)) return null
                item
            }
        }
    }

    /** Splits on commas outside quotes; null when a quote is unterminated or text follows a closing quote. */
    private fun listItems(raw: String): List<String>? {
        val inner = raw.substring(1, raw.length - 1)
        if (inner.isBlank()) return emptyList()
        val items = mutableListOf<String>()
        val cur = StringBuilder()
        var quote: Char? = null
        var closed = false
        for (c in inner) {
            when {
                quote != null -> {
                    cur.append(c)
                    if (c == quote) { quote = null; closed = true }
                }
                c == ',' -> { items += cur.toString().trim(); cur.clear(); closed = false }
                (c == '"' || c == '\'') && cur.isBlank() && !closed -> { quote = c; cur.append(c) }
                closed && !c.isWhitespace() -> return null
                else -> cur.append(c)
            }
        }
        if (quote != null) return null
        items += cur.toString().trim()
        return items
    }

    private val nonStringScalar = Regex(
        "(?i:~|null|true|false|yes|no|on|off|[-+]?(?:[0-9][0-9_]*(?:\\.[0-9_]*)?|\\.[0-9_]+)(?:e[-+]?[0-9]+)?|" +
            "[-+]?0(?:x[0-9a-f_]+|o[0-7_]+|b[01_]+)|[-+]?\\.(?:inf|nan)|[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}(?:[Tt ].*)?)",
    )

    private fun unquote(s: String): String =
        if (s.length >= 2 && (s.first() == '"' && s.last() == '"' || s.first() == '\'' && s.last() == '\'')) s.substring(1, s.length - 1) else s
}

data class WordArticle(
    val word: String,
    val reading: String,
    val title: String,
    val type: String?,
    val kanji: List<String>,
    val tags: List<String>,
    val body: String,
    val jlpt: Int? = null,
    val quizExclusions: List<String> = emptyList(),
    val quizDistractors: List<String> = emptyList(),
    /** images/<name>.webp path of the scene picture, null when the word has none (or it failed verification). */
    val image: String? = null,
    val imageScene: String? = null,
    val scenes: List<WordScene> = emptyList(),
    /** Short spelling hint shown only when the learner types the word; never in choice or reverse prompts. */
    val typingHint: String? = null,
) {
    val quizImage: String? get() = scenes.firstOrNull { it.quizEligible }?.image
}

data class WordScene(
    val id: String,
    val sense: String,
    val image: String,
    val description: String,
    val quizEligible: Boolean,
)

object Parser {
    const val MAX_QUIZ_DISTRACTORS = 3
    const val MAX_TYPING_HINT_CODE_POINTS = 32
    const val TYPING_HINT_FORBIDDEN = "[]{}'\"#:&*!|>%@`\\"
    private val TYPING_HINT_YAML_NULLS = setOf("~", "null", "Null", "NULL")
    private fun FrontMatter.Parsed.wordTypingHint(): String? {
        val field = entries.filter { it.key == "typing_hint" }.singleOrNull()?.takeIf { !it.indented } ?: return null
        val hint = field.rawValue
        val codePoints = hint.codePointCount(0, hint.length)
        val valid = hint.isNotBlank() && codePoints <= MAX_TYPING_HINT_CODE_POINTS &&
            hint.none { it.isISOControl() || it in TYPING_HINT_FORBIDDEN } &&
            hint !in TYPING_HINT_YAML_NULLS && !hint.startsWith("- ") && !hint.startsWith("? ")
        return hint.takeIf { valid }
    }
    val IMAGE_PATH = Regex("images/[^/\\\\\\s]+\\.webp")
    fun parseWord(path: String, text: String): WordArticle {
        val fm = FrontMatter.parse(text, requirePlainKeys = true) ?: throw ContentException("missing front matter")
        val f = fm.fields
        val word = f.str("word") ?: throw ContentException("missing 'word'")
        if (word != path.substringAfterLast('/').removeSuffix(".md")) throw ContentException("'word' must match the file name")
        // A malformed picture reference costs the word its picture only; the validator reports it to the author.
        val image = f.str("image")?.takeIf { IMAGE_PATH.matches(it) && f.str("image_scene") != null }
        val scene = f.str("image_scene")
        return WordArticle(
            word = word,
            reading = f.str("reading") ?: throw ContentException("missing 'reading'"),
            title = f.str("title") ?: throw ContentException("missing 'title'"),
            type = f.str("type"),
            kanji = f.list("kanji"),
            tags = f.list("tags"),
            body = fm.body,
            jlpt = fm.wordJlpt(),
            quizExclusions = fm.wordIdList("quiz_exclusions", word),
            quizDistractors = fm.wordIdList("quiz_distractors", word).also {
                if (it.size > MAX_QUIZ_DISTRACTORS) throw ContentException("'quiz_distractors' may list at most $MAX_QUIZ_DISTRACTORS words")
            },
            image = image,
            imageScene = if (image != null) scene else null,
            typingHint = fm.wordTypingHint(),
        )
    }
    private fun Map<String, Any>.str(key: String): String? = (this[key] as? String)?.takeIf { it.isNotEmpty() }
    private fun FrontMatter.Parsed.wordJlpt(): Int? {
        val expected = "a single top-level unquoted integer from 1 to 5"
        val field = wordDeclaration("jlpt", expected) ?: return null
        if (!field.rawValue.matches(Regex("[1-5]"))) {
            throw ContentException("'jlpt' must be $expected")
        }
        return field.rawValue.toInt()
    }
    private fun FrontMatter.Parsed.wordIdList(key: String, word: String): List<String> {
        val field = wordDeclaration(key, "a single top-level unquoted-key inline list") ?: return emptyList()
        val ids = FrontMatter.parseStringList(field.rawValue) ?: throw ContentException("'$key' must be an inline list of strings")
        val problem = when {
            ids.any { it.isBlank() || it.any { c -> c.isISOControl() || c == '/' || c == '\\' } } -> "contains an empty or invalid word ID"
            ids.size != ids.toSet().size -> "contains duplicate IDs"
            word in ids -> "must not contain the word itself"
            else -> null
        }
        if (problem != null) throw ContentException("'$key' $problem")
        return ids
    }
    private fun FrontMatter.Parsed.wordDeclaration(key: String, expected: String): FrontMatter.Entry? {
        // Word-header syntax is already validated; retain every entry so duplicate canonical keys cannot be hidden.
        val declarations = entries.filter { it.key == key }
        if (declarations.isEmpty()) return null
        return declarations.singleOrNull() ?: throw ContentException("'$key' must be $expected")
    }
    @Suppress("UNCHECKED_CAST")
    private fun Map<String, Any>.list(key: String): List<String> = when (val v = this[key]) {
        null -> emptyList()
        is List<*> -> v as List<String>
        is String -> if (v.isEmpty()) emptyList() else throw ContentException("'$key' must be an inline list like [a, b]")
        else -> emptyList()
    }
}

const val SEP = "\u001F"

fun List<String>.joinSep(): String = joinToString(SEP)

fun String.splitSep(): List<String> = if (isEmpty()) emptyList() else split(SEP)

data class WordEntity(
    val sourceId: String,
    val word: String,
    val reading: String,
    val title: String,
    val type: String?,
    val kanji: String,
    val tags: String,
    val body: String,
    val jlpt: Int? = null,
    @ColumnInfo(defaultValue = "''") val quizExclusions: String = "",
    @ColumnInfo(defaultValue = "''") val quizDistractors: String = "",
    val image: String? = null,
    val imageScene: String? = null,
    val quizImage: String? = image,
    /** Typed-answer-only spelling hint; null when the content supplies none. */
    val typingHint: String? = null,
)

fun WordArticle.toEntity(sourceId: String) = WordEntity(
    sourceId, word, reading, title, type, kanji.joinSep(), tags.joinSep(), body, jlpt,
    quizExclusions.joinSep(), quizDistractors.joinSep(), image, imageScene, quizImage, typingHint,
)

fun WordEntity.toCard() = WordCard(
    word, reading, title, type, kanji.splitSep(), tags.splitSep(), jlpt,
    quizExclusions.splitSep(), quizDistractors.splitSep(), quizImage,
)

enum class WordDirection(val mode: StudyMode) {
    JpToEn(StudyMode.WordJpEn),
    EnToJp(StudyMode.WordEnJp),
    Reading(StudyMode.WordReading),

    /** English prompt, free-text Japanese answer (no options). */
    Type(StudyMode.WordType),

    /** A scene picture as the prompt; choose the Japanese word. Only words with eligible scenes take part. */
    Picture(StudyMode.WordPicture),
    WordToPicture(StudyMode.WordToPicture),
    ;

    val other: WordDirection get() = if (this == JpToEn) EnToJp else JpToEn

    /** The direction whose memory opens this one: typing is offered once the word is known as a choice from English. */
    val gate: WordDirection get() = if (this == Type) EnToJp else other

    /** Directions other than the forward one require established review memory in their [gate] direction; see [WordGate]. */
    val gated: Boolean get() = this != JpToEn
    val usesPictures: Boolean get() = this == Picture || this == WordToPicture

    /** Route and display identity of the direction. */
    val code: String get() = when (this) { JpToEn -> "jp"; EnToJp -> "en"; Reading -> "rd"; Type -> "ty"; Picture -> "pc"; WordToPicture -> "wp" }

    val label: String get() = when (this) {
        JpToEn -> "Japanese → English"
        EnToJp -> "English → Japanese"
        Reading -> "reading"
        Type -> "type it"
        Picture -> "picture → word"
        WordToPicture -> "word → picture"
    }

    companion object {
        fun fromCode(code: String?): WordDirection = entries.firstOrNull { it.code == code } ?: JpToEn
    }
}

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

private fun score(target: WordCard, c: WordCard) =
        2 * c.tags.count { it in target.tags } + (if (c.type != null && c.type == target.type) 1 else 0) +
            (if (c.kanji.any { it in target.kanji }) 1 else 0)

enum class TypedVerdict {
    /** The written form of the word, or of a same-meaning word (a synonym). */
    Exact,

    /** The word's reading in kana where the word has kanji: right word, kanji not recalled. */
    KanaOnly,

    /** Anything else, including a different known word ([matched]). */
    Wrong,
}

data class TypedResult(val verdict: TypedVerdict, val matched: WordCard? = null) {
    val ok: Boolean get() = verdict != TypedVerdict.Wrong
}

/**
 * Grades an answer to "English -> type the Japanese word". The keyboard's conversion is accepted as typed. A synonym is
 * another word with the same English title and type, so a valid alternative is not marked wrong.
 */
object TypedAnswer {
    fun normalize(s: String): String = Normalizer.normalize(s, Normalizer.Form.NFKC).filter { !it.isWhitespace() }

    private fun kana(s: String) = ReadingKey.fold(normalize(s))

    fun grade(input: String, target: WordCard, all: List<WordCard>): TypedResult {
        val typed = normalize(input)
        if (typed.isEmpty()) return TypedResult(TypedVerdict.Wrong)
        val kanaWord = target.word == target.reading
        if (typed == normalize(target.word) || (kanaWord && kana(typed) == kana(target.word))) return TypedResult(TypedVerdict.Exact, target)
        if (!kanaWord && kana(typed) == kana(target.reading)) return TypedResult(TypedVerdict.KanaOnly, target)
        val known = all.firstOrNull { it.word != target.word && normalize(it.word) == typed }
        val synonym = known?.takeIf { it.title == target.title && it.type == target.type }
        return if (synonym != null) TypedResult(TypedVerdict.Exact, synonym) else TypedResult(TypedVerdict.Wrong, known)
    }
}


private val originTags = setOf("wago", "kango", "gairaigo")

private object R { object string {
const val word_tag_adjective = 0
const val word_tag_appearance = 1
const val word_tag_body = 2
const val word_tag_compound = 3
const val word_tag_conversation = 4
const val word_tag_daily_life = 5
const val word_tag_drink = 6
const val word_tag_expression = 7
const val word_tag_feelings = 8
const val word_tag_giongo = 9
const val word_tag_giseigo = 10
const val word_tag_gitaigo = 11
const val word_tag_godan = 12
const val word_tag_intransitive = 13
const val word_tag_jukujikun = 14
const val word_tag_light = 15
const val word_tag_literary = 16
const val word_tag_mimetic = 17
const val word_tag_movement = 18
const val word_tag_nature = 19
const val word_tag_noun = 20
const val word_tag_onomatopoeia = 21
const val word_tag_people = 22
const val word_tag_personality = 23
const val word_tag_reduplication = 24
const val word_tag_ri_ending = 25
const val word_tag_size = 26
const val word_tag_sokuon = 27
const val word_tag_texture = 28
const val word_tag_time = 29
const val word_tag_verb = 30
const val word_tag_voiced = 31
const val word_type_spelling_hint = 32
} }
private var selectedLocale = "en"
private val resources = mapOf(
"en" to listOf("adjective","appearance","body","compound","conversation","daily-life","drink","expression","feelings","giongo","giseigo","gitaigo","godan","intransitive","jukujikun","light","literary","mimetic","movement","nature","noun","onomatopoeia","people","personality","reduplication","ri-ending","size","sokuon","texture","time","verb","voiced","Spelling hint: %1\$s"),
"ru" to listOf("прилагательное","внешний вид","тело","сложное слово","общение","быт","напитки","выражение","чувства","подражание звукам","подражание голосам","образное слово","годан","непереходный","дзюкудзикун","свет","книжное","образное описание","движение","природа","существительное","ономатопея","люди","характер","повтор","окончание -り","размер","маленькое っ","фактура","время","глагол","звонкие согласные","Подсказка к написанию: %1\$s"))
private fun stringResource(id: Int, vararg args: Any) = resources.getValue(selectedLocale)[id].format(*args)

private fun localizedWordPromptTag(tag: String): String {
    val resource = when (tag) {
        "adjective" -> R.string.word_tag_adjective
        "appearance" -> R.string.word_tag_appearance
        "body" -> R.string.word_tag_body
        "compound" -> R.string.word_tag_compound
        "conversation" -> R.string.word_tag_conversation
        "daily-life" -> R.string.word_tag_daily_life
        "drink" -> R.string.word_tag_drink
        "expression" -> R.string.word_tag_expression
        "feelings" -> R.string.word_tag_feelings
        "giongo" -> R.string.word_tag_giongo
        "giseigo" -> R.string.word_tag_giseigo
        "gitaigo" -> R.string.word_tag_gitaigo
        "godan" -> R.string.word_tag_godan
        "intransitive" -> R.string.word_tag_intransitive
        "jukujikun" -> R.string.word_tag_jukujikun
        "light" -> R.string.word_tag_light
        "literary" -> R.string.word_tag_literary
        "mimetic" -> R.string.word_tag_mimetic
        "movement" -> R.string.word_tag_movement
        "nature" -> R.string.word_tag_nature
        "noun" -> R.string.word_tag_noun
        "onomatopoeia" -> R.string.word_tag_onomatopoeia
        "people" -> R.string.word_tag_people
        "personality" -> R.string.word_tag_personality
        "reduplication" -> R.string.word_tag_reduplication
        "ri-ending" -> R.string.word_tag_ri_ending
        "size" -> R.string.word_tag_size
        "sokuon" -> R.string.word_tag_sokuon
        "texture" -> R.string.word_tag_texture
        "time" -> R.string.word_tag_time
        "verb" -> R.string.word_tag_verb
        "voiced" -> R.string.word_tag_voiced
        else -> return tag
    }
    return stringResource(resource)
}

private fun promptHint(word: WordEntity): String {
        val hint = (listOfNotNull(word.type) + word.tags.splitSep()).filter { it !in originTags }
            .distinct().map { localizedWordPromptTag(it) }.joinToString(" · ")
return hint
}

private fun typingCaption(word: WordEntity): String? {
val hint = word.typingHint ?: return null
return stringResource(R.string.word_type_spelling_hint, hint)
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



/** A named tag filter; JLPT selections additionally include started cards from easier levels. */
data class Stack(val id: String, val label: String, val tag: String?) {
    fun contains(tags: List<String>) = tag == null || tag in tags
}

object Stacks {
    const val ALL = "all"
    const val JLPT_STATE = "kanji-jlpt"
    val everything = Stack(ALL, "All", null)

    val jlpt = listOf(
        Stack("jlpt-n5", "N5", "jlpt-n5"),
        Stack("jlpt-n4", "N4", "jlpt-n4"),
        Stack("jlpt-n3", "N3", "jlpt-n3"),
        Stack("jlpt-n2", "N2", "jlpt-n2"),
        Stack("jlpt-n1", "N1", "jlpt-n1"),
    )
    private val known = jlpt + listOf(
        everything,
        Stack("starter", "Starter", "starter"),
    )

    fun jlptLevel(id: String): Int? = jlpt.indexOfFirst { it.id == id }.takeIf { it >= 0 }?.let { 5 - it }

    /** A card with conflicting level tags is not a reliable cross-level transition target. */
    fun jlptLevel(tags: List<String>): Int? = jlpt.mapNotNull { s -> jlptLevel(s.id)?.takeIf { s.contains(tags) } }.singleOrNull()

    fun stateId(stackId: String): String = if (jlptLevel(stackId) != null) JLPT_STATE else stackId

    /** The full review and answer-option range; [Stack.contains] remains the exact new-card filter. */
    fun includes(stack: Stack, tags: List<String>): Boolean {
        val ceiling = jlptLevel(stack.id) ?: return stack.contains(tags)
        return (ceiling..5).any { "jlpt-n$it" in tags }
    }

    /** Available levels, All (even without cards), then thematic stacks. */
    fun available(cardTags: List<List<String>>): List<Stack> =
        known.filter { s -> s.tag == null || cardTags.any { s.contains(it) } }

    fun find(id: String, stacks: List<Stack>): Stack = stacks.firstOrNull { it.id == id } ?: everything
}


fun main(args: Array<String>) {
    val tagged = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        val result = mutableListOf<Pair<ReadingCard, List<String>>>()
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
            val id = field()
            val m = checkNotNull(FrontMatter.parse(field())).fields
            fun list(name: String, fallback: List<String> = emptyList()): List<String> {
                val value = m[name] ?: return fallback
                check(value is List<*>)
                return value.map { check(it is String); it }
            }
            check(m["kanji"] == id)
            val on = list("onyomi")
            val kun = list("kunyomi")
            result.add(ReadingCard(id, on, kun, list("quizOnyomi", on),
                list("quizKunyomi", kun), list("distractors")) to list("tags"))
        }
        check(result.distinctBy { it.first.kanji }.size == result.size && stream.read() == -1)
        result
    }
    val all = tagged.map { it.first }
    val byId = all.associateBy { it.kanji }
    val target = byId.getValue("伍")
    val kind = ReadingKind.entries.single { it.name.equals("on", ignoreCase = true) }
    val stacks = Stacks.available(tagged.map { it.second })
    val providers = listOf("休", "何", "供")
    val safeKeys = setOf("きゅう", "か", "きょう", "く", "くう", "ぐ")
    check(target.distractors == providers)
    check(providers.map { byId.getValue(it).ask(kind).size } == listOf(1, 1, 4))
    val pools = mutableListOf<Pair<String, List<ReadingCard>>>()
    for (stack in stacks) {
        val base = tagged.filter { Stacks.includes(stack, it.second) }.map { it.first }
        val own = base.any { it.kanji == target.kanji }
        // This is the inspected Padding.kt early-return boundary, not a database replay.
        val borrowingAllowed = stack.id != Stacks.ALL && Stacks.jlptLevel(stack.id) == null
        println(listOf("route", stack.id, base.size, own, borrowingAllowed).joinToString("\t"))
        if (own) pools.add(stack.id to base)
        else if (borrowingAllowed) pools.add((stack.id + "+borrowed伍") to (base + target))
    }
    check(Stacks.find("absent-stack", stacks) == Stacks.everything)
    val starter = tagged.filter { Stacks.includes(Stacks.find("starter", stacks), it.second) }.map { it.first }
    pools.add("starter+borrowed伍+伊" to (starter + target + byId.getValue("伊")).distinctBy { it.kanji })
    var draws = 0
    val providerOutcomes = mutableSetOf<String>()
    for ((label, pool) in pools) {
        check(providers.all { id -> pool.any { it.kanji == id } })
        for (choice in 0..3) {
            val prefixBounds = mutableListOf<Int>()
            val random = object : Random() {
                val tail = Random(23)
                override fun nextBits(bitCount: Int): Int = tail.nextBits(bitCount)
                override fun nextInt(until: Int): Int {
                    if (prefixBounds.size < 3) {
                        prefixBounds.add(until)
                        return if (prefixBounds.size == 3) choice else 0
                    }
                    return tail.nextInt(until)
                }
            }
            val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, random, reading = "ご"))
            check(prefixBounds == listOf(1, 1, 4))
            val wrong = q.options.filter { it.key != q.correctKey }.map { it.key }.toSet()
            check(q.correctKey == "ご" && q.options.size == 4 && wrong.size == 3)
            check(wrong.all { it in safeKeys } && wrong.none { it in setOf("い", "いつ") })
            check("きゅう" in wrong && "か" in wrong)
            providerOutcomes.add(wrong.single { it !in setOf("きゅう", "か") })
            println(listOf("safe", label, choice, wrong.sorted().joinToString(",")).joinToString("\t"))
            draws++
        }
    }
    check(providerOutcomes == setOf("きょう", "く", "くう", "ぐ"))
    val counterexample = checkNotNull(KanjiReadingQuiz.question(
        target, kind, listOf(target, byId.getValue("伊")), Random(0), reading = "ご"))
    check(counterexample.options.map { it.key }.toSet() == setOf("ご", "い"))
    println(listOf("unsupported-reduced-pool", "伍+伊", counterexample.options.joinToString(",") { it.key }).joinToString("\t"))
    println(listOf("result", all.size, stacks.size, pools.size, draws, providerOutcomes.size, 0).joinToString("\t"))
}
