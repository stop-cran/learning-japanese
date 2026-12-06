"""Replay the literal 布/の regression with the pinned native reading selector."""
import hashlib
import json
import os
import struct
import subprocess
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
OUT = F / "b204-native-reading"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
HARNESS = '\nfun main(args: Array<String>) {\n    val tagged = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->\n        val result = mutableListOf<Pair<ReadingCard, List<String>>>()\n        repeat(stream.readInt()) {\n            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)\n            val id = field()\n            val m = checkNotNull(FrontMatter.parse(field())).fields\n            fun list(name: String, fallback: List<String> = emptyList()): List<String> {\n                val value = m[name] ?: return fallback\n                check(value is List<*>)\n                return value.map { check(it is String); it }\n            }\n            check(m["kanji"] == id)\n            val on = list("onyomi")\n            val kun = list("kunyomi")\n            result += ReadingCard(id, on, kun, list("quizOnyomi", on),\n                list("quizKunyomi", kun), list("distractors")) to list("tags")\n        }\n        check(result.distinctBy { it.first.kanji }.size == result.size && stream.read() == -1)\n        result\n    }\n    val all = tagged.map { it.first }\n    val byId = all.associateBy { it.kanji }\n    val starter = tagged.filter { "starter" in it.second }.map { it.first }\n    val n1 = tagged.filter { (_, tags) ->\n        tags.any { it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5") }\n    }.map { it.first }\n    val on = ReadingKind.entries.first { it.name.equals("on", ignoreCase = true) }\n    val kun = ReadingKind.entries.first { it.name.equals("kun", ignoreCase = true) }\n    data class Case(val id: String, val kind: ReadingKind, val prompt: String, val attested: Set<String>)\n    val cases = listOf(\n        Case("佑", on, "ゆう", setOf("ゆう", "う", "たすける", "たすけ")),\n        Case("倖", on, "こう", setOf("こう", "しあわせ", "さいわい", "へつらう")),\n        Case("倭", on, "わ", setOf("わ", "い", "やまと", "したがう")),\n        Case("偲", kun, "しのぶ", setOf("さい", "し", "しのぶ")),\n        Case("匡", on, "きょう", setOf("きょう", "おう", "すくう", "ただす")),\n        Case("叡", on, "えい", setOf("えい", "あきらか", "かしこい"))\n    )\n    var draws = 0\n    var failures = 0\n    var poolCases = 0\n    fun exercise(label: String, target: ReadingCard, kind: ReadingKind, correct: String,\n                 forbidden: Set<String>, pool: List<ReadingCard>) {\n        var hits = 0\n        var witness = ""\n        repeat(64) { seed ->\n            val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = correct))\n            check(q.correctKey == correct && q.options.size == 4)\n            check(q.options.map { it.key }.distinct().size == 4)\n            if (q.options.any { it.key in forbidden && it.key != correct }) {\n                hits++\n                if (witness.isEmpty()) witness = "$seed:" + q.options.joinToString(",") { "${it.key}:${it.label}" }\n            }\n            draws++\n        }\n        failures += hits\n        poolCases++\n        println(listOf("case", label, target.kanji, kind.name, correct, hits, witness).joinToString("\\t"))\n    }\n    for (case in cases) {\n        val target = byId.getValue(case.id)\n        check(target.quizReadings(case.kind).map(ReadingKey::key) == listOf(case.prompt))\n        val inactive = if (case.kind == on) kun else on\n        check(target.quizReadings(inactive).isEmpty())\n        val holders = all.filter { holder ->\n            holder.kanji != case.id && holder.quizReadings(case.kind).any {\n                ReadingKey.key(it) in case.attested - case.prompt\n            }\n        }\n        val pools = listOf("N1" to n1, "All" to all,\n            "Starter+target" to (starter + target).distinctBy { it.kanji }) +\n            holders.map { holder ->\n                "Starter+target+" + holder.kanji to (starter + target + holder).distinctBy { it.kanji }\n            }\n        for ((label, pool) in pools) exercise(label, target, case.kind, case.prompt, case.attested, pool)\n    }\n    val added = cases.map { byId.getValue(it.id) }\n    val baseline = all.filter { card -> cases.none { it.id == card.kanji } }\n    check("只" !in byId)\n    for ((id, prompt) in listOf("但" to "ただし", "徒" to "いたずら", "徒" to "あだ")) {\n        val target = byId.getValue(id)\n        check(prompt in target.quizReadings(kun).map(ReadingKey::key))\n        for ((label, pool) in listOf(\n            "Baseline-All" to baseline, "Current-All" to all,\n            "Baseline-Starter+target" to (starter + target).distinctBy { it.kanji },\n            "Current-Starter+target+six" to (starter + target + added).distinctBy { it.kanji }\n        )) exercise(label, target, kun, prompt, setOf("ただ"), pool)\n    }\n    println(listOf("result", all.size, starter.size, cases.size, poolCases, draws, failures).joinToString("\\t"))\n    check(failures == 0) { "Attested alternatives appeared as wrong options in $failures native draws" }\n}\n'

label = sys.argv[1]
OUT.mkdir(exist_ok=True)
run = OUT / label
run.mkdir(exist_ok=False)
provenance = json.loads((OLD / "provenance.json").read_bytes())
for name, digest in provenance["sha256"].items():
    assert sha((OLD / name).read_bytes()) == digest, name
prefix = (OLD / "derived/Replay.kt").read_text("utf-8")
prefix = prefix[:prefix.index("\nfun main(args: Array<String>) {")]
native_path = OLD / "android/core/src/main/kotlin/io/github/stopcran/kanji/core/reading/KanjiReadings.kt"
native = native_path.read_text("utf-8")
start, end = native.index("/** [on] and [kun]"), native.index("/** One reading card:")
fragment = native[start:end]
assert "data class ReadingCard(" in fragment and "object KanjiReadingQuiz {" in fragment
source = prefix + "\n" + fragment + HARNESS
compiler = OUT / "compiler"
compiler.mkdir(exist_ok=True)
kt, jar = compiler / "Replay.kt", compiler / "harness.jar"
retained_command = json.loads((F / "b200-native-guards/compiler/command.json").read_bytes())
java = Path(retained_command[0])
assert java.is_file()
if not kt.exists():
    kt.write_text(source, "utf-8", newline="\n")
    cache = Path.home() / ".gradle/caches/modules-2/files-2.1"
    deps = [("org.jetbrains.kotlin", f"kotlin-{a}", v) for a, v in (
        ("compiler-embeddable", "2.0.21"), ("stdlib", "2.0.21"), ("script-runtime", "2.0.21"),
        ("reflect", "1.6.10"), ("daemon-embeddable", "2.0.21"))]
    deps += [("org.jetbrains.intellij.deps", "trove4j", "1.0.20200330"),
             ("org.jetbrains.kotlinx", "kotlinx-coroutines-core-jvm", "1.6.4"),
             ("org.jetbrains", "annotations", "13.0")]
    jars = {}
    for group, artifact, version in deps:
        path, = (cache / group / artifact / version).glob(f"*/{artifact}-{version}.jar")
        jars[artifact] = str(path)
    command = [str(java), "-Xmx384m", "-cp", os.pathsep.join(jars.values()),
               "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler", "-no-reflect", "-no-stdlib",
               "-jvm-target", "17", "-classpath", jars["kotlin-stdlib"], "-d", str(jar), str(kt)]
    result = subprocess.run(command, capture_output=True)
    (compiler / "stdout.txt").write_bytes(result.stdout)
    (compiler / "stderr.txt").write_bytes(result.stderr)
    assert result.returncode == 0, result.stderr.decode("utf-8")
    (compiler / "toolchain.json").write_text(json.dumps({
        "command": command, "javaSha256": sha(java.read_bytes()),
        "jars": {name: {"path": path, "sha256": sha(Path(path).read_bytes())}
                 for name, path in jars.items()},
    }, indent=2) + "\n", "utf-8")
assert kt.read_text("utf-8") == source and jar.is_file()
toolchain = json.loads((compiler / "toolchain.json").read_bytes())
assert sha(java.read_bytes()) == toolchain["javaSha256"]
for row in toolchain["jars"].values():
    assert sha(Path(row["path"]).read_bytes()) == row["sha256"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
names = sorted(name for name in manifest["files"] if name.startswith("kanji/") and name.endswith(".md"))
hashes = {}
with (run / "kanji.bin").open("wb") as stream:
    stream.write(struct.pack(">i", len(names)))
    for name in names:
        raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
        hashes[name] = sha(raw)
        assert hashes[name] == manifest["files"][name], name
        for field in (name[6:-3].encode("utf-8"), raw):
            stream.write(struct.pack(">i", len(field)))
            stream.write(field)
command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
           "ReplayKt", str(run / "kanji.bin")]
result = subprocess.run(command, capture_output=True)
(run / "stdout.tsv").write_bytes(result.stdout)
(run / "stderr.txt").write_bytes(result.stderr)
record = {
    "androidRevision": "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07",
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "allKanjiHashes": hashes, "inputSha256": sha((run / "kanji.bin").read_bytes()),
    "retainedProvenanceSha256": sha((OLD / "provenance.json").read_bytes()),
    "nativeFileSha256": sha(native_path.read_bytes()), "nativeFragmentLfSha256": sha(fragment.encode()),
    "retainedPrefixLfSha256": sha(prefix.encode()), "compiledSourceSha256": sha(kt.read_bytes()),
    "compiledJarSha256": sha(jar.read_bytes()), "exitCode": result.returncode,
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    "expectedCase": {"source": "Literal frozen/source reading inventories in b204_native_reading.kt; three retained ただ prompts compare accepted baseline with current six-card inputs. The parked 只 is absent."},
    "limits": [
        "Actual retained c253e650 FrontMatter, ReadingCard and KanjiReadingQuiz on JVM; ReadingCard/selector fragment copied unchanged.",
        "Existing replay prefix includes the disclosed ReadingKind enum and unrelated resource/Room stand-ins.",
        "All current2039 kanji parsed; six selected prompts in N1/All/Starter and every one-holder pool for their literal alternatives, plus three retained prompts before/after,64 Kotlin seeds each.",
        "Not the full KanjiEntity/import/database/UI/Android device path; no arbitrary-pool or linguistic certification.",
        "Reused existing hash-bound Java/Kotlin artifacts; no new dependency download.",
    ],
}
(run / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                               "utf-8", newline="\n")
print(result.stdout.decode("utf-8"))
print(json.dumps({"label": label, "exitCode": result.returncode,
                  "contentVersion": manifest["contentVersion"]}, ensure_ascii=False))
raise SystemExit(result.returncode)
