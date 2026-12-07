import io.github.stopcran.kanji.core.content.ContentParser
import io.github.stopcran.kanji.core.words.TypedAnswer
import io.github.stopcran.kanji.core.words.WordCard
import java.util.Base64

fun main() {
    val cards = linkedMapOf<String, WordCard>()
    val hints = mutableMapOf<String, String?>()
    val cases = mutableListOf<List<String>>()
    for (line in System.`in`.bufferedReader(Charsets.UTF_8).lineSequence()) {
        val fields = line.split('\t')
        when (fields.first()) {
            "W" -> {
                val (path, data) = fields.drop(1)
                val a = ContentParser.parseWord(path, Base64.getDecoder().decode(data).toString(Charsets.UTF_8))
                check(cards.put(a.word, WordCard(a.word, a.reading, a.title, a.type, a.kanji, a.tags, a.jlpt,
                    a.quizExclusions, a.quizDistractors, a.quizImage, a.typingAlternatives)) == null)
                hints[a.word] = a.typingHint
            }
            "T" -> cases += fields.drop(1)
            else -> error("Unknown input row")
        }
    }
    val all = cards.values.toList()
    for ((head, typed) in cases) {
        val target = cards.getValue(head)
        val result = TypedAnswer.grade(typed, target, all, cards::get)
        val canonical = TypedAnswer.grade(head, target, all, cards::get)
        val kana = TypedAnswer.grade(target.reading, target, all, cards::get)
        println(listOf(head, typed, canonical.verdict, kana.verdict, result.verdict,
            result.matched?.word ?: "-", hints[head] ?: "-", if (typed in cards) "present" else "absent").joinToString("\t"))
    }
    println("summary\t${all.size}\t${cases.size}")
}
