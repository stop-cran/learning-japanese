"""Replay the historical B193 patch, or use --snapshot to test specified questions on an exact commit."""

import argparse
from contextlib import contextmanager
import hashlib
import io
import json
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

import yaml

from witness_n1_support_readings import JRE_SHA, compile_replay, word_declarations


@contextmanager
def temporary_replay():
    path = Path(tempfile.mkdtemp(dir=Path.cwd(), prefix="n1-kanji-jvm-"))
    try:
        yield path
    finally:
        for attempt in range(6):
            try:
                shutil.rmtree(path)
                break
            except PermissionError as e:
                # Windows can briefly retain the mapped jvm.dll after the selector exits.
                if getattr(e, "winerror", None) not in (5, 32) or attempt == 5:
                    raise
                time.sleep(0.25 * 2**attempt)


HARNESS = r'''
fun main(args: Array<String>) {
    val cards = mutableListOf<ReadingCard>()
    val tags = mutableMapOf<String, List<String>>()
    for (line in java.io.File(args[0]).readLines(Charsets.UTF_8)) {
        val f = line.split('\t', limit = 7)
        fun col(i: Int) = f[i].split('\u001f').filter { it.isNotEmpty() }
        cards += ReadingCard(f[0], col(1), col(2), col(3), col(4), col(5))
        tags[f[0]] = col(6)
    }
    val byId = cards.associateBy { it.kanji }
    require(byId.size == cards.size)
    val starter = cards.filter { "starter" in tags.getValue(it.kanji) }
    for (line in java.io.File(args[1]).readLines(Charsets.UTF_8)) {
        val (id, name, prompt, alt, label) = line.split('\t')
        val t = byId.getValue(id)
        val kind = if (name == "on") ReadingKind.On else ReadingKind.Kun
        val pool = when (label) {
            "All stack" -> cards
            "N1 stack" -> cards.filter { c -> tags.getValue(c.kanji).any { it in (1..5).map { n -> "jlpt-n$n" } } }
            "Starter + target" -> (starter + t).distinctBy { it.kanji }
            else -> (starter + t + byId.getValue(label.removePrefix("Starter + target + "))).distinctBy { it.kanji }
        }
        require(t in pool && prompt in t.quizKeys(kind) && prompt != alt)
        var first = -1
        var options = ""
        var draws = 0
        for (seed in 0 until args[2].toInt()) {
            val q = checkNotNull(KanjiReadingQuiz.question(t, kind, pool, Random(seed), reading = prompt))
            require(q.correctKey == prompt && q.options.size == 4 &&
                    q.options.map { it.key }.distinct().size == 4 && q.options.any { it.key == prompt })
            draws++
            if (q.options.any { it.key == alt }) {
                first = seed
                options = q.options.joinToString("/") { it.label }
                break
            }
        }
        println(listOf(id, kind.name, prompt, alt, label, pool.size, draws, first, options).joinToString("\t"))
    }
}
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("repo", "source_dir", "output"):
        parser.add_argument(field)
    parser.add_argument("--seeds", default=512, type=int)
    parser.add_argument("--snapshot", type=Path, help="JSON with a full commit and jobs: [kanji, on|kun, prompt key, alternate key, pool]")
    args = parser.parse_args()
    if args.seeds < 1:
        parser.error("--seeds must be positive")
    folder = Path(__file__).parent
    def git(*args_, data=None):
        return subprocess.check_output(["git", "-C", args.repo, *args_], input=data)

    if args.snapshot:
        spec_bytes = args.snapshot.read_bytes()
        spec = json.loads(spec_bytes)
        rev = spec["commit"]
        if not isinstance(rev, str) or not re.fullmatch(r"[a-f0-9]{40}", rev):
            parser.error("--snapshot requires a full commit SHA")
        if git("rev-parse", rev + "^{commit}").decode().strip() != rev:
            parser.error("--snapshot must name a commit object")
        jobs = []
        for case in spec["jobs"]:
            if not isinstance(case, list) or len(case) != 5 or not all(isinstance(s, str) for s in case):
                parser.error("each job needs five strings")
            char, kind, prompt, alt, label = case
            if (not re.fullmatch(r"[^\s\x1f]", char) or kind not in {"on", "kun"} or prompt == alt
                    or not all(re.fullmatch(r"[ぁ-ゖー]+", s) for s in (prompt, alt))
                    or not re.fullmatch(r"N1 stack|All stack|Starter \+ target(?: \+ [^\s\x1f])?", label)):
                parser.error(f"invalid selector job: {case!r}")
            jobs.append("\t".join(case))
        if not jobs or len(set(jobs)) != len(jobs):
            parser.error("--snapshot needs nonempty, distinct jobs")
        stages = ("snapshot",)
        provenance = {"jobsSha256": hashlib.sha256(spec_bytes).hexdigest()}
    else:
        scan = json.loads((folder / "b193-cumulative-exposure.json").read_bytes())
        overlay = json.loads((folder / "b193-historical-choice-overlay.json").read_bytes())
        patch = folder / "n1-historical-quiz-choices.patch"
        assert hashlib.sha256(patch.read_bytes()).hexdigest() == overlay["patchSha256"]
        rev = scan["commit"]
        assert overlay["baseCommit"] == rev and set(overlay["cards"]) == {m["kanji"] for m in scan["hits"]}
        jobs = ["\t".join((m["kanji"], m["kind"], m["prompt"], m["alternate"], pool))
                for m in scan["hits"] for pool in [*m["pools"], *("Starter + target + " + h for h in m["oneHolder"])]]
        stages = ("published", "patched")
        provenance = {"patchSha256": overlay["patchSha256"]}
    srcdir = Path(args.source_dir)
    pin = json.loads((srcdir / "b192-native-source-full.json").read_bytes())
    inputs = {}
    for name in ("Words.kt", "KanjiReadings.kt"):
        data = (srcdir / ("b192-native-" + name)).read_bytes()
        record, = (r for r in pin["files"] if r["path"].endswith("/" + name))
        assert hashlib.sha256(data).hexdigest() == record["sha256"]
        inputs[name] = data.decode().replace("\r\n", "\n")
    readings = inputs["KanjiReadings.kt"]
    group = readings[readings.index("enum class ReadingKind"):readings.index("/** One reading card:")]
    assert group.count("object KanjiReadingQuiz ") == 1
    src = ("import kotlin.random.Random\n\nenum class StudyMode { KanjiOn, KanjiKun }\n\n" +
           word_declarations(inputs["Words.kt"]) + "\n\n" + group + "\n\n" + HARNESS)
    tree = [s.split(b"\t", 1) for s in git("ls-tree", "-r", "-z", rev, "--", "kanji").split(b"\0") if s.endswith(b".md")]
    tree = [(path.decode(), info.split()[2]) for info, path in tree]
    stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(sha + b"\n" for _, sha in tree)))
    raw = {}
    for path, sha in tree:
        oid, typ, sz = stream.readline().split()
        assert oid == sha and typ == b"blob"
        raw[path] = stream.read(int(sz))
        assert stream.read(1) == b"\n"
    assert not stream.read(1)
    def parse(path, data):
        fm = yaml.safe_load(data.decode("utf-8-sig").replace("\r\n", "\n").split("---\n", 2)[1])
        assert path == f'kanji/{fm["kanji"]}.md'
        return fm
    def row(fm):
        on, kun = fm.get("onyomi", []), fm.get("kunyomi", [])
        cols = (on, kun, fm.get("quizOnyomi", on), fm.get("quizKunyomi", kun), fm.get("distractors", []), fm.get("tags", []))
        assert all(isinstance(v, str) and not any(c in v for c in "\x1f\r\n\t") for col in cols for v in col)
        return "\t".join([fm["kanji"], *("\x1f".join(v) for v in cols)]) + "\n"
    cards = {p: parse(p, data) for p, data in raw.items()}
    report = {"contentCommit": rev, "cardCount": len(cards), "androidRevision": pin["revision"],
              "selectorSha256": {x["path"].split("/")[-1]: x["sha256"] for x in pin["files"] if x["path"].split("/")[-1] in inputs},
              "temurinZipSha256": JRE_SHA, "kotlin": "2.0.21", "maxSeeds": args.seeds, **provenance,
              "stages": {}}
    with temporary_replay() as t:
        if not args.snapshot:
            (t / "kanji").mkdir()
            for k, meta in overlay["cards"].items():
                path = f"kanji/{k}.md"
                assert hashlib.sha256(raw[path]).hexdigest() == meta["baseSha256"]
                (t / path).write_bytes(raw[path])
            subprocess.run(["git", "-c", "core.autocrlf=false", "apply", "--no-index", "--whitespace=nowarn", patch], cwd=t, check=True)
        (t / "jobs.tsv").write_text("\n".join(jobs) + "\n", encoding="utf-8")
        cmd = compile_replay(t, src)
        for stage in stages:
            if stage == "patched":
                for k, meta in overlay["cards"].items():
                    path = f"kanji/{k}.md"
                    data = (t / path).read_bytes()
                    assert hashlib.sha256(data).hexdigest() == meta["candidateSha256"]
                    cards[path] = parse(path, data)
            (t / "cards.tsv").write_text("".join(row(cards[p]) for p in sorted(cards)), encoding="utf-8")
            lines = subprocess.check_output([*cmd, t / "cards.tsv", t / "jobs.tsv", str(args.seeds)]).decode().splitlines()
            rr = []
            for line in lines:
                k, kind, prompt, alt, label, size, draws, seed, opts = line.split("\t")
                assert jobs[len(rr)].split("\t") == [k, kind.lower(), prompt, alt, label]
                rr.append({"kanji": k, "kind": kind, "correctKey": prompt, "alternateKey": alt, "pool": label,
                           "poolSize": int(size), "draws": int(draws), "firstSeed": None if seed == "-1" else int(seed),
                           "options": opts.split("/") if opts else []})
            assert len(rr) == len(jobs)
            report["stages"][stage] = rr
            print(stage, len(rr), "witnesses", sum(x["firstSeed"] is not None for x in rr),
                  "draws", sum(x["draws"] for x in rr), flush=True)
    report["limits"] = ("Pinned unmodified ReadingKey, ReadingCard, ReadingQuestion and KanjiReadingQuiz plus Words.kt "
                        "ReadingOptions on a JVM. Only scheduler StudyMode labels are stubbed; no scheduling or UI is executed. "
                        "Reads actual article fields, pools ordered by filename. Padded pools are explicit selector inputs, "
                        "not device queue captures. Candidate non-observation over a finite seed range is not a universal proof.")
    Path(args.output).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if not args.snapshot:
        assert all(r["firstSeed"] is not None for r in report["stages"]["published"])
        assert all(r["firstSeed"] is None for r in report["stages"]["patched"])


if __name__ == "__main__":
    main()
