"""Replay the literal 伍/い regression with the pinned native reading selector."""
import hashlib
import json
import os
import struct
import subprocess
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
OUT = F / "b203-native-reading"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
HARNESS = r'''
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
    val starter = tagged.filter { "starter" in it.second }.map { it.first }
    val n1 = tagged.filter { (_, tags) -> tags.any { it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5") } }.map { it.first }
    val onKind = ReadingKind.entries.first { it.name.equals("on", ignoreCase = true) }
    val holders = all.filter { card ->
        card.kanji != target.kanji && card.quizReadings(onKind).any { ReadingKey.key(it) == "い" }
    }
    check(holders.any { it.kanji == "伊" })
    val pools = listOf("N1" to n1, "All" to all, "Starter+伍" to (starter + target)) +
        holders.map { holder -> ("Starter+伍+" + holder.kanji) to
            (starter + target + holder).distinctBy { it.kanji } }
    var draws = 0
    var failures = 0
    for ((label, pool) in pools) for (kind in ReadingKind.entries) {
        for (raw in target.quizReadings(kind)) {
            val correct = ReadingKey.key(raw)
            var hits = 0
            var witness = ""
            repeat(64) { seed ->
                val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = correct))
                check(q.correctKey == correct && q.options.size == 4)
                check(q.options.map { it.key }.distinct().size == 4)
                if (q.options.any { it.key in setOf("い", "いつ") && it.key != correct }) {
                    hits++
                    witness = "$seed:" + q.options.joinToString(",") { "${it.key}:${it.label}" }
                }
                draws++
            }
            failures += hits
            println(listOf("case", label, kind.name, raw, hits, witness).joinToString("\t"))
        }
    }
    println(listOf("result", all.size, starter.size, pools.size, draws, failures).joinToString("\t"))
    check(failures == 0) { "Attested 伍/い appeared as a wrong option in $failures native draws" }
}
'''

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
    "expectedCase": {"target": "伍", "neverWrongKeys": ["い", "いつ"], "source": "JMdict1268060 unrestricted alternate readings; conservative non-name inventory, not new teaching"},
    "limits": [
        "Actual retained c253e650 FrontMatter, ReadingCard and KanjiReadingQuiz on JVM; ReadingCard/selector fragment copied unchanged.",
        "Existing replay prefix includes the disclosed ReadingKind enum and unrelated resource/Room stand-ins.",
        "All shipped kanji parsed; one selected 伍 prompt in N1/All/Starter and each Starter-plus-one-イ-holder pool, 64 Kotlin seeds each.",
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
