"""Replay B201's authored guard cases through the pinned Android parser and selector."""
import argparse
import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
OUT = F / "b201-native-guards"
ANDROID = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"
sha = lambda value: hashlib.sha256(value).hexdigest()

HARNESS = r'''
fun main(args: Array<String>) {
    val all = java.io.DataInputStream(java.io.File(args[0]).inputStream().buffered()).use { stream ->
        val result = mutableListOf<WordCard>()
        repeat(stream.readInt()) {
            fun field(): String = ByteArray(stream.readInt()).also(stream::readFully).toString(Charsets.UTF_8)
            val id = field()
            val parsed = Parser.parseWord("words/$id.md", field())
            val entity = parsed.toEntity("b200-witness")
            check(entity.word == id && entity.tags.splitSep() == parsed.tags)
            result.add(entity.toCard())
        }
        check(result.distinctBy { it.word }.size == result.size && stream.read() == -1)
        result
    }
    val byWord = all.associateBy { it.word }
    val pairs = java.io.File(args[1]).readLines(Charsets.UTF_8).map { it.split('\t') }
    val failures = mutableListOf<String>()
    var partialDraws = 0
    for ((a, b) in pairs) {
        for ((target, forbidden) in listOf(a to b, b to a)) {
            val pool = listOf(target, forbidden, "カメラ", "ホテル").map(byWord::getValue)
            for (direction in listOf(WordDirection.JpToEn, WordDirection.EnToJp)) {
                var hits = 0
                val labels = mutableSetOf<String>()
                repeat(16) { seed ->
                    val opts = WordQuizBuilder.options(byWord.getValue(target), pool, direction, Random(seed))
                    check(opts.map { it.word }.distinct().size == opts.size)
                    check(opts.map { it.label }.distinct().size == opts.size)
                    check(opts.any { it.word == target } && opts.size in 3..4)
                    if (opts.any { it.word == forbidden }) hits++
                    labels.add(opts.joinToString(" | ") { "${it.word}:${it.label}" })
                    partialDraws++
                }
                println(listOf("pair", target, forbidden, direction.name, hits,
                    labels.first()).joinToString("\t"))
                if (hits != 0) failures.add("$target/$forbidden/${direction.name}:$hits")
            }
        }
    }
    val targets = pairs.flatten().distinct()
    var fullDraws = 0
    for (id in targets) {
        val forbidden = pairs.flatMap { (a, b) ->
            when (id) { a -> listOf(b); b -> listOf(a); else -> emptyList() }
        }.toSet()
        for (direction in listOf(WordDirection.JpToEn, WordDirection.EnToJp)) {
            repeat(16) { seed ->
                val opts = WordQuizBuilder.options(byWord.getValue(id), all, direction, Random(seed))
                check(opts.size == 4 && opts.map { it.word }.distinct().size == 4)
                check(opts.map { it.label }.distinct().size == 4 && opts.any { it.word == id })
                if (opts.any { it.word in forbidden }) failures.add("full/$id/${direction.name}/$seed")
                fullDraws++
            }
        }
    }
    println(listOf("result", all.size, pairs.size, targets.size, partialDraws,
        fullDraws, failures.size).joinToString("\t"))
    check(failures.isEmpty()) { "Authored guard cases still drawable: ${failures.joinToString(";")}" }
}
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label")
    parser.add_argument("--private-jre", action="store_true")
    parser.add_argument("--red-fixture", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    run = OUT / args.label
    run.mkdir()
    provenance = json.loads((OLD / "provenance.json").read_bytes())
    for name, digest in provenance["sha256"].items():
        assert sha((OLD / name).read_bytes()) == digest, name
    source = (OLD / "derived" / "Replay.kt").read_text("utf-8")
    marker = "\nfun main(args: Array<String>) {"
    assert source.count(marker) == 1
    native_source = source[:source.index(marker)] + "\n" + HARNESS
    compiler = F / "b200-native-guards" / "compiler"
    assert (compiler / "command.json").exists(), "Reuse the already provisioned pinned harness"
    compiler.mkdir(exist_ok=True)
    compiled = compiler / "Replay.kt"
    if compiled.exists():
        assert compiled.read_text("utf-8") == native_source
    else:
        compiled.write_text(native_source, "utf-8", newline="\n")
    manifest_bytes = (ROOT / "manifest.json").read_bytes()
    manifest = json.loads(manifest_bytes)
    words = sorted(name for name in manifest["files"]
                   if name.startswith("words/") and name.endswith(".md"))
    declarations_path = ROOT / "docs" / "n1-sources" / "batch-201-progress.json"
    ledger = json.loads(declarations_path.read_bytes())
    declarations = {row["word"]: row["exclude"] for row in ledger["wordQuizAudit"]["directExclusions"]}
    pairs = sorted((target, other) for target, others in declarations.items() for other in others)
    assert len(pairs) == len(set(pairs)) == 27
    effective_inputs = {}
    (run / "pairs.tsv").write_text("\n".join("\t".join(pair) for pair in pairs) + "\n",
                                 "utf-8", newline="\n")
    inputs = {}
    with (run / "words.bin").open("wb") as stream:
        stream.write(struct.pack(">i", len(words)))
        for name in words:
            raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
            digest = sha(raw)
            assert digest == manifest["files"][name], name
            inputs[name] = digest
            if args.red_fixture and name[6:-3] in declarations:
                text = raw.decode("utf-8")
                front, body = text[4:].split("\n---\n", 1)
                lines = front.splitlines()
                assert sum(line.startswith("quiz_exclusions:") for line in lines) == 1
                lines = ["quiz_exclusions: []" if line.startswith("quiz_exclusions:") else line for line in lines]
                raw = ("---\n" + "\n".join(lines) + "\n---\n" + body).encode("utf-8")
            effective_inputs[name] = sha(raw)
            for field in (name[6:-3].encode("utf-8"), raw):
                stream.write(struct.pack(">i", len(field)))
                stream.write(field)
    tool_record = compiler / "command.json"
    if not tool_record.exists():
        java = shutil.which("java")
        if not java and not args.private_jre:
            raise SystemExit("Native guard validation needs Java; none is on PATH. Use --private-jre to provision the retained helper's hash-pinned private runtime.")
        sys.path.insert(0, str(OLD / "tools"))
        import witness_n1_support_readings as helper
        if not args.private_jre:
            raise SystemExit("Use the explicit retained private-runtime compiler path for reproducible toolchain binding.")
        cmd = [str(argument) for argument in helper.compile_replay(compiler, native_source)]
        tool_record.write_text(json.dumps(cmd, indent=2) + "\n", "utf-8")
    cmd = json.loads(tool_record.read_bytes())
    result = subprocess.run([*cmd, str(run / "words.bin"), str(run / "pairs.tsv")],
                            capture_output=True)
    (run / "stdout.tsv").write_bytes(result.stdout)
    (run / "stderr.txt").write_bytes(result.stderr)
    assert (ROOT / "manifest.json").read_bytes() == manifest_bytes
    for name, digest in inputs.items():
        assert sha(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")) == digest, name
    report = {
        "androidRevision": ANDROID,
        "contentVersion": manifest["contentVersion"],
        "observedHead": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
        "uncommittedChangesIncluded": bool(subprocess.check_output(["git", "status", "--porcelain"]).strip()),
        "manifestSha256": sha(manifest_bytes), "allWordHashes": inputs,
        "wordInputSha256": sha((run / "words.bin").read_bytes()),
        "pairsSha256": sha((run / "pairs.tsv").read_bytes()),
        "expectedCasesSha256": sha(declarations_path.read_bytes()),
        "counterfactualFixture": args.red_fixture,
        "counterfactualChange": "Remove only the eight new words' explicit exclusion declarations in binary test inputs; do not edit the checkout." if args.red_fixture else None,
        "effectiveWordHashes": effective_inputs,
        "unchangedCheckout": True,
        "retainedProvenanceSha256": sha((OLD / "provenance.json").read_bytes()),
        "retainedReplaySha256": provenance["sha256"]["derived/Replay.kt"],
        "unchangedLfNormalizedPrefixSha256": sha(source[:source.index(marker)].encode("utf-8")),
        "compiledSourceSha256": sha(compiled.read_bytes()),
        "compiledJarSha256": sha((compiler / "harness.jar").read_bytes()),
        "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
        "exitCode": result.returncode,
        "limits": [
            "Actual extracted c253e650 parser, entity mapping and WordQuizBuilder run on JVM; the source prefix before the replaced main is unchanged after LF normalization.",
            "Room annotations, exception, unrelated study enum and resource lookup retain the disclosed stand-ins from the accepted #73 replay.",
            "Twenty-seven authored pair cases, both target orders and meaning directions, sixteen seeds each in four-card pools and the current full word corpus.",
            "The reused harness's b200-witness string is a test entity marker, not the content version; the actual current manifest and input hashes are bound separately.",
            "The optional RED run is a controlled unguarded fixture, not a historical unmodified B201 snapshot.",
            "No Android import transaction, Room database, Compose, handset, arbitrary-pool proof or linguistic certification.",
            "Rehashed retained immutable Android sources, not a fresh network retrieval.",
        ],
    }
    (run / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                   "utf-8", newline="\n")
    lines = result.stdout.decode("utf-8").splitlines()
    print(lines[-1] if lines else "Native replay produced no stdout; inspect the captured stderr.txt.")
    print(json.dumps({"label": args.label, "exitCode": result.returncode,
                      "contentVersion": manifest["contentVersion"],
                      "report": str(run / "report.json")}))
    raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
