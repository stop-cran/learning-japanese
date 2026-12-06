"""Replay the source-attested Hiei alternative through the actual word selector."""
from pathlib import Path
import hashlib
import json
import os
import struct
import subprocess
import sys

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "e89a4bad066755c911e20b73a579fd5e21396e9d"
OUT = F / "b204-integration-hiei-alternative-v1"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def section(text, start, end):
    assert text.count(start) == text.count(end) == 1
    return text[text.index(start):text.index(end)]


HARNESS = r'''
fun main(args: Array<String>) {
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
        fun fields(): List<String> = List(stream.readInt()) { field() }
        val result = List(stream.readInt()) {
            WordCard(field(), field(), field(), field().ifEmpty { null },
                fields(), fields(), stream.readInt().takeIf { it >= 0 },
                fields(), fields(), field().ifEmpty { null })
        }
        check(result.distinctBy { it.word }.size == result.size && stream.read() == -1)
        result
    }
    val byWord = all.associateBy { it.word }
    val target = byWord.getValue("比叡山")
    check(target.reading == "ひえいざん" && target.kanji == listOf("比", "叡", "山"))
    val alternate = "ひえいさん"
    val generated = ReadingOptions.mutations(target.reading)
    println(listOf("mutations", target.reading, generated.joinToString(",")).joinToString("\t"))
    var violations = 0
    val pools = listOf("All+candidate-Hiei-alternative" to all,
        "Custom+target+camera+hotel" to listOf(target, byWord.getValue("カメラ"), byWord.getValue("ホテル")))
    for ((name, pool) in pools) {
        var hits = 0
        var example = ""
        repeat(64) { seed ->
            val options = ReadingOptions.build(target, pool, Random(seed))
            check(options.size == 4 && options.map { it.word }.distinct().size == 4)
            check(options.any { it.word == target.reading })
            if (options.any { it.word == alternate && it.word != target.reading }) {
                hits++
                if (example.isEmpty()) example = "$seed:" + options.joinToString(",") { "${it.word}:${it.label}" }
            }
        }
        violations += hits
        println(listOf("case", name, target.reading, alternate, 64, hits, example).joinToString("\t"))
    }
    println(listOf("result", all.size, pools.size, pools.size * 64, violations).joinToString("\t"))
    check(violations == 0) { "Attested Hiei alternative offered as a wrong-option key: $violations" }
}
'''


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists(), "Keep the original probe immutable"
source_record = json.loads((F / "b204-current-words-source-v1.json").read_bytes())
raw_source = (F / "b204-current-Words.kt").read_bytes()
assert sha(raw_source) == source_record["sha256"]
assert source_record["sameAsRetainedB192"]
text = raw_source.decode("utf-8").replace("\r\n", "\n")
pieces = [
    section(text, "data class WordCard(", "/** Ask for a separate reading"),
    section(text, "fun hasReadingToLearn(", "/** A first meaning question"),
    section(text, "data class WordOption(", "/**\n * Builds answer options"),
    section(text, "object ReadingOptions {", "/**\n * Decides when to offer"),
]
assert "if (direction == WordDirection.Reading) return ReadingOptions.build(target, all, random, count)" in text
native_source = "import kotlin.random.Random\n\n" + "\n".join(pieces) + HARNESS
tool_record = F / "b203-native-reading" / "compiler" / "toolchain.json"
toolchain = json.loads(tool_record.read_bytes())
java = Path(toolchain["command"][0])
assert sha(java.read_bytes()) == toolchain["javaSha256"]
for row in toolchain["jars"].values():
    assert sha(Path(row["path"]).read_bytes()) == row["sha256"]
OUT.mkdir()
compiler = OUT / "compiler"
compiler.mkdir()
kt, jar = compiler / "Replay.kt", compiler / "harness.jar"
kt.write_text(native_source, "utf-8", newline="\n")
command = toolchain["command"][:toolchain["command"].index("-d")]
command += ["-d", str(jar), str(kt)]
compiled = subprocess.run(command, capture_output=True)
(compiler / "stdout.txt").write_bytes(compiled.stdout)
(compiler / "stderr.txt").write_bytes(compiled.stderr)
(compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
assert compiled.returncode == 0, compiled.stderr.decode("utf-8")

manifest_bytes = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
inputs, fixture_inputs, cards = {}, {}, []
names = sorted(name for name in manifest["files"]
               if name.startswith("words/") and name.endswith(".md") and name != "words/叡知.md")
assert len(names) == 5800
for name in names:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name], name
    inputs[name] = sha(raw)
    cards.append(yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1]))
fixtures = [F / "b204-draft-v1" / "words" / "比叡山.md"]
assert len(fixtures) == 1
for path in fixtures:
    name = "words/" + path.name
    assert name not in manifest["files"]
    raw = path.read_bytes()
    fixture_inputs[name] = sha(raw)
    cards.append(yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1]))
with (OUT / "words.bin").open("wb") as stream:
    def integer(value):
        stream.write(struct.pack(">i", value))

    def field(value):
        assert isinstance(value, str)
        raw = value.encode("utf-8")
        integer(len(raw))
        stream.write(raw)

    def fields(values):
        assert isinstance(values, list)
        integer(len(values))
        for value in values:
            field(value)

    integer(len(cards))
    for card in cards:
        for key in ("word", "reading", "title", "type"):
            field(card.get(key) or "")
        for key in ("kanji", "tags"):
            fields(card.get(key, []))
        integer(card.get("jlpt", -1))
        for key in ("quiz_exclusions", "quiz_distractors"):
            fields(card.get(key, []))
        field(card.get("image") or "")
command = [
    str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
    "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
    "ReplayKt", str(OUT / "words.bin"),
]
result = subprocess.run(command, capture_output=True)
(OUT / "stdout.tsv").write_bytes(result.stdout)
(OUT / "stderr.txt").write_bytes(result.stderr)
assert not subprocess.check_output(["git", "status", "--porcelain"])
record = {
    "status": "private-unpublished-fixture-probe",
    "contentSnapshot": BASE, "acceptedBase": "455662043a617ef047ef35e0768751acd1770fbe", "selectionBase": "46ef1be9ba5f64e828dbd90c276537193a7894f1", "excludedCandidate": "words/叡知.md", "sourceRecord": source_record,
    "manifestSha256": sha(manifest_bytes), "contentVersion": manifest["contentVersion"],
    "candidateWordHashes": inputs, "privateFixtureHashes": fixture_inputs,
    "inputSha256": sha((OUT / "words.bin").read_bytes()),
    "sourceFragmentsLfSha256": [sha(piece.encode()) for piece in pieces],
    "compiledSourceSha256": sha(kt.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainRecordSha256": sha(tool_record.read_bytes()),
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    "exitCode": result.returncode,
    "expected": {
        "primary": "ひえいざん", "validAlternative": "ひえいさん",
        "publisher": "精選版 日本国語大辞典",
        "url": "https://kotobank.jp/word/比叡山-118873",
        "heading": "ひえい‐ざん【比叡山】",
        "shortClause": "「ひえいさん」とも",
        "qualification": "The alternate comes from the actual Nikkoku section, not Digital Daijisen or the pinned JMdict primary.",
    },
    "limits": [
        "Actual current Words.kt WordCard, hasReadingToLearn, WordOption and ReadingOptions source slices; package/import relocation only.",
        "WordQuizBuilder delegates the reading direction directly to this exact ReadingOptions.build function.",
        "WordCard fields were serialized from YAML metadata by Python; not a native parser/import/entity/database reproduction.",
        "All5800 word inputs from the exact review candidate except 叡知, plus the retained private 比叡山 fixture; a hypothetical priority alternative, not a published collection.",
        "64 Kotlin seeds in the complete candidate pool and one deliberately small fixture pool, not exhaustive random reachability.",
        "No app UI, Android runtime, phone, font or installed-app grading test.",
    ],
}
(OUT / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                "utf-8", newline="\n")
print(result.stdout.decode("utf-8"), end="")
print(json.dumps({"exitCode": result.returncode, "published": False}, ensure_ascii=False))
raise SystemExit(result.returncode)
