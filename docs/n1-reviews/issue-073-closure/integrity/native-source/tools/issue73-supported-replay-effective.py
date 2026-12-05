"""Compare two committed word trees through the pinned Android parser, prompt and quiz core."""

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
import zipfile
from pathlib import Path

import witness_n1_support_readings
from witness_n1_support_readings import JRE_SHA, compile_replay, word_declarations


ANDROID = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"
CORE = "core/src/main/kotlin/io/github/stopcran/kanji/core/"
APP = "app/src/main/java/io/github/stopcran/kanji/"
FILES = [CORE + "content/" + f + ".kt" for f in ("FrontMatter", "Models", "ContentParser")]
FILES += [CORE + "words/Words.kt", CORE + "words/TypedAnswer.kt", CORE + "reading/KanjiReadings.kt"]
FILES += [APP + p + ".kt" for p in ("data/Database", "data/SrsMapping", "ui/WordQuizScreen", "ui/WordQuizViewModel")]
FILES += ["app/src/main/res/" + p + "/strings.xml" for p in ("values", "values-ru")]



def fetch(path):
    directory = Path(__file__).parent / "issue73-supported-native-c253e650"
    if not directory.exists():
        directory = Path(__file__).parent.parent / "android"
    records = [row for name in ("retrieval.json", "retrieval-02.json")
               for row in json.loads((directory / name).read_bytes())["files"]]
    row, = [row for row in records if row["path"] == path]
    raw = (directory / path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == row["sha256"]
    assert hashlib.sha1(f"blob {len(raw)}".encode() + bytes([0]) + raw).hexdigest() == row["blob"]
    return path, raw


def one(src, pattern):
    matches = re.findall(pattern, src, re.M | re.S)
    assert len(matches) == 1, (pattern, len(matches))
    return matches[0]


HARNESS = r'''
fun main(args: Array<String>) {
    fun cards(file: String) = java.io.DataInputStream(java.io.File(file).inputStream().buffered()).use { stream ->
        val result = mutableListOf<WordEntity>()
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
            val id = field()
            val parsed = Parser.parseWord("words/$id.md", field())
            val entity = parsed.toEntity("pinned-release")
            check(entity.word == id && entity.tags.splitSep() == parsed.tags)
            result.add(entity)
        }
        check(result.distinctBy { it.word }.size == result.size && stream.read() == -1)
        result
    }
    val targets = mapOf("搾る" to "扌", "絞る" to "糸")
    val base = cards(args[0])
    check(targets.values.none { cue -> base.any { cue in it.tags.splitSep() } })
    val original = base.associateBy { it.word }.mapValues { it.value.toCard() }
    for ((stage, entities) in listOf("before" to base, "after" to cards(args[1]))) {
        check(entities.size == base.size)
        val all = entities.map { it.toCard() }
        val digest = java.security.MessageDigest.getInstance("SHA-256")
        val touchedPairs = mutableSetOf<Pair<String, String>>()
        var correctPrompts = 0
        for ((i, entity) in entities.withIndex()) {
            val id = entity.word
            val target = all[i]
            if (id !in targets) {
                check(entity == base[i])
                continue
            }
            check(entity.copy(typingHint = base[i].typingHint, body = base[i].body) == base[i])
            if (entity.body != base[i].body) {
                val cueNote = Regex("(?m)^\\*\\*Spelling cue:\\*\\* [^\\r\\n]+\\r?\\n\\r?\\n")
                val only = cueNote.findAll(entity.body).single()
                check(only.value.contains(targets.getValue(id)) &&
                    entity.body.removeRange(only.range) == base[i].body)
            }
            val tags = original.getValue(id).tags
            check(target.tags == tags)
            val other = targets.keys.single { it != id }
            val expected = targets.getValue(id)
            for (locale in listOf("en", "ru")) {
                selectedLocale = locale
                val common = promptHint(entity)
                check(common == promptHint(base[i]))
                check(targets.values.none { it in common.split(" · ") })
                val good = entity.typingHint == expected
                if (good) correctPrompts++
                println(listOf("hint", stage, locale, id, entity.title, typingCaption(entity) ?: "", good).joinToString("\t"))
                println(listOf("common", stage, locale, id, common).joinToString("\t"))
            }
            for (candidate in all.filter { it.word != id }) {
                for ((left, right) in listOf(target to candidate, candidate to target)) {
                    if (touchedPairs.add(left.word to right.word))
                        check(score(left, right) == score(original.getValue(left.word), original.getValue(right.word)))
                }
            }
            for ((input, verdict) in listOf(id to TypedVerdict.Exact, other to TypedVerdict.Wrong,
                                             "しぼる" to TypedVerdict.KanaOnly)) {
                val actual = TypedAnswer.grade(input, target, all).verdict
                check(actual == verdict)
                println(listOf("grade", stage, id, input, actual.name).joinToString("\t"))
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
    for s in ("repo", "before", "after", "output"):
        p.add_argument(s)
    p.add_argument("--capture", type=Path, help="Create a new source/evidence ZIP for independent inspection")
    a = p.parse_args()
    if a.capture and a.capture.exists():
        p.error("capture destination already exists")
    git = lambda *s, data=None: subprocess.check_output(["git", "-C", a.repo, *s], input=data)
    versions, components = {}, {}
    for ref in (a.before, a.after):
        assert git("rev-parse", ref + "^{commit}").decode().strip() == ref
        versions[ref] = json.loads(git("show", ref + ":manifest.json"))["contentVersion"]
        components[ref] = {}
        for k, cue in (("搾", "手 (as 扌"), ("絞", "糸 (no. 120), at the left")):
            component = git("show", ref + ":kanji/" + k + ".md")
            assert cue in component.decode()
            components[ref][k] = hashlib.sha256(component).hexdigest()
    assert components[a.before] == components[a.after]
    blobs = dict(fetch(path) for path in FILES)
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
    keys = sorted(set(re.findall(r"R\.string\.(\w+)", tagfn)) | {"word_type_spelling_hint"})
    locales = {}
    for lang, path in zip(("en", "ru"), FILES[-2:]):
        strs = {e.attrib["name"]: "".join(e.itertext()) for e in ET.fromstring(blobs[path]).findall("string")}
        locales[lang] = [strs[k] for k in keys]
    lit = lambda s: json.dumps(s, ensure_ascii=False).replace("$", "\\$")
    resources = ("private object R { object string {\n" + "\n".join(f"const val {k} = {i}" for i, k in enumerate(keys))
                 + "\n} }\nprivate var selectedLocale = \"en\"\nprivate val resources = mapOf(\n"
                 + ",\n".join(lit(lang) + " to listOf(" + ",".join(map(lit, vals)) + ")" for lang, vals in locales.items())
                 + ")\nprivate fun stringResource(id: Int, vararg args: Any) = resources.getValue(selectedLocale)[id].format(*args)")
    type_question = one(screen, r"^private fun TypeQuestion\(.*?^\}")
    assert "WordTypingHint(s.word)" in type_question
    assert len(re.findall(r"^\s+WordTypingHint\(", screen, re.M)) == 1
    common_prompt = one(screen, r"^internal fun WordQuizPrompt\(.*?^\}")
    assert "typingHint" not in common_prompt and "WordTypingHint" not in common_prompt
    typed_hint = one(screen, r"^internal fun WordTypingHint\(.*?^\}")
    assert "val hint = word.typingHint ?: return" in typed_hint
    caption = one(typed_hint, r"^\s+(stringResource\(R\.string\.word_type_spelling_hint, hint\)),")
    typing_caption = ("private fun typingCaption(word: WordEntity): String? {\n"
                      "val hint = word.typingHint ?: return null\nreturn " + caption + "\n}")
    pieces = ["import kotlin.random.Random\nimport java.text.Normalizer",
              "class ContentException(message: String): Exception(message)\nannotation class ColumnInfo(val defaultValue: String)",
              "enum class StudyMode { WordJpEn, WordEnJp, WordReading, WordType, WordPicture, WordToPicture }\nenum class ReadingKind { On, Kun }",
              one(fm, r"^object FrontMatter \{.*?^\}"),
              one(model, r"^data class WordArticle\(.*?^\}"), one(model, r"^data class WordScene\(.*?^\)"),
              "object Parser {\n" + "\n".join([one(parser, r"^    const val MAX_QUIZ_DISTRACTORS = [^\n]+"),
                  one(parser, r"^    const val MAX_TYPING_HINT_CODE_POINTS = [^\n]+"),
                  one(parser, r"^    const val TYPING_HINT_FORBIDDEN = [^\n]+"),
                  one(parser, r"^    private val TYPING_HINT_YAML_NULLS = [^\n]+"),
                  one(parser, r"^    private fun FrontMatter\.Parsed\.wordTypingHint\(.*?^    \}"),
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
              + "\nreturn hint\n}", typing_caption, HARNESS]
    def word_tree(ref):
        return {path: meta.split()[2] for item in git("ls-tree", "-r", "-z", ref, "--", "words").split(b"\0")
                if item.endswith(b".md") for meta, path in [item.split(b"\t", 1)]}

    before, after = word_tree(a.before), word_tree(a.after)
    assert list(before) == list(after)
    changed = [p.decode() for p in before if before[p] != after[p]]
    targets = {"words/搾る.md", "words/絞る.md"}
    assert set(changed) <= targets
    inputs = {}
    tmp = Path(tempfile.mkdtemp(dir=Path.cwd(), prefix="n1-two-cues-"))
    try:
        snapshots = []
        for stage, ref, paths in (("before", a.before, before), ("after", a.after, after)):
            inp = tmp / (stage + ".bin")
            stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(sha + b"\n" for sha in paths.values())))
            articles = {}
            with inp.open("wb") as out:
                out.write(struct.pack(">i", len(paths)))
                for path, sha in paths.items():
                    got, typ, sz = stream.readline().split()
                    assert (got, typ) == (sha, b"blob")
                    raw = stream.read(int(sz))
                    if path.decode() in targets:
                        articles[path.decode()] = hashlib.sha256(raw).hexdigest()
                    for field in (path[6:-3], raw):
                        out.write(struct.pack(">i", len(field)))
                        out.write(field)
                    assert stream.read(1) == b"\n"
                assert not stream.read(1)
            with inp.open("rb") as f:
                inputs[stage] = dict(commit=ref, contentVersion=versions[ref], articles=articles,
                                     wordsTree=git("rev-parse", ref + ":words").decode().strip(),
                                     allWordInputSha256=hashlib.file_digest(f, "sha256").hexdigest())
            snapshots.append(inp)
        cmd = compile_replay(tmp, "\n\n".join(pieces))
        compiled_source = (tmp / "Replay.kt").read_bytes()
        native_stdout = subprocess.check_output([*cmd, *snapshots])
        lines = native_stdout.decode().splitlines()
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
        stage = stages.setdefault(label, {"hints": [], "grades": []})
        if rec == "hint":
            lang, word, title, hint, good = fields
            stage["hints"].append(dict(locale=lang, word=word, title=title, hint=hint, correctCue=good == "true"))
        elif rec == "common":
            locale, word, hint = fields
            stage.setdefault("commonPrompts", []).append(dict(locale=locale, word=word, hint=hint))
        elif rec == "grade":
            word, answer, verdict = fields
            stage["grades"].append(dict(word=word, answer=answer, verdict=verdict))
        else:
            assert rec == "result"
            count, hits, scores, digest = fields
            assert len(stage["hints"]) == 4 and len(stage["grades"]) == 6 and len(before) == int(count)
            stage.update(correctHints=int(hits), directedScoresChecked=int(scores), optionDigest144=digest)
    assert set(stages) == {"before", "after"} and stages["before"]["correctHints"] == 0
    assert stages["before"]["grades"] == stages["after"]["grades"]
    assert stages["before"]["commonPrompts"] == stages["after"]["commonPrompts"]
    assert len({v["optionDigest144"] for v in stages.values()}) == 1
    report = dict(inputs=inputs, changedWordArticles=changed, componentSha256=components[a.after],
                  androidRevision=ANDROID, wordArticles=len(before), temurinZipSha256=JRE_SHA,
                  kotlin="2.0.21", sourceSha256={p: hashlib.sha256(raw).hexdigest() for p, raw in blobs.items()},
                  optionDrawsPerTree="2 words x 3 directions x seeds 0..23, Git filename order",
                  stages=stages, limits="Both stages use complete committed English word articles, with no tag injection. Actual parser, entity mapping, core grading and scoring on JVM; original shared-prompt expression and tag localization plus extracted Type-only caption formatting with pinned en/ru UI resource text. Type-only call placement is separately source-asserted, not Compose execution. Room annotations, exception, unrelated study-mode enum and resource lookup are stand-ins. No Android import transaction, Compose rendering, human legibility, device or content modification.")
    report_bytes = (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode()
    Path(a.output).write_bytes(report_bytes)
    for k, v in stages.items():
        print(k, "correct orthographic hints", v["correctHints"], "/ 4, directed scores invariant", v["directedScoresChecked"], "choice digest", v["optionDigest144"])
    if stages["after"]["correctHints"] != 4:
        raise SystemExit("Committed candidate does not distinguish both spellings in both locales")
    assert set(changed) == targets
    if a.capture:
        files = {"android/" + p: b for p, b in blobs.items()}
        files["android/LICENSE"] = fetch("LICENSE")[1]
        for name in ("retrieval.json", "retrieval-02.json"):
            directory = Path(__file__).parent / "issue73-supported-native-c253e650"
            if not directory.exists():
                directory = Path(__file__).parent.parent / "android"
            files["android/" + name] = (directory / name).read_bytes()
        files.update({"tools/issue73-supported-replay-effective.py": Path(__file__).read_bytes(),
                      "tools/issue73_supported_replay.py": (Path(__file__).parent / "issue73_supported_replay.py").read_bytes(),
                      "tools/witness_n1_support_readings.py": Path(witness_n1_support_readings.__file__).read_bytes(),
                      "derived/Replay.kt": compiled_source, "result/native-stdout.tsv": native_stdout,
                      "result/native-report.json": report_bytes})
        for stage, ref in (("before", a.before), ("after", a.after)):
            for path in targets:
                files[f"inputs/{stage}/{path}"] = git("show", ref + ":" + path)
        provenance = dict(
            androidSource=f"https://github.com/stop-cran/kanji-cards-android/tree/{ANDROID}",
            license="Raw Android sources and their derived Replay.kt: Apache-2.0; see android/LICENSE.",
            generated="derived/Replay.kt is the assembled source actually passed to K2JVMCompiler; "
                      "the original component sources are unmodified under android/.",
            command=f"python -B tools/issue73-supported-replay-effective.py CONTENT_REPO {a.before} {a.after} OUT.json",
            requirements="Git and authenticated gh; Python 3.11+ and PyYAML; the Gradle jars and pinned "
                         "Temurin 17 archive identified by the included compiler helper. Run in a scratch directory.",
            wordInputs=inputs, sha256={k: hashlib.sha256(v).hexdigest() for k, v in sorted(files.items())})
        files["provenance.json"] = (json.dumps(provenance, indent=2, ensure_ascii=False) + "\n").encode()
        with zipfile.ZipFile(a.capture, "x") as z:
            for name, data in sorted(files.items()):
                z.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED)
        print("Source and result capture:", len(files), "files;", hashlib.sha256(a.capture.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
