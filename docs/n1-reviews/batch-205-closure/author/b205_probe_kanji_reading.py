"""Use current native sources to test six private proposals before learner authoring."""
from pathlib import Path
import hashlib
import json
import os
import struct
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "03ab49d3433cd84540495b3de317877f33a68f0f"
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
BIND = F / "b205-native-source-preselection-v1"
OUT = F / "b205-native-preselection-reading-v1"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def section(text, start, end):
    assert text.count(start) == text.count(end) == 1
    return text[text.index(start):text.index(end)]


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists()
binding = json.loads((BIND / "receipt.json").read_bytes())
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
harness = (F / "b205_probe_kanji_reading.kt").read_bytes()
source = prefix + "\n" + fragment + harness.decode()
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
kt.write_text(source, "utf-8", newline="\n")
command = toolchain["command"][:toolchain["command"].index("-d")] + ["-d", str(jar), str(kt)]
result = subprocess.run(command, capture_output=True)
(compiler / "stdout.txt").write_bytes(result.stdout)
(compiler / "stderr.txt").write_bytes(result.stderr)
(compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
assert result.returncode == 0, result.stderr.decode("utf-8")

manifest_bytes = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
inputs, fixture_inputs, cards = {}, {}, {}
for name, digest in manifest["files"].items():
    if not name.startswith("kanji/") or not name.endswith(".md"):
        continue
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == digest
    inputs[name] = sha(raw)
    cards[name[6:-3]] = raw
assert len(cards) == 2039
proposed_path = F / "b205-preselection" / "proposed-kanji.json"
proposed = json.loads(proposed_path.read_bytes())
assert set(proposed) == set("叶哉啄喬嘉圭")
for c, meta in proposed.items():
    assert c not in cards
    text = "---\n" + "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}"
                              for key, value in meta.items()) + "\n---\n"
    cards[c] = text.encode()
    fixture_inputs[c] = sha(cards[c])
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
    "status": "private-unpublished-six-candidate-probe", "contentBase": BASE,
    "sourceBinding": binding, "sourceBindingSha256": sha((BIND / "receipt.json").read_bytes()),
    "sourceBindingDisposition": "The original whole-file rebind exited 1 because Words.kt gained typingAlternatives. Exact comparison establishes that this default-empty WordCard field is the only change. This harness substitutes the complete current WordCard declaration, not just the old field count. Other three files and all other Words.kt bytes remain identical.",
    "manifestSha256": sha(manifest_bytes), "contentVersion": manifest["contentVersion"],
    "publishedKanjiHashes": inputs, "privateFixtureHashes": fixture_inputs,
    "proposedMetadataSha256": sha(proposed_path.read_bytes()),
    "inputSha256": sha((OUT / "kanji.bin").read_bytes()),
    "nativeFragmentLfSha256": sha(fragment.encode()), "harnessSha256": sha(harness),
    "compiledSourceSha256": sha(kt.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainRecordSha256": sha(tool_record.read_bytes()),
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr), "exitCode": result.returncode,
    "limits": [
        "All 2039 manifest-bound existing kanji plus six private metadata-only proposals, not installed learner cards.",
        "Actual current FrontMatter parser, ReadingCard and KanjiReadingQuiz fragment; retained prefix stand-ins remain disclosed.",
        "Seven proposed raw reading selections become six native reading prompts; two retained 納 on prompts are tested separately before/after.",
        "64 Kotlin seeds per named pool, including one-holder pools for literal attested alternatives; not exhaustive arbitrary-pool safety.",
        "喬/ぎょう is a conservative lower-authority alternative; it is not a new frozen metadata reading.",
        "No app import/database/UI/Android/phone/font or linguistic certification; no dependency download.",
    ],
}
(OUT / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                "utf-8", newline="\n")
assert not subprocess.check_output(["git", "status", "--porcelain"])
print(result.stdout.decode("utf-8"), end="")
print(json.dumps({"exitCode": result.returncode, "published": False}))
raise SystemExit(result.returncode)
