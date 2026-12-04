"""Replay #72 against actual committed articles, retaining every sampled meaning quartet."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml

f = Path(__file__).parent
coordinator = f.parent.parent / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
sys.path.insert(0, str(coordinator))
from verify_n1_five_card_repair import MEANING
from witness_n1_kanji_choices import HARNESS, temporary_replay
from witness_n1_support_readings import JRE_SHA, compile_replay, word_declarations

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("commit")
parser.add_argument("--expect-clean", action="store_true")
args = parser.parse_args()
assert re.fullmatch(r"[a-f0-9]{40}", args.commit)
git = lambda *a, data=None: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", *a], input=data)
assert git("rev-parse", args.commit + "^{commit}").decode().strip() == args.commit
output = f / ("issue72-native-" + args.commit[:12] + ".json")
assert not output.exists(), output
sha = lambda b: hashlib.sha256(b).hexdigest()
cases = [
    ("冠", "kun", "かんむり", "かぶり", None),
    ("刈", "kun", "かる", "かり", "権"),
    ("惰", "on", "だ", "た", None),
    ("慕", "kun", "したう", "しのぶ", "忍"),
    ("鹿", "kun", "しか", "しし", "肉"),
]
jobs = [(ch, kind, key, alt, pool) for ch, kind, key, alt, extra in cases
        for pool in ["N1 stack", "All stack", "Starter + target",
                     *(["Starter + target + " + extra] if extra else [])]]
assert len(jobs) == 18
targets = {c[0] for c in cases}
tree = [s.split(b"\t", 1) for s in git("ls-tree", "-r", "-z", args.commit, "--", "kanji").split(b"\0")
        if s.endswith(b".md")]
stream = io.BytesIO(git("cat-file", "--batch",
                       data=b"".join(meta.split()[2] + b"\n" for meta, _ in tree)))
cards, hashes = {}, {}
for meta, path in tree:
    oid, kind, size = stream.readline().split()
    assert oid == meta.split()[2] and kind == b"blob"
    raw = stream.read(int(size))
    assert stream.read(1) == b"\n"
    fm = yaml.safe_load(raw.decode("utf-8-sig").replace("\r\n", "\n").split("---\n", 2)[1])
    ch = fm["kanji"]
    assert path.decode() == "kanji/" + ch + ".md" and ch not in cards
    cards[ch] = fm
    if ch in targets:
        hashes[ch] = sha(raw)
assert not stream.read() and hashes.keys() == targets
pin = json.loads((f / "b192-native-source-full.json").read_bytes())
native, source_hashes = {}, {}
for item in pin["files"]:
    name = item["path"].split("/")[-1]
    raw = (f / ("b192-native-" + name)).read_bytes()
    assert sha(raw) == item["sha256"]
    native[name] = raw.decode().replace("\r\n", "\n")
    source_hashes[name] = sha(raw)
ks, ms = native["KanjiReadings.kt"], native["QuizBuilder.kt"]
assert MEANING.count("variants.first()") == 1
meaning_harness = MEANING.replace("variants.first()", 'variants.joinToString(";")')
source = "\n".join([
    "import kotlin.random.Random", "enum class StudyMode { KanjiOn, KanjiKun }",
    word_declarations(native["Words.kt"]),
    ks[ks.index("enum class ReadingKind"):ks.index("/** One reading card:")],
    ms[ms.index("data class QuizCard("):],
    HARNESS.replace("fun main(", "fun runRead("), meaning_harness,
])
report = dict(commit=args.commit, contentVersion=json.loads(git("show", args.commit + ":manifest.json"))["contentVersion"],
    cardCount=len(cards), targetFileHashes=hashes, androidRevision=pin["revision"],
    nativeSourceHashes=source_hashes, jreSha256=JRE_SHA, kotlin="2.0.21",
    harnessSha256=sha(source.encode()), jobs=jobs, maxSeeds=512)
with temporary_replay() as t:
    command = compile_replay(t, source)
    jobs_file = t / "jobs.tsv"
    jobs_file.write_bytes("".join("\t".join(job) + "\n" for job in jobs).encode())
    rd, md = t / "readings.tsv", t / "meanings.tsv"
    reading_rows, meaning_rows = [], []
    for ch, fm in sorted(cards.items()):
        on, kun = fm.get("onyomi", []), fm.get("kunyomi", [])
        rf = (on, kun, fm.get("quizOnyomi", on), fm.get("quizKunyomi", kun),
              fm.get("distractors", []), fm.get("tags", []))
        mf = (fm.get("tags", []), fm.get("distractors", []), fm.get("quiz_exclusions", []))
        assert not any(c in value for c in "\x1f\t\r\n"
                       for value in [ch, fm["title"], *(s for a in rf + mf for s in a)])
        reading_rows.append("\t".join([ch, *map("\x1f".join, rf)]))
        meaning_rows.append("\t".join([ch, fm["title"], *map("\x1f".join, mf)]))
    rd.write_bytes(("\n".join(reading_rows) + "\n").encode())
    md.write_bytes(("\n".join(meaning_rows) + "\n").encode())
    report.update(readingInputSha256=sha(rd.read_bytes()), meaningInputSha256=sha(md.read_bytes()))
    readings, meanings = [], []
    for i, line in enumerate(subprocess.check_output([*command, "read", rd, jobs_file, "512"]).decode().splitlines()):
        ch, kind, key, alternate, pool, count, draws, seed, options = line.split("\t")
        assert (ch, kind.lower(), key, alternate, pool) == jobs[i]
        readings.append(dict(kanji=ch, kind=kind, key=key, alternate=alternate, pool=pool,
            poolSize=int(count), draws=int(draws), firstSeed=None if seed == "-1" else int(seed),
            options=options.split("/") if options else []))
    for line in subprocess.check_output([*command, "meaning", md, jobs_file]).decode().splitlines():
        ch, pool, count, variants, encoded = line.split("\t")
        quartets = [quartet.split(",") for quartet in encoded.split(";")]
        assert len(quartets) == int(variants)
        meanings.append(dict(kanji=ch, pool=pool, poolSize=int(count), seeds=64,
            quartets=[dict(ids=q, labels=[cards[c]["title"] for c in q]) for q in quartets]))
    assert len(readings) == len(jobs) and len(meanings) == 10
report.update(readingResults=readings, meaningResults=meanings,
    limits="Actual pinned Kotlin selectors on JVM with committed article data, filename ordering and explicit pools. Every sampled meaning quartet is retained for semantic review. No scheduler, emulator, handset, arbitrary-pool guarantee or linguistic acceptance. Historical reports retain their original commits.")
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", "utf-8")
hits = [r for r in readings if r["firstSeed"] is not None]
print(json.dumps(dict(commit=args.commit, readingDraws=sum(r["draws"] for r in readings),
    hits=hits, meaningDraws=640, meaningQuartets=sum(len(r["quartets"]) for r in meanings),
    report=str(output), sha256=sha(output.read_bytes())), ensure_ascii=False))
if args.expect_clean:
    assert not hits, "Attested readings still offered as wrong choices"
