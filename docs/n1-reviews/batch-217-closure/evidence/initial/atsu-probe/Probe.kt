import io.github.stopcran.kanji.core.content.FrontMatter
import io.github.stopcran.kanji.core.reading.*
import java.io.DataInputStream
import java.io.File
import kotlin.random.Random

fun main(args: Array<String>) {
    val cards = DataInputStream(File(args.single()).inputStream().buffered()).use { input ->
        fun field() = ByteArray(input.readInt()).also(input::readFully).toString(Charsets.UTF_8)
        List(input.readInt()) {
            val id = field()
            val original = field()
            val fields = checkNotNull(FrontMatter.parse(original)).fields
            fun list(key: String) = (fields.getValue(key) as List<*>).map { check(it is String); it }
            val on=list("onyomi"); val kun=list("kunyomi")
            check(fields.getValue("kanji")==id)
            ReadingCard(id,on,kun,if ("quizOnyomi" in fields) list("quizOnyomi") else on,
                if ("quizKunyomi" in fields) list("quizKunyomi") else kun,list("distractors"))
        }.also { check(input.read()==-1) }
    }

    val by=cards.associateBy { it.kanji }
    val k=ReadingKind.On
    val t=by.getValue("淳")
    check(cards.size==2102 && t.quizKeys(k)==listOf("じゅん") && t.quizKeys(ReadingKind.Kun).isEmpty())
    val labels=listOf("only", "pair", "no-holder", "with-curated", "full")
    val groups=listOf("淳", "淳圧", "淳享涼浮", "淳圧享涼浮").map{ x -> x.map{ by.getValue(it.toString()) }}+listOf(cards)
    for ((label,pool) in labels.zip(groups)) {
        var no=0;var hits=0;var witness="-"
        repeat(128){seed->
            val q=KanjiReadingQuiz.question(t,k,pool,Random(seed),reading="じゅん")
            if(q==null) no++ else {
                check(q.correctKey=="じゅん")
                if(q.options.any{it.key=="あつ"}){hits++; if(witness=="-")witness="$seed:"+q.options.joinToString("|"){it.key}}
            }
        }
        println(listOf(label,pool.size,128,no,hits,witness).joinToString("\t"))
    }
}
