import kotlin.random.Random
class ContentException(message: String) : RuntimeException(message)

/** Minimal front-matter reader: `key: value` scalars and inline `[a, b]` lists. Content is untrusted, so no full YAML. */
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


data class QuizCard(
    val kanji: String,
    val title: String,
    val tags: List<String>,
    val distractors: List<String>,
    val quizExclusions: List<String> = emptyList(),
)

data class QuizOption(val kanji: String, val title: String)

/**
 * Builds the answer options for the "guess the meaning" mode. Options are meaning titles; two options never share a title,
 * so there is exactly one correct answer. Preference order for wrong options: the card's own `distractors`, then cards with
 * the most shared tags (similar level/grade/structure), then anything else.
 */
object QuizBuilder {
    fun options(target: QuizCard, all: List<QuizCard>, random: Random, count: Int = 4): List<QuizOption> {
        val byKanji = all.associateBy { it.kanji }
        val chosen = LinkedHashMap<String, QuizCard>()
        val usedTitles = hashSetOf(target.title)

        fun excluded(a: QuizCard, b: QuizCard) = b.kanji in a.quizExclusions || a.kanji in b.quizExclusions

        fun tryAdd(c: QuizCard) {
            if (chosen.size >= count - 1 || c.kanji == target.kanji) return
            if (excluded(target, c) || chosen.values.any { excluded(it, c) }) return
            if (usedTitles.add(c.title)) chosen[c.kanji] = c
        }

        target.distractors.mapNotNull { byKanji[it] }.forEach(::tryAdd)
        val others = all.filter { it.kanji != target.kanji }.shuffled(random)
        others.sortedByDescending { c -> c.tags.count { it in target.tags } }.forEach(::tryAdd)

        return (chosen.values + target).map { QuizOption(it.kanji, it.title) }.shuffled(random)
    }
}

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
