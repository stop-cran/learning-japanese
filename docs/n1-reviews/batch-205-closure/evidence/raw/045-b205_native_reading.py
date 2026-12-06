"""Replay installed kanji readings without the rejected private 納 overlay."""
from pathlib import Path
import hashlib
import json
import os
import re
import struct
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
BIND = F / "b205-native-source-preselection-v1"
label = sys.argv[1]
assert re.fullmatch(r"[a-z0-9-]+", label)
OUT = F / "b205-native-reading" / label


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def section(text, start, end):
    assert text.count(start) == text.count(end) == 1
    return text[text.index(start):text.index(end)]


assert not OUT.exists()
binding_path = BIND / "receipt.json"
binding = json.loads(binding_path.read_bytes())
for name, row in binding["bindings"].items():
    assert sha((BIND / name).read_bytes()) == row["sha256"]
    if name != "Words.kt":
        assert row["byteIdentical"], name
old_words = (F / "b204-native-source-author-v2" / "Words.kt").read_text("utf-8")
new_words = (BIND / "Words.kt").read_text("utf-8")
addition = (
    "    /** Exact written-word IDs accepted only for this word's Type prompt. */\n"
    "    val typingAlternatives: List<String> = emptyList(),\n"
)
assert new_words.count(addition) == 1 and new_words.replace(addition, "") == old_words
provenance = json.loads((OLD / "provenance.json").read_bytes())
for name, digest in provenance["sha256"].items():
    assert sha((OLD / name).read_bytes()) == digest, name
prefix = (OLD / "derived/Replay.kt").read_text("utf-8")
prefix = prefix[:prefix.index("\nfun main(args: Array<String>) {")]
old_card = section(old_words, "data class WordCard(", "/** Ask for a separate reading")
new_card = section(new_words, "data class WordCard(", "/** Ask for a separate reading")
assert prefix.count(old_card) == 1
prefix = prefix.replace(old_card, new_card)
native = (BIND / "KanjiReadings.kt").read_text("utf-8")
fragment = section(native, "/** [on] and [kun]", "/** One reading card:")
old_harness = F / "b205_probe_kanji_reading.kt"
harness = old_harness.read_text("utf-8")
changes = {
    '    val newNou = oldNou.copy(askOn = listOf("ナッ", "ノウ"))\n'
    '    val all = tagged.map { if (it.first.kanji == "納") newNou else it.first }':
        '    val all = tagged.map { it.first }\n'
        '    val currentNou = all.single { it.kanji == "納" }\n'
        '    check(currentNou == oldNou)',
    '    check(newNou.quizKeys(on) == listOf("なっ", "のう"))':
        '    check(currentNou.quizKeys(on) == listOf("なっ"))\n'
        '    check(currentNou.quizKeys(kun) == listOf("おさめる"))',
    '    exercise("Current-All", newNou, on, "なっ", nouReadings, all)\n'
    '    exercise("Current-All", newNou, on, "のう", nouReadings, all)\n'
    '    exercise("Current-Starter+納", newNou, on, "のう", nouReadings,\n'
    '        (starter + newNou).distinctBy { it.kanji })':
        '    exercise("Current-All", currentNou, on, "なっ", nouReadings, all)\n'
        '    exercise("Current-Starter+納", currentNou, on, "なっ", nouReadings,\n'
        '        (starter + currentNou).distinctBy { it.kanji })\n'
        '    exercise("Baseline-All", oldNou, kun, "おさめる", nouReadings, baseline)\n'
        '    exercise("Current-All", currentNou, kun, "おさめる", nouReadings, all)\n'
        '    exercise("Current-Starter+納", currentNou, kun, "おさめる", nouReadings,\n'
        '        (starter + currentNou).distinctBy { it.kanji })',
    'newNou.quizKeys(on).joinToString(",")': 'currentNou.quizKeys(on).joinToString(",")',
}
for before, after in changes.items():
    assert harness.count(before) == 1, before
    harness = harness.replace(before, after)
assert "newNou" not in harness and 'copy(askOn' not in harness
source = prefix + "\n" + fragment + harness
tool_record = F / "b203-native-reading" / "compiler" / "toolchain.json"
toolchain = json.loads(tool_record.read_bytes())
java = Path(toolchain["command"][0])
assert sha(java.read_bytes()) == toolchain["javaSha256"]
for row in toolchain["jars"].values():
    assert sha(Path(row["path"]).read_bytes()) == row["sha256"]
OUT.mkdir(parents=True)
compiler = OUT / "compiler"
compiler.mkdir()
kt, jar = compiler / "Replay.kt", compiler / "harness.jar"
kt.write_text(source, "utf-8", newline="\n")
(OUT / "harness.kt").write_text(harness, "utf-8", newline="\n")
command = toolchain["command"][:toolchain["command"].index("-d")] + ["-d", str(jar), str(kt)]
result = subprocess.run(command, capture_output=True)
(compiler / "stdout.txt").write_bytes(result.stdout)
(compiler / "stderr.txt").write_bytes(result.stderr)
(compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
assert result.returncode == 0, result.stderr.decode("utf-8")
manifest_bytes = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
inputs, cards = {}, {}
for name, digest in manifest["files"].items():
    if not name.startswith("kanji/") or not name.endswith(".md"):
        continue
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == digest, name
    inputs[name] = sha(raw)
    cards[name[6:-3]] = raw
assert len(cards) == 2045 and set("叶哉啄喬嘉圭") <= cards.keys()
with (OUT / "kanji.bin").open("wb") as stream:
    stream.write(struct.pack(">i", len(cards)))
    for c, raw in sorted(cards.items()):
        for field in (c.encode(), raw):
            stream.write(struct.pack(">i", len(field)))
            stream.write(field)
command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
           "ReplayKt", str(OUT / "kanji.bin")]
result = subprocess.run(command, capture_output=True)
(OUT / "stdout.tsv").write_bytes(result.stdout)
(OUT / "stderr.txt").write_bytes(result.stderr)
record = {
    "status": "installed-unpublished-candidate",
    "androidRevision": "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20",
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "uncommittedChangesIncluded": bool(subprocess.check_output(["git", "status", "--porcelain"]).strip()),
    "sourceBindingSha256": sha(binding_path.read_bytes()),
    "manifestSha256": sha(manifest_bytes), "contentVersion": manifest["contentVersion"],
    "allKanjiHashes": inputs, "inputSha256": sha((OUT / "kanji.bin").read_bytes()),
    "nativeFragmentLfSha256": sha(fragment.encode()), "harnessSha256": sha(harness.encode()),
    "retainedPrefixLfSha256": sha(prefix.encode()),
    "compiledSourceSha256": sha(kt.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainRecordSha256": sha(tool_record.read_bytes()),
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr), "exitCode": result.returncode,
    "resultLines": [line for line in result.stdout.decode("utf-8").splitlines()
                    if line.startswith(("result\t", "projection\t"))],
    "retainedNouOverlayAdopted": False,
    "limits": [
        "All 2045 installed manifest-bound kanji; no proposed headers or private reading activation overlaid.",
        "Actual current FrontMatter parser, ReadingCard and KanjiReadingQuiz fragment with retained hash-bound compile stand-ins.",
        "Baseline pools remove only the six additions; retained metadata equality to the accepted base is a separate canonical-audit assertion.",
        "Seven selected raw readings project to six new native prompts; retained 納 remains ナッ-only on and おさ.める kun.",
        "64 Kotlin seeds per named full/N1/Starter/one-holder fixture; not exhaustive arbitrary-pool safety.",
        "喬/ぎょう remains a conservative lower-authority alternative, not a frozen metadata reading.",
        "Not the importer, database, app UI, Android runtime, phone, font or linguistic-certification path.",
    ],
}
(OUT / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                "utf-8", newline="\n")
print("\n".join(record["resultLines"]))
print(json.dumps({"exitCode": result.returncode, "contentVersion": manifest["contentVersion"]}))
raise SystemExit(result.returncode)
