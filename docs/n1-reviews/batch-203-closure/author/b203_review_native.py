"""Bound B203 review witnesses using the retained Android JVM extraction."""
import argparse
import hashlib
import json
import os
import re
import struct
import subprocess
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
BOUNDARY = F / "b203-production-boundary-c253e650"
ANDROID = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"

TYPING = r'''
fun main(args: Array<String>) {
    val entities = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        val result = mutableListOf<WordEntity>()
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
            val id = field()
            val parsed = Parser.parseWord("words/$id.md", field())
            val entity = parsed.toEntity("b203-review")
            check(entity.word == id && entity.tags.splitSep() == parsed.tags)
            result.add(entity)
        }
        check(result.distinctBy { it.word }.size == result.size && stream.read() == -1)
        result
    }
    val target = entities.single { it.word == "五" }
    val cards = entities.map { it.toCard() }
    check(cards.none { it.word == "伍" })
    for ((input, expected) in listOf(
        "五" to TypedVerdict.Exact, "伍" to TypedVerdict.Wrong,
        "ご" to TypedVerdict.KanaOnly, "5" to TypedVerdict.Wrong,
    )) {
        val actual = TypedAnswer.grade(input, target.toCard(), cards).verdict
        println(listOf("grade", input, actual, expected).joinToString("\t"))
        check(actual == expected)
    }
    var missing = 0
    for (locale in listOf("en", "ru")) {
        selectedLocale = locale
        val typed = typingCaption(target)
        val shared = promptHint(target)
        println(listOf("prompt", locale, target.title, typed ?: "<absent>", shared).joinToString("\t"))
        check(shared == "number") { "A spelling cue leaked into the shared choice prompt" }
        check(WordQuizBuilder.label(target.toCard(), WordDirection.JpToEn) == "five")
        check(WordQuizBuilder.label(target.toCard(), WordDirection.EnToJp) == "五 (ご)")
        if (typed.isNullOrBlank()) missing++
    }
    println(listOf("result", entities.size, 4, 2, missing).joinToString("\t"))
    check(missing == 0) { "Five needs a dedicated Type spelling cue: 伍 is rejected, but $missing locale captions omit the cue" }
}
'''

READING = r'''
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
'''


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("typing", "reading"))
    parser.add_argument("label")
    args = parser.parse_args()
    assert re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.label)
    run = F / "b203-review-native" / args.case / args.label
    run.mkdir(parents=True, exist_ok=False)
    provenance = json.loads((OLD / "provenance.json").read_bytes())
    for name, expected in provenance["sha256"].items():
        assert digest(OLD.joinpath(*name.split("/")).read_bytes()) == expected, name
    retained = (OLD / "derived" / "Replay.kt").read_text("utf-8")
    prefix = retained[:retained.index("\nfun main(args: Array<String>) {")]
    source = prefix
    boundary_files = {}
    if args.case == "reading":
        for receipt in ("retrieval.json", "retrieval-02.json"):
            record = json.loads((BOUNDARY / receipt).read_bytes())
            assert record["androidRevision"] == ANDROID
            for row in record["files"]:
                assert digest(BOUNDARY.joinpath(*row["path"].split("/")).read_bytes()) == row["sha256"]
                boundary_files[row["path"]] = row["sha256"]
        native = (OLD / "android" / "core" / "src" / "main" / "kotlin" / "io" / "github" /
                  "stopcran" / "kanji" / "core" / "reading" / "KanjiReadings.kt").read_text("utf-8")
        fragment = native[native.index("/** [on] and [kun]"):native.index("/** One reading card:")]
        stacks = (BOUNDARY / "core" / "src" / "main" / "kotlin" / "io" / "github" /
                  "stopcran" / "kanji" / "core" / "srs" / "Stacks.kt").read_text("utf-8")
        assert stacks.startswith("package io.github.stopcran.kanji.core.srs\n")
        source += "\n" + fragment + "\n" + stacks.split("\n", 1)[1]
    source += "\n" + (TYPING if args.case == "typing" else READING)
    compiler = run.parent / ("compiler-" + digest(source.encode())[:12])
    compiler.mkdir(exist_ok=True)
    kt, jar = compiler / "Replay.kt", compiler / "harness.jar"
    toolchain_path = F / "b203-native-reading" / "compiler" / "toolchain.json"
    toolchain = json.loads(toolchain_path.read_bytes())
    java = Path(toolchain["command"][0])
    assert digest(java.read_bytes()) == toolchain["javaSha256"]
    for row in toolchain["jars"].values():
        assert digest(Path(row["path"]).read_bytes()) == row["sha256"]
    if not kt.exists():
        kt.write_text(source, "utf-8", newline="\n")
        command = list(toolchain["command"])
        assert command[-3] == "-d"
        command[-2:] = [str(jar), str(kt)]
        compiled = subprocess.run(command, capture_output=True)
        (compiler / "stdout.txt").write_bytes(compiled.stdout)
        (compiler / "stderr.txt").write_bytes(compiled.stderr)
        (compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
        assert compiled.returncode == 0, compiled.stderr.decode("utf-8")
    assert kt.read_text("utf-8") == source and jar.is_file()
    manifest_raw = (ROOT / "manifest.json").read_bytes()
    manifest = json.loads(manifest_raw)
    folder = "words" if args.case == "typing" else "kanji"
    names = sorted(n for n in manifest["files"] if n.startswith(folder + "/") and n.endswith(".md"))
    hashes = {}
    with (run / "inputs.bin").open("wb") as stream:
        stream.write(struct.pack(">i", len(names)))
        for name in names:
            raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
            hashes[name] = digest(raw)
            assert hashes[name] == manifest["files"][name], name
            for field in (name[len(folder) + 1:-3].encode(), raw):
                stream.write(struct.pack(">i", len(field)))
                stream.write(field)
    hash_raw = (json.dumps(hashes, ensure_ascii=False, indent=2) + "\n").encode()
    (run / "input-hashes.json").write_bytes(hash_raw)
    command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
               "-cp", os.pathsep.join((str(jar), toolchain["jars"]["kotlin-stdlib"]["path"])),
               "ReplayKt", str(run / "inputs.bin")]
    result = subprocess.run(command, capture_output=True)
    (run / "stdout.tsv").write_bytes(result.stdout)
    (run / "stderr.txt").write_bytes(result.stderr)
    report = {
        "case": args.case, "androidRevision": ANDROID,
        "observedHead": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "uncommittedChangesIncluded": bool(subprocess.check_output(["git", "status", "--porcelain"]).strip()),
        "contentVersion": manifest["contentVersion"], "manifestSha256": digest(manifest_raw),
        "inputFiles": len(names), "inputHashesSha256": digest(hash_raw),
        "binaryInputSha256": digest((run / "inputs.bin").read_bytes()),
        "retainedProvenanceSha256": digest((OLD / "provenance.json").read_bytes()),
        "unchangedRetainedPrefixLfSha256": digest(prefix.encode()), "boundaryFiles": boundary_files,
        "compiledSourceSha256": digest(kt.read_bytes()), "compiledJarSha256": digest(jar.read_bytes()),
        "toolchainRecordSha256": digest(toolchain_path.read_bytes()),
        "stdoutSha256": digest(result.stdout), "stderrSha256": digest(result.stderr),
        "exitCode": result.returncode,
        "limits": [
            "Retained c253e650 native extraction with its disclosed compile-only Room/resource/study stand-ins.",
        ] + ([
            "Typing executes Parser, entity/card mapping, TypedAnswer and extracted caption/shared-hint expressions, not Compose or a device.",
            "The dedicated TypeQuestion caller and shared WordQuizPrompt separation are source-traced, not a UI runtime test.",
        ] if args.case == "typing" else [
            "Reading executes FrontMatter, ReadingCard, Stacks and KanjiReadingQuiz. Kanji entities are projected from valid headers.",
            "ReadingData, ViewModel and Padding control flow is source-traced, not a full database/queue/import execution.",
            "Availability proof is conditional on this complete valid content snapshot and the pinned standard stack routes.",
            "The reduced 伍+伊 selector counterexample is preserved; arbitrary custom or damaged content is not certified.",
            "For 供 the four native random choices are exhausted; the first three curated providers fill all wrong slots before any padding candidates.",
        ]),
    }
    (run / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
    print(result.stdout.decode("utf-8"), end="")
    if result.stderr:
        print(result.stderr.decode("utf-8"), end="")
    print(json.dumps({"case": args.case, "label": args.label, "exitCode": result.returncode,
                      "contentVersion": manifest["contentVersion"]}))
    raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
