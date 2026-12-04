"""Compare the five-card witness pool to the pinned kanji import and stack mappings, without drawing questions."""

import concurrent.futures
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import struct
import subprocess
import sys

from replay_n1_spelling_cues import ANDROID, APP, CORE, fetch, one
from witness_n1_kanji_choices import temporary_replay
from witness_n1_support_readings import JRE_SHA, compile_replay


HARNESS = r'''
fun main(args: Array<String>) {
    val articles = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { s ->
        fun field() = ByteArray(s.readInt()).also(s::readFully)
        val files = sortedMapOf<String, Pair<String, ByteArray>>()
        repeat(s.readInt()) {
            val path = field().decodeToString()
            check(files.put(path, field().decodeToString() to field()) == null)
        }
        check(s.read() == -1)
        files.map { (path, pair) ->
            val (expected, bytes) = pair
            check(Parser.problem(path, expected, bytes) == null)
            Parser.parseKanji(path, bytes.decodeToString())
        }
    }
    val problems = mutableListOf<String>()
    val kanji = uniqueKanji(articles, problems)
    check(problems.isEmpty() && kanji.size == articles.size)
    val entities = store("exact", kanji)
    val all = entities.inStack("all")
    val n1 = entities.inStack("jlpt-n1")
    val starter = entities.inStack("starter")
    check(all == entities)
    java.io.File(args[1]).bufferedWriter(Charsets.UTF_8).use { out ->
        for ((i, e) in all.withIndex()) {
            val r = e.toReadingCard()
            val m = e.toQuizCard()
            check(r.kanji == m.kanji && r.distractors == m.distractors && e.position == i)
            val sep = "\u001f"
            val columns = listOf(i.toString(), m.kanji, m.title, r.on.joinToString(sep), r.kun.joinToString(sep),
                r.askOn.joinToString(sep), r.askKun.joinToString(sep), r.distractors.joinToString(sep),
                m.tags.joinToString(sep), m.quizExclusions.joinToString(sep))
            check(columns.none { '\t' in it || '\n' in it || '\r' in it })
            out.write(columns.joinToString("\t") + "\n")
        }
    }
    java.io.File(args[2]).writeText(listOf(all, n1, starter).joinToString("\n") { stack ->
        stack.joinToString(",") { it.kanji }
    } + "\n", Charsets.UTF_8)
}
'''


def main(repo, files, writer, final, destination):
    a, b = Path(files), Path(writer)
    git = lambda *args, data=None: subprocess.check_output(["git", "-C", repo, *args], input=data)
    sha = lambda data: hashlib.sha256(data).hexdigest()
    before = json.loads((b / "issue72-native-55f0e01814ff.json").read_bytes())
    after = json.loads((a / "issue72-actual-native-75c1e0341e31.json").read_bytes())
    bound = json.loads((a / "issue72-final-input-source-binding-3beafeb0a4ce.json").read_bytes())
    assert before["androidRevision"] == after["androidRevision"] == ANDROID
    assert final == bound["boundFinalReviewTree"] and after["actualCommit"] == bound["executedNativeAndStaticAt"]
    paths = [CORE + "content/" + k + ".kt" for k in ("FrontMatter", "Models", "ContentParser", "KanjiMeaningMetadata")]
    paths += [CORE + f + ".kt" for f in ("srs/Stacks", "reading/KanjiReadings", "quiz/QuizBuilder")]
    paths += [APP + "data/" + k + ".kt" for k in ("Database", "SrsMapping", "ReadingData", "ContentSync")]
    with concurrent.futures.ThreadPoolExecutor(4) as exe:
        blobs = dict(exe.map(fetch, paths))
    src = {Path(p).stem: v.decode("utf-8-sig").replace("\r\n", "\n") for p, v in blobs.items()}
    parser, db, mapping = (src[k] for k in ("ContentParser", "Database", "SrsMapping"))
    assert "for ((path, expectedHash) in manifest.files.toSortedMap())" in parser
    assert '"kanji" to "md" -> kanji += parseKanji(path, text)' in parser
    sql = one(db, r'@Query\("(SELECT \* FROM kanji WHERE sourceId = :sourceId ORDER BY position)"\)\n    suspend fun kanji\(')
    parts = ["import java.security.MessageDigest", "enum class StudyMode { KanjiOn, KanjiKun }",
             "annotation class ColumnInfo(val defaultValue: String)",
             one(parser, r"^open class ContentException\([^\n]+"), one(src["Models"], r"^data class KanjiCard\(.*?^\)"),
             one(src["FrontMatter"], r"^object FrontMatter \{.*?^\}"),
             one(src["KanjiMeaningMetadata"], r"^internal object KanjiMeaningMetadata \{.*?^\}"),
             one(src["KanjiReadings"], r"^enum class ReadingKind\(.*?^\}"),
             one(src["KanjiReadings"], r"^object ReadingKey \{.*?^\}"),
             one(src["KanjiReadings"], r"^data class ReadingCard\(.*?^\}"),
             one(src["QuizBuilder"], r"^data class QuizCard\(.*?^\)"),
             src["Stacks"].split("\n", 1)[1]]
    functions = [one(parser, expr) for expr in (r"^    fun parseKanji\(.*?^    \}",
        r"^    private fun Map<String, Any>\.str\([^\n]+", r"^    private fun FrontMatter\.Parsed\.quizReadings\(.*?^    \}",
        r'^    @Suppress\("UNCHECKED_CAST"\)\n    private fun Map<String, Any>\.list\(.*?^    \}',
        r"^    private fun textPathProblem\(.*?^    \}", r"^    private fun isSafePath\([^\n]+\n[^\n]+",
        r"^    fun sha256\(.*?^    \}", r"^    fun rawSha256\([^\n]+\n[^\n]+")]
    parts.append("object Parser {\n" + "\n".join(functions).replace("io.github.stopcran.kanji.core.reading.ReadingKey",
        "ReadingKey") + "\nfun problem(p:String, h:String, b:ByteArray) = textPathProblem(p,h,b)\n}")
    accepted = one(parser, r"^        val titles = HashSet<String>\(\)\n        val unique = text\.kanji\.filter.*?^        KanjiMeaningMetadata\.resolveReferences\(unique, problems\)")
    parts.append("fun uniqueKanji(articles: List<KanjiCard>, problems: MutableList<String>): List<KanjiCard> {\n"
                 + accepted.replace("text.kanji.filter", "articles.filter") + "\nreturn unique\n}")
    parts.extend(one(db, expr) for expr in (r"^const val SEP = [^\n]+", r"^fun List<String>\.joinSep\([^\n]+",
        r"^fun String\.splitSep\([^\n]+", r"^data class KanjiEntity\(.*?^\)"))
    rows = one(src["ContentSync"], r"^    val kanjiRows = kanji\.mapIndexed \{ i, c ->.*?^    \}")
    stroke = "strokes[c.kanji]?.let { Json.encodeToString(io.github.stopcran.kanji.core.content.StrokeData.serializer(), it) }"
    assert rows.count(stroke) == 1
    parts.append("fun store(sourceId: String, kanji: List<KanjiCard>): List<KanjiEntity> {\n" +
                 rows.replace(stroke, "null") + "\nreturn kanjiRows\n}")
    parts.extend(one(mapping, expr) for expr in (r"^fun List<KanjiEntity>\.stacks\([^\n]+",
        r"^fun List<KanjiEntity>\.inStack\(.*?^\}", r"^fun KanjiEntity\.toQuizCard\([^\n]+"))
    parts += [one(src["ReadingData"], r"^fun KanjiEntity\.toReadingCard\(.*?^\)"), HARNESS]
    code = "\n\n".join(parts)
    summary, snapshots = {}, {}
    with temporary_replay() as tmp:
        cmd = compile_replay(tmp, code)
        for stage, commit, evidence in [("before", before["commit"], before), ("final", final, after)]:
            manifest = json.loads(git("show", commit + ":manifest.json"))
            files_by_path = {p: v for p, v in manifest["files"].items() if p.startswith("kanji/") and p.endswith(".md")}
            tree = {name.decode(): meta.split()[2] for line in git("ls-tree", "-r", "-z", commit, "--", "kanji").split(b"\0")
                    if line.endswith(b".md") for meta, name in [line.split(b"\t", 1)]}
            assert files_by_path.keys() == tree.keys()
            stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(v + b"\n" for v in tree.values())))
            binary, table, stacks = [tmp / n for n in ("articles.bin", "input.tsv", "stacks.txt")]
            with binary.open("wb") as out:
                out.write(struct.pack(">i", len(tree)))
                for path, oid in tree.items():
                    got, kind, sz = stream.readline().split()
                    assert got == oid and kind == b"blob"
                    for field in (path.encode(), files_by_path[path].encode(), stream.read(int(sz))):
                        out.write(struct.pack(">i", len(field)))
                        out.write(field)
                    assert stream.read(1) == b"\n"
                assert not stream.read(1)
            subprocess.run([*cmd, binary, table, stacks], check=True)
            lines = table.read_bytes().decode().rstrip("\n").split("\n")
            fields = [line.split("\t") for line in lines]
            assert all(len(row) == 10 for row in fields)
            ids = [row[1] for row in fields]
            with sqlite3.connect(":memory:") as order:
                order.execute("CREATE TABLE kanji (sourceId TEXT, kanji TEXT, position INTEGER)")
                order.executemany("INSERT INTO kanji VALUES ('en', ?, ?)", [(r[1], int(r[0])) for r in reversed(fields)])
                ordered = [v for _, v, _ in order.execute(sql, {"sourceId": "en"})]
            actual_stacks = [line.split(",") for line in stacks.read_bytes().decode().splitlines()]
            assert ordered == ids == list(dict.fromkeys(ids)) == [path[6:-3] for path in tree]
            assert actual_stacks == [ids, [r[1] for r in fields if any(
                f"jlpt-n{n}" in r[8].split("\x1f") for n in range(1, 6))],
                [r[1] for r in fields if "starter" in r[8].split("\x1f")]]
            stages = {}
            for key, indexes in [("reading", (1, 3, 4, 5, 6, 7, 8)), ("meaning", (1, 2, 8, 7, 9))]:
                data = "".join("\t".join(r[i] for i in indexes) + "\n" for r in fields).encode()
                assert sha(data) == evidence[key + "InputSha256"], (stage, key, sha(data), evidence[key + "InputSha256"])
                stages[key] = {"bytes": len(data), "sha256": sha(data)}
            summary[stage] = {"contentCommit": commit, "version": manifest["contentVersion"], "selectorInput": stages,
                              "stacks": dict(zip(("all", "jlpt-n1", "starter"), map(len, actual_stacks))), "sourceArticles": len(ids)}
            snapshots[stage] = {r[1]: r for r in fields}
    old, new = snapshots.values()
    assert old.keys() == new.keys()
    changed = {k: [i for i in range(len(v)) if old[k][i] != v[i]] for k, v in new.items() if old[k] != v}
    assert changed == {k: [7] for k in after["fixedCardBlobs"]}
    report = {"androidRevision": ANDROID, "kotlin": "2.0.21", "jreSha256": JRE_SHA, "compiledSourceSha256": sha(code.encode()),
              "githubSourceSha256": {p: sha(v) for p, v in blobs.items()}, "actualDaoQuery": sql, "stages": summary,
              "changedImportedQuizField": {k: {"distractorsBefore": old[k][7].split("\x1f"),
                   "distractorsAfter": new[k][7].split("\x1f")} for k in changed},
              "actualSelectorRunBefore": before["commit"], "actualSelectorRunAfter": after["actualCommit"],
              "limits": "Pinned Kotlin kanji parser, hash/identity/reference checks, extracted entity and stack mappings, desktop SQLite position sort. Stroke payload unused in either quiz was set to null. Not full Room, source syncing, padding, scheduling, option execution, semantic approval or device/physical-phone evidence."}
    p = Path(destination)
    p.write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode())
    print(json.dumps({"stages": summary, "changedDistractorRows": list(changed), "sha256": sha(p.read_bytes())}, ensure_ascii=False))


if __name__ == "__main__":
    main(*sys.argv[1:])
