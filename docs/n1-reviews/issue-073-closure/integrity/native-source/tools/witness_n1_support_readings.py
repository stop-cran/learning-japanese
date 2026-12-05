"""Compile the pinned Kotlin selector and replay the actual option draws, outside either checkout."""

import argparse
import collections
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

import yaml


HARNESS = r'''
fun main(args: Array<String>) {
    val all = java.io.File(args[0]).readLines(Charsets.UTF_8).map { line ->
        val (word, reading, characters) = line.split('\t', limit = 3)
        WordCard(word, reading, "", null, characters.split(',').filter { it.isNotEmpty() })
    }
    val pool = all.filter { hasReadingToLearn(it.word, it.reading) && it.reading.isNotEmpty() }
    println("pool\t${all.size}\t${pool.size}")
    val byWord = pool.associateBy { it.word }
    for (line in java.io.File(args[1]).readLines(Charsets.UTF_8)) {
        val (word, keys) = line.split('\t')
        val wanted = keys.split(',').toMutableSet()
        val target = byWord.getValue(word)
        for (seed in 0 until args[2].toInt()) {
            val drawn = ReadingOptions.build(target, all, Random(seed)).map { it.word }
            require(drawn.size == 4 && drawn.distinct().size == 4 && target.reading in drawn)
            for (hit in drawn.filter { it in wanted }) {
                require(hit != target.reading)
                println("hit\t$word\t$hit\t${target.reading}\t$seed\t${drawn.joinToString(",")}")
                wanted.remove(hit)
            }
            if (wanted.isEmpty()) break
        }
        for (unused in wanted) println("not-sampled\t$word\t$unused")
    }
}
'''


JRE_SHA = "739d8f2fd286dc2736d55cc8c9260980baefd275ad48cda242335bb0f08e0795"


def compile_replay(t, src):
    c = Path.home() / ".gradle/caches/modules-2/files-2.1"
    deps = [("org.jetbrains.kotlin", f"kotlin-{a}", v) for a, v in (
        ("compiler-embeddable", "2.0.21"), ("stdlib", "2.0.21"), ("script-runtime", "2.0.21"),
        ("reflect", "1.6.10"), ("daemon-embeddable", "2.0.21"))]
    deps += [("org.jetbrains.intellij.deps", "trove4j", "1.0.20200330"),
             ("org.jetbrains.kotlinx", "kotlinx-coroutines-core-jvm", "1.6.4"), ("org.jetbrains", "annotations", "13.0")]
    jars = {}
    for g, a, v in deps:
        jar, = (c / g / a / v).glob(f"*/{a}-{v}.jar")
        jars[a] = str(jar)
    url = ("https://github.com/adoptium/temurin17-binaries/releases/download/jdk-17.0.21.1%2B2/"
           "OpenJDK17U-jre_x64_windows_hotspot_17.0.21.1_2.zip")
    package = t / "toolchain.zip"
    subprocess.run(["curl.exe", "--fail", "--silent", "--show-error", "--location", "--max-time", "180",
                    "--output", str(package), url], check=True)
    with package.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == JRE_SHA
    with zipfile.ZipFile(package) as z:
        z.extractall(t)
    java, = t.glob("*/bin/java.exe")
    kt, out = t / "Replay.kt", t / "harness.jar"
    kt.write_text(src, encoding="utf-8")
    subprocess.run([java, "-Xmx384m", "-cp", os.pathsep.join(jars.values()),
                    "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler", "-no-reflect", "-no-stdlib",
                    "-jvm-target", "17", "-classpath", jars["kotlin-stdlib"], "-d", out, kt], check=True)
    return [java, "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
            "-cp", os.pathsep.join([str(out), jars["kotlin-stdlib"]]), "ReplayKt"]


def word_declarations(text):
    declarations = [r"^data class WordCard\(.*?^\)", r"^fun hasReadingToLearn\(.*?\n[^\n]+",
                    r"^data class WordOption\([^\n]+", r"^object ReadingOptions \{.*?^\}"]
    pieces = [re.findall(e, text, flags=re.M | re.S) for e in declarations]
    assert all(len(piece) == 1 for piece in pieces)
    return "\n\n".join(piece[0] for piece in pieces)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ("repo", "scan", "source", "output"):
        p.add_argument(k)
    p.add_argument("--prior", default="74cecafa6bfdbaa2320880f76466ab7292a16001")
    p.add_argument("--seeds", type=int, default=2048)
    args = p.parse_args()
    scan = json.loads(Path(args.scan).read_bytes())
    code = Path(args.source).read_bytes()
    assert hashlib.sha256(code).hexdigest() == scan["selectorFileSha256"]
    text = code.decode().replace("\r\n", "\n")
    src = "import kotlin.random.Random\n\n" + word_declarations(text) + "\n" + HARNESS
    sets = collections.defaultdict(dict)
    for h in scan["hits"]:
        refs = (args.prior, scan["commit"])
        if "linkedCohortSha256" not in scan:
            refs = (h["firstRelease"], *refs)
        for ref in refs:
            sets[ref][h["word"]] = sorted(h["alternates"])
    report = {"selectorSha256": scan["selectorFileSha256"], "scanRef": scan["commit"],
              "temurinZipSha256": JRE_SHA, "kotlin": "2.0.21", "maxSeeds": args.seeds, "refs": {}}
    if "linkedCohortSha256" in scan:
        report["linkedCohortSha256"] = scan["linkedCohortSha256"]
    with tempfile.TemporaryDirectory(dir=Path.cwd(), prefix="n1-jvm-") as tmp:
        t = Path(tmp)
        cmd = compile_replay(t, src)
        parsed = {}
        for ref, targets in sets.items():
            lines = subprocess.check_output(["git", "-C", args.repo, "ls-tree", "-r", "-z", ref, "--", "words"]).split(b"\0")
            files = sorted((p[6:-3], meta.split()[2]) for line in lines if line
                           for meta, p in [line.split(b"\t", 1)] if p.endswith(b".md"))
            missing = sorted({oid for _, oid in files} - parsed.keys())
            batch = io.BytesIO(subprocess.check_output(["git", "-C", args.repo, "cat-file", "--batch"],
                                                       input=b"".join(oid + b"\n" for oid in missing)))
            for oid in missing:
                got, typ, sz = batch.readline().split()
                assert got == oid and typ == b"blob"
                raw = batch.read(int(sz)).decode("utf-8-sig").replace("\r\n", "\n")
                assert batch.read(1) == b"\n"
                fm = yaml.safe_load(raw.split("---\n", 2)[1])
                parsed[oid] = (fm["word"], fm["reading"], ",".join(fm.get("kanji", ()) or ()))
            assert not batch.read(1)
            rows = []
            for name, oid in files:
                row = parsed[oid]
                assert name.decode() == row[0] and not any("\t" in s or "\n" in s for s in row)
                rows.append("\t".join(row))
            (t / "pool.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
            (t / "keys.tsv").write_text("".join(w + "\t" + ",".join(alts) + "\n" for w, alts in sorted(targets.items())),
                                         encoding="utf-8")
            run = subprocess.check_output([*cmd, t / "pool.tsv", t / "keys.tsv", str(args.seeds)]).decode()
            rr = {"hits": [], "notSampled": []}
            for line in run.splitlines():
                kind, *data = line.split("\t")
                if kind == "pool":
                    rr["all"], rr["eligible"] = map(int, data)
                elif kind == "hit":
                    w, alt, correct, seed, options = data
                    rr["hits"].append({"word": w, "alternate": alt, "key": correct, "seed": int(seed),
                                       "options": options.split(",")})
                else:
                    assert kind == "not-sampled"
                    rr["notSampled"].append(data)
            report["refs"][ref] = rr
            print(ref[:12], rr["all"], rr["eligible"], len(rr["hits"]), "unsampled", len(rr["notSampled"]), flush=True)
    report["scope"] = ("Four unmodified declarations extracted from the pinned Android core file, compiled and called on "
                       "Temurin JVM. Full committed content trees ordered by filename; title/type/tags unused by this selector. "
                       "Seeded native Kotlin Random on this order. Historical cohorts replayed with the same current selector. "
                       "Not an installed APK, UI, device, universal pool, or claim about the client version in each original release.")
    Path(args.output).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    assert not report["refs"][scan["commit"]]["notSampled"], "current exact-reachability result lacks a sampled draw"


if __name__ == "__main__":
    main()
