"""Replay two spelling cues from real card bytes through the pinned Android parser and quiz core."""

import argparse
import base64
import concurrent.futures
import hashlib
import io
import json
import re
import shutil
import struct
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from witness_n1_support_readings import JRE_SHA, compile_replay, word_declarations


ANDROID = "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5"
CORE = "core/src/main/kotlin/io/github/stopcran/kanji/core/"
APP = "app/src/main/java/io/github/stopcran/kanji/"
FILES = [CORE + "content/" + f + ".kt" for f in ("FrontMatter", "Models", "ContentParser")]
FILES += [CORE + "words/Words.kt", CORE + "words/TypedAnswer.kt", CORE + "reading/KanjiReadings.kt"]
FILES += [APP + p + ".kt" for p in ("data/Database", "data/SrsMapping", "ui/WordQuizScreen", "ui/WordQuizViewModel")]
FILES += ["app/src/main/res/" + p + "/strings.xml" for p in ("values", "values-ru")]


def fetch(path):
    endpoint = "repos/stop-cran/kanji-cards-android/contents/" + path + "?ref=" + ANDROID
    r = json.loads(subprocess.check_output(["gh", "api", endpoint]))
    raw = base64.b64decode(r["content"])
    assert r["path"] == path and hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == r["sha"]
    return path, raw


def one(src, pattern):
    matches = re.findall(pattern, src, re.M | re.S)
    assert len(matches) == 1, (pattern, len(matches))
    return matches[0]


HARNESS = r'''
fun main(args: Array<String>) {
    val raw = linkedMapOf<String, String>()
    java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
            val name = field()
            check(raw.put(name, field()) == null)
        }
        check(stream.read() == -1)
    }
    val targets = mapOf("搾る" to "扌", "絞る" to "糸")
    fun cards(cues: Map<String, String>) = raw.map { (id, original) ->
        val source = cues[id]?.let { cue ->
            val line = Regex("(?m)^tags: \\[[^\\r\\n\\]]*\\]").findAll(original).single()
            original.replaceRange(line.range, line.value.dropLast(1) + ", " + cue + "]")
        } ?: original
        val parsed = Parser.parseWord("words/$id.md", source)
        val entity = parsed.toEntity("pinned-release")
        check(entity.word == id && entity.tags.splitSep() == parsed.tags)
        entity
    }
    val base = cards(emptyMap())
    check(targets.values.none { cue -> base.any { cue in it.tags.splitSep() } })
    val original = base.associateBy { it.word }.mapValues { it.value.toCard() }
    for ((stage, cues) in listOf("published" to emptyMap(), "one-sided" to mapOf("搾る" to "扌"),
            "two-sided" to targets, "swapped-control" to mapOf("搾る" to "糸", "絞る" to "扌"))) {
        val entities = if (stage == "published") base else cards(cues)
        val all = entities.map { it.toCard() }
        val digest = java.security.MessageDigest.getInstance("SHA-256")
        val touchedPairs = mutableSetOf<Pair<String, String>>()
        var correctPrompts = 0
        for ((i, entity) in entities.withIndex()) {
            check(entity.copy(tags = base[i].tags) == base[i])
            val id = entity.word
            val target = all[i]
            check(target.tags == original.getValue(id).tags + listOfNotNull(cues[id]))
            if (id !in targets) continue
            val other = targets.keys.single { it != id }
            val expected = targets.getValue(id)
            for (locale in listOf("en", "ru")) {
                selectedLocale = locale
                val labels = promptHint(entity).split(" · ")
                val good = labels.count { it == expected } == 1 && targets.getValue(other) !in labels
                if (good) correctPrompts++
                println(listOf("hint", stage, locale, id, entity.title, labels.joinToString(" · "), good).joinToString("\t"))
            }
            for (candidate in all.filter { it.word != id }) {
                for ((left, right) in listOf(target to candidate, candidate to target)) {
                    if (touchedPairs.add(left.word to right.word))
                        check(score(left, right) == score(original.getValue(left.word), original.getValue(right.word)))
                }
            }
            for ((input, verdict) in listOf(id to TypedVerdict.Exact, other to TypedVerdict.Wrong,
                                             "しぼる" to TypedVerdict.KanaOnly)) {
                check(TypedAnswer.grade(input, target, all).verdict == verdict)
            }
            for (direction in listOf(WordDirection.JpToEn, WordDirection.EnToJp, WordDirection.Reading)) {
                repeat(24) { seed ->
                    val opts = WordQuizBuilder.options(target, all, direction, Random(seed))
                    check(opts.size == 4 && opts.map { it.word }.distinct().size == 4)
                    if (direction != WordDirection.Reading) check(opts.any { it.word == id } && opts.none { it.word == other })
                    digest.update((opts.joinToString("\u001e") { "${it.word}\u001f${it.label}" } + "\n").toByteArray())
                }
            }
        }
        check(touchedPairs.size == 4 * all.size - 6)
        println(listOf("result", stage, all.size, correctPrompts, touchedPairs.size,
            digest.digest().joinToString("") { "%02x".format(it) }).joinToString("\t"))
    }
}
'''


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for s in ("repo", "commit", "output"):
        p.add_argument(s)
    a = p.parse_args()
    git = lambda *s, data=None: subprocess.check_output(["git", "-C", a.repo, *s], input=data)
    assert git("rev-parse", a.commit + "^{commit}").decode().strip() == a.commit
    for k, cue in (("搾", "手 (as 扌"), ("絞", "糸 (no. 120), at the left")):
        assert cue in git("show", a.commit + ":kanji/" + k + ".md").decode()
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        blobs = dict(pool.map(fetch, FILES))
    code = {Path(p).stem: v.decode("utf-8-sig").replace("\r\n", "\n") for p, v in blobs.items() if p.endswith(".kt")}
    fm, model, parser = (code[k] for k in ("FrontMatter", "Models", "ContentParser"))
    db, mapping, screen, vm = (code[k] for k in ("Database", "SrsMapping", "WordQuizScreen", "WordQuizViewModel"))
    words = code["Words"]
    assert 'WordQuizPrompt(s.word, WordDirection.Type, s.font, big = true)' in screen
    assert 'WordQuizPrompt(s.word, s.direction, s.font, big = true,' in screen
    assert ('val wordFirst = direction == WordDirection.JpToEn || direction == WordDirection.Reading || direction.usesPictures'
            '\n    if (wordFirst || !big)') in screen
    assert 'Text(hint,' in screen and 'record(a.word.word, result.grade, null)' in vm
    tagfn = one(screen, r"^private fun localizedWordPromptTag\(.*?^\}")
    assert 'else -> return tag' in tagfn and '"糸" ->' not in tagfn and '"扌" ->' not in tagfn
    keys = sorted(set(re.findall(r"R\.string\.(\w+)", tagfn)))
    locales = {}
    for lang, path in zip(("en", "ru"), FILES[-2:]):
        strs = {e.attrib["name"]: "".join(e.itertext()) for e in ET.fromstring(blobs[path]).findall("string")}
        locales[lang] = [strs[k] for k in keys]
    lit = lambda s: json.dumps(s, ensure_ascii=False).replace("$", "\\$")
    resources = ("private object R { object string {\n" + "\n".join(f"const val {k} = {i}" for i, k in enumerate(keys))
                 + "\n} }\nprivate var selectedLocale = \"en\"\nprivate val resources = mapOf(\n"
                 + ",\n".join(lit(lang) + " to listOf(" + ",".join(map(lit, vals)) + ")" for lang, vals in locales.items())
                 + ")\nprivate fun stringResource(id: Int) = resources.getValue(selectedLocale)[id]")
    pieces = ["import kotlin.random.Random\nimport java.text.Normalizer",
              "class ContentException(message: String): Exception(message)\nannotation class ColumnInfo(val defaultValue: String)",
              "enum class StudyMode { WordJpEn, WordEnJp, WordReading, WordType, WordPicture, WordToPicture }\nenum class ReadingKind { On, Kun }",
              one(fm, r"^object FrontMatter \{.*?^\}"),
              one(model, r"^data class WordArticle\(.*?^\}"), one(model, r"^data class WordScene\(.*?^\)"),
              "object Parser {\n" + "\n".join([one(parser, r"^    const val MAX_QUIZ_DISTRACTORS = [^\n]+"),
                  one(parser, r"^    val IMAGE_PATH = [^\n]+"), one(parser, r"^    fun parseWord\(.*?^    \}"),
                  one(parser, r"^    private fun Map<String, Any>\.str\([^\n]+"),
                  one(parser, r"^    private fun FrontMatter\.Parsed\.wordJlpt\(.*?^    \}"),
                  one(parser, r"^    private fun FrontMatter\.Parsed\.wordIdList\(.*?^    \}"),
                  one(parser, r"^    private fun FrontMatter\.Parsed\.wordDeclaration\(.*?^    \}"),
                  one(parser, r'^    @Suppress\("UNCHECKED_CAST"\)\n    private fun Map<String, Any>\.list\(.*?^    \}')]) + "\n}",
              one(db, r"^const val SEP = [^\n]+"), one(db, r"^fun List<String>\.joinSep\([^\n]+"),
              one(db, r"^fun String\.splitSep\([^\n]+"), one(db, r"^data class WordEntity\(.*?^\)"),
              one(mapping, r"^fun WordArticle\.toEntity\(.*?^\)"), one(mapping, r"^fun WordEntity\.toCard\(.*?^\)"),
              one(words, r"^enum class WordDirection\(.*?^\}"), one(code["KanjiReadings"], r"^object ReadingKey \{.*?^\}"),
              word_declarations(words), one(words, r"^object WordQuizBuilder \{.*?^\}"),
              one(words, r"^    private fun score\(target: WordCard, c: WordCard\) =\n[^\n]+\n[^\n]+").strip(),
              code["TypedAnswer"][code["TypedAnswer"].index("enum class TypedVerdict"):],
              one(screen, r"^private val originTags = [^\n]+"), resources, tagfn,
              "private fun promptHint(word: WordEntity): String {\n" + one(screen, r"        val hint = [^\n]+\n            \.distinct\(\)[^\n]+")
              + "\nreturn hint\n}", HARNESS]
    paths = [(path, meta.split()[2]) for item in git("ls-tree", "-r", "-z", a.commit, "--", "words").split(b"\0")
             if item.endswith(b".md") for meta, path in [item.split(b"\t", 1)]]
    stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(sha + b"\n" for _, sha in paths)))
    tmp = Path(tempfile.mkdtemp(dir=Path.cwd(), prefix="n1-two-cues-"))
    try:
        inp = tmp / "articles.bin"
        with inp.open("wb") as out:
            out.write(struct.pack(">i", len(paths)))
            for path, sha in paths:
                got, typ, sz = stream.readline().split()
                assert (got, typ) == (sha, b"blob")
                for field in (path[6:-3], stream.read(int(sz))):
                    out.write(struct.pack(">i", len(field)))
                    out.write(field)
                assert stream.read(1) == b"\n"
            assert not stream.read(1)
        cmd = compile_replay(tmp, "\n\n".join(pieces))
        lines = subprocess.check_output([*cmd, inp]).decode().splitlines()
    finally:
        for attempt in range(5):
            try:
                shutil.rmtree(tmp)
                break
            except PermissionError:
                if attempt == 4:
                    raise
                time.sleep(0.5 * (attempt + 1))
    stages = {}
    for line in lines:
        rec, label, *fields = line.split("\t")
        stage = stages.setdefault(label, {"hints": []})
        if rec == "hint":
            lang, word, title, hint, good = fields
            stage["hints"].append(dict(locale=lang, word=word, title=title, hint=hint, correctCue=good == "true"))
        else:
            assert rec == "result"
            count, hits, scores, digest = fields
            assert len(stage["hints"]) == 4 and len(paths) == int(count)
            stage.update(correctHints=int(hits), directedScoresChecked=int(scores), optionDigest144=digest)
    assert {k: v["correctHints"] for k, v in stages.items()} == {"published": 0, "one-sided": 2, "two-sided": 4, "swapped-control": 0}
    assert len({v["optionDigest144"] for v in stages.values()}) == 1
    report = dict(commit=a.commit, androidRevision=ANDROID, wordArticles=len(paths), temurinZipSha256=JRE_SHA,
                  kotlin="2.0.21", sourceSha256={p: hashlib.sha256(raw).hexdigest() for p, raw in blobs.items()},
                  stages=stages, limits="Actual parser, entity mapping, core grading and scoring on JVM; original hint expression and tag localization with pinned resource text. Room annotations, exception, unrelated study-mode enum and resource lookup are stand-ins. No Android import transaction, Compose rendering, human legibility, device or content modification.")
    Path(a.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for k, v in stages.items():
        print(k, "correct orthographic hints", v["correctHints"], "/ 4, directed scores invariant", v["directedScoresChecked"], "choice digest", v["optionDigest144"])


if __name__ == "__main__":
    main()
