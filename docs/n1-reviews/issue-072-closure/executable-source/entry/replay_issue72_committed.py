"""Verify the five #72 repairs from committed article bytes; report replacements at the original failing seeds."""

import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys

import yaml


HARNESS = r'''
fun main(args: Array<String>) {
    val read = linkedMapOf<String, ReadingCard>()
    val mean = linkedMapOf<String, QuizCard>()
    java.io.File(args[0]).readLines(Charsets.UTF_8).forEach { line ->
        val f = line.split('\t', limit = 9)
        fun col(i: Int) = f[i].split('\u001f').filter(String::isNotEmpty)
        read[f[0]] = ReadingCard(f[0], col(2), col(3), col(4), col(5), col(6))
        mean[f[0]] = QuizCard(f[0], f[1], col(7), col(6), col(8))
    }
    val all = read.keys.toList()
    val starter = all.filter { "starter" in mean.getValue(it).tags }
    val jobs = java.io.File(args[1]).readLines(Charsets.UTF_8).map { it.split('\t') }
    for (f in jobs) {
        val (id, name, key, wrong, label) = f
        val seedWasWrong = f[5].toInt()
        val target = read.getValue(id)
        val kind = if (name == "On") ReadingKind.On else ReadingKind.Kun
        require(key in target.quizKeys(kind))
        val ids = when (label) {
            "All stack" -> all
            "N1 stack" -> all.filter { c -> mean.getValue(c).tags.any { it in (1..5).map { n -> "jlpt-n$n" } } }
            "Starter + target" -> (starter + id).distinct()
            else -> (starter + id + label.removePrefix("Starter + target + ")).distinct()
        }
        val pool = ids.map(read::getValue)
        var witness = ""
        repeat(512) { seed ->
            val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = key))
            val keys = q.options.map { it.key }
            require(q.correctKey == key && keys.toSet().size == 4 && keys.size == 4 && key in keys)
            require(wrong !in keys) { "$id $name $label seed=$seed still offers $wrong: $keys" }
            if (seed == seedWasWrong) witness = q.options.joinToString("/") { it.label }
        }
        println(listOf("read", id, label, pool.size, seedWasWrong, witness).joinToString("\t"))
    }
    for (id in jobs.map { it.first() }.distinct()) {
        val target = mean.getValue(id)
        for ((label, ids) in listOf("All" to all, "Starter+target" to (starter + id).distinct())) {
            val pool = ids.map(mean::getValue)
            repeat(64) { seed ->
                val q = QuizBuilder.options(target, pool, Random(seed))
                val opts = q.map { it.kanji }
                require(opts.size == 4 && opts.toSet().size == 4 && id in opts && q.map { it.title }.toSet().size == 4)
                require(opts.all { a -> opts.all { b -> b !in mean.getValue(a).quizExclusions } })
                if (label == "All") require(opts.toSet() == (target.distractors + id).toSet())
                println("meaning\t$id\t$label\t${pool.size}\t$seed\t" +
                    q.joinToString("\t") { "${it.kanji}\u001f${it.title}" })
            }
        }
    }
}
'''


def main(repo, native, files, commit, output):
    repo, native, files, output = map(Path, (repo, native, files, output))
    sys.path.insert(0, str(files))
    from witness_n1_kanji_choices import temporary_replay
    from witness_n1_support_readings import JRE_SHA, compile_replay, word_declarations

    def git(*args, data=None):
        return subprocess.check_output(["git", "-C", repo, *args], input=data)

    def sha(b):
        return hashlib.sha256(b).hexdigest()

    def fields(b):
        return yaml.safe_load(b.decode("utf-8-sig").replace("\r\n", "\n").split("---\n", 2)[1])

    def tsv(rows):
        return ("".join("\t".join(row) + "\n" for row in rows)).encode()

    baseline = "55f0e01814ffe56766b00faf4d07cfb8f56c6a4c"
    assert git("rev-parse", commit + "^{commit}").decode().strip() == commit
    git("merge-base", "--is-ancestor", baseline, commit)
    trial_bytes = (files / "b196-issue72-native-patch-trial-51f39be8.json").read_bytes()
    trial = json.loads(trial_bytes)
    fixes = trial["fiveArticleInputsAndHypotheticalOutputs"]
    before, projected = [trial["stages"][k] for k in ("asCommitted", "withUnpublishedPatch")]
    official_bytes = (native / "issue72-native-55f0e01814ff.json").read_bytes()
    official = json.loads(official_bytes)
    assert official["commit"] == baseline and official["androidRevision"] == trial["androidRevision"]
    assert official["nativeSourceHashes"] == trial["sources"] and official["jreSha256"] == JRE_SHA
    for key in ("readingInputSha256", "meaningInputSha256"):
        assert official[key] == before[key], key
    for cur, old in zip(official["readingResults"], before["readingResults"], strict=True):
        assert all(cur[k] == old[k] for k in ("kanji", "key", "kind", "alternate", "pool", "draws", "options"))
        assert (cur["firstSeed"], cur["poolSize"]) == (old["seed"], old["size"])
    changed = {}
    for k, rule in fixes.items():
        path = f":kanji/{k}.md"
        old, new = (git("show", rev + path) for rev in (baseline, commit))
        base = fields(old)
        assert sha(old) == rule["baseSha256"] and base["distractors"] == rule["old"], k
        if fields(new) != dict(base, distractors=rule["new"]):
            raise ValueError(f"{k}: the committed card does not contain only the intended distractor change")
        changed[k] = {"sha256": sha(new), "matchesProjectedArticle": sha(new) == rule["candidateSha256"]}

    tree = [e.split(b"\t", 1) for e in git("ls-tree", "-r", "-z", commit, "--", "kanji").split(b"\0")
            if e.endswith(b".md")]
    buf = io.BytesIO(git("cat-file", "--batch", data=b"".join(m.split()[2] + b"\n" for m, _ in tree)))
    rows, rrows, mrows = [], [], []
    for meta, path in tree:
        oid, typ, sz = buf.readline().split()
        assert typ == b"blob" and oid == meta.split()[2]
        fm = fields(buf.read(int(sz)))
        assert buf.read(1) == b"\n"
        k, title = fm["kanji"], fm["title"]
        assert path.decode() == f"kanji/{k}.md"
        on, kun = fm.get("onyomi", []), fm.get("kunyomi", [])
        cols = (on, kun, fm.get("quizOnyomi", on), fm.get("quizKunyomi", kun), fm.get("distractors", []),
                fm.get("tags", []), fm.get("quiz_exclusions", []))
        assert not any(c in val for val in (k, title, *(v for values in cols for v in values)) for c in "\x1f\t\r\n")
        vals = ["\x1f".join(v) for v in cols]
        rows.append([k, title, *vals])
        rrows.append([k, *vals[:6]])
        mrows.append([k, title, vals[5], vals[4], vals[6]])
    assert not buf.read()
    hashes = [sha(tsv(x)) for x in (rrows, mrows)]
    assert hashes == [projected[k] for k in ("readingInputSha256", "meaningInputSha256")], "selector pool drift"
    pin = json.loads((native / "b192-native-source-full.json").read_bytes())
    assert pin["revision"] == trial["androidRevision"] and JRE_SHA == trial["temurinZipSha256"]
    src = {}
    for name, digest in trial["sources"].items():
        raw = (native / ("b192-native-" + name)).read_bytes()
        assert sha(raw) == digest
        src[name] = raw.decode().replace("\r\n", "\n")
    readings, meaning = src["KanjiReadings.kt"], src["QuizBuilder.kt"]
    kt = "\n".join(("import kotlin.random.Random", "enum class StudyMode { KanjiOn, KanjiKun }",
                    word_declarations(src["Words.kt"]),
                    readings[readings.index("enum class ReadingKind"):readings.index("/** One reading card:")],
                    meaning[meaning.index("data class QuizCard("):], HARNESS))
    old_cases = before["readingResults"]
    jobs = [[v["kanji"], v["kind"], v["key"], v["alternate"], v["pool"], str(-1 if v["seed"] is None else v["seed"])]
            for v in old_cases]
    with temporary_replay() as tmp:
        (tmp / "cards.tsv").write_bytes(tsv(rows))
        (tmp / "jobs.tsv").write_bytes(tsv(jobs))
        cmd = compile_replay(tmp, kt)
        lines = subprocess.check_output([*cmd, tmp / "cards.tsv", tmp / "jobs.tsv"]).decode().splitlines()
    assert len(lines) == len(jobs) + len(fixes) * 2 * 64
    reads, meanings = [], []
    for line, old in zip(lines[:len(jobs)], old_cases, strict=True):
        mode, k, pool, size, seed, labels = line.split("\t")
        assert mode == "read" and (k, pool, int(size)) == (old["kanji"], old["pool"], old["size"])
        if old["seed"] is not None:
            assert int(seed) == old["seed"] and len(labels.split("/")) == 4
        reads.append({"kanji": k, "key": old["key"], "alternate": old["alternate"], "pool": pool,
                      "size": int(size), "testedSeeds": 512, "originalBadSeed": old["seed"],
                      "oldChoices": old["options"], "fixedChoicesAtOriginalBadSeed": labels.split("/") if labels else []})
    labels = {row[0]: row[1] for row in rows}
    old_meanings = {(r["kanji"], r["pool"]): r for r in official["meaningResults"]}
    for i, ref in enumerate(projected["meaningResults"]):
        start = len(jobs) + 64 * i
        quartets = {}
        for seed, line in enumerate(lines[start:start + 64]):
            mode, k, pool, size, drawn_seed, *options = line.split("\t")
            assert (mode, k, pool, int(size), int(drawn_seed)) == ("meaning", ref["kanji"], ref["pool"], ref["size"], seed)
            choices = [tuple(o.split("\x1f")) for o in options]
            assert len(choices) == 4 and all(labels[ch] == title for ch, title in choices)
            ordered = tuple(ch for ch, _ in choices)
            quartets.setdefault(tuple(sorted(ordered)), {}).setdefault(ordered, []).append(seed)
        assert len(quartets) == ref["sampledQuartets"] and list(next(iter(quartets))) == ref["example"]
        previous = old_meanings[k, pool]
        old_ids = set()
        old_quartets = set()
        for quartet in previous["quartets"]:
            assert [labels[ch] for ch in quartet["ids"]] == quartet["labels"]
            old_quartets.add(tuple(sorted(quartet["ids"])))
            old_ids.update(quartet["ids"])
        current_ids = {ch for ids in quartets for ch in ids}
        meanings.append({**ref,
            "newlySampledChoices": [{"kanji": ch, "title": labels[ch]} for ch in sorted(current_ids - old_ids)],
            "noLongerSampledChoices": [{"kanji": ch, "title": labels[ch]} for ch in sorted(old_ids - current_ids)],
            "newlySampledQuartetCount": len(quartets.keys() - old_quartets), "quartets": [
            {"choices": [{"kanji": ch, "title": labels[ch]} for ch in ids],
             "orders": [{"kanji": list(order), "seeds": seeds} for order, seeds in orders.items()]}
            for ids, orders in quartets.items()]})
    record = {"actualCommit": commit, "version": json.loads(git("show", commit + ":manifest.json"))["contentVersion"],
              "publicBaseline": baseline, "publicBaselineNativeReportSha256": sha(official_bytes),
              "historicalNativeBefore": trial["base"], "historicalNativeReportSha256": sha(trial_bytes),
              "fixedCardBlobs": changed, "cards": len(rows), "readingInputSha256": hashes[0], "meaningInputSha256": hashes[1],
              "androidRevision": pin["revision"], "sourceSha256": trial["sources"], "harnessSha256": sha(kt.encode()),
              "kotlin": "2.0.21", "temurinZipSha256": JRE_SHA, "reading": reads, "meaning": meanings,
              "limits": "Pinned Kotlin/JVM, exact committed article fields; no scheduling, exhaustive pool, semantics or device claim."}
    output.write_bytes((json.dumps(record, indent=2, ensure_ascii=False) + "\n").encode())
    print("reading draws", len(reads) * 512, "meaning draws", len(meanings) * 64, "sha256", sha(output.read_bytes()))


if __name__ == "__main__":
    main(*sys.argv[1:])
