import io.github.stopcran.kanji.core.content.FrontMatter
import java.io.File
import java.util.Base64

fun main(args: Array<String>) {
    File(args.single()).readLines(Charsets.UTF_8).forEach { line ->
        val parts = line.split('\t')
        val raw = String(Base64.getDecoder().decode(parts[1]), Charsets.UTF_8)
        val result = FrontMatter.parseStringList(raw)
        val values = result?.joinToString(",") {
            Base64.getEncoder().encodeToString(it.toByteArray(Charsets.UTF_8))
        } ?: ""
        println("${parts[0]}\t${result?.size ?: -1}\t$values")
    }
}
