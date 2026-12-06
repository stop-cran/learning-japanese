"""Replay private B206 word readings with the byte-bound current native selector."""
from pathlib import Path
import hashlib
import json
import os
import struct
import subprocess

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
BIND = F / "b205-native-source-preselection-v1"
OUT = F / "b206-native-preselection-word-reading-v2"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def section(text, start, end):
    assert text.count(start) == text.count(end) == 1
    return text[text.index(start):text.index(end)]


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists()
binding = json.loads((BIND / "receipt.json").read_bytes())
raw_source = (BIND / "Words.kt").read_bytes()
assert sha(raw_source) == binding["bindings"]["Words.kt"]["sha256"]
text = raw_source.decode().replace("\r\n", "\n")
pieces = [
    section(text, "data class WordCard(", "/** Ask for a separate reading"),
    section(text, "fun hasReadingToLearn(", "/** A first meaning question"),
    section(text, "data class WordOption(", "/**\n * Builds answer options"),
    section(text, "object ReadingOptions {", "/**\n * Decides when to offer"),
]
harness = (F / "b206_probe_word_reading-v2.kt").read_bytes()
native_source = "import kotlin.random.Random\n\n" + "\n".join(pieces) + harness.decode()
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
command = toolchain["command"][:toolchain["command"].index("-d")] + ["-d", str(jar), str(kt)]
result = subprocess.run(command, capture_output=True)
(compiler / "stdout.txt").write_bytes(result.stdout)
(compiler / "stderr.txt").write_bytes(result.stderr)
(compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
assert result.returncode == 0, result.stderr.decode("utf-8")
manifest_bytes = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
inputs, fixture_inputs, cards = {}, {}, []
names = sorted(name for name in manifest["files"] if name.startswith("words/") and name.endswith(".md"))
assert len(names) == 5808
for name in names:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name], name
    inputs[name] = sha(raw)
    meta = yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])
    assert {key for key in meta if "typing" in key.lower()} <= {"typing_hint", "typing_alternatives"}, name
    cards.append(meta)
proposed_path = F / "b206-preselection-v2" / "proposed-words.json"
proposed = json.loads(proposed_path.read_bytes())
assert len(proposed) == 4
for word, meta in proposed.items():
    assert "words/" + word + ".md" not in manifest["files"]
    fixture_inputs[word] = sha(json.dumps(meta, ensure_ascii=False, sort_keys=True).encode())
    cards.append(meta)
with (OUT / "words.bin").open("wb") as stream:
    def integer(value):
        stream.write(struct.pack(">i", value))

    def field(value):
        assert isinstance(value, str)
        raw = value.encode()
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
        fields(card.get("typing_alternatives", []))
command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
           "ReplayKt", str(OUT / "words.bin")]
result = subprocess.run(command, capture_output=True)
(OUT / "stdout.tsv").write_bytes(result.stdout)
(OUT / "stderr.txt").write_bytes(result.stderr)
record = {
    "status": "private-unpublished-four-word-probe", "contentBase": BASE,
    "sourceBinding": binding, "sourceBindingSha256": sha((BIND / "receipt.json").read_bytes()),
    "selectionRevisionSha256": sha((F / "b206-research" / "author-selection-v2.json").read_bytes()),
    "priorFailedProbeSha256": sha((F / "b206-native-preselection-word-reading-v1" / "report.json").read_bytes()),
    "sourceCaptureReuse": "Retained fb79ecd8 source capture; its SHA was freshly re-observed during the B206 kanji preflight. This call rechecks captured bytes, not a fresh download.",
    "typingMetadata": {card["word"]: {key: value for key, value in card.items() if "typing" in key.lower()}
                       for card in cards if any("typing" in key.lower() for key in card)},
    "manifestSha256": sha(manifest_bytes), "contentVersion": manifest["contentVersion"],
    "publishedWordHashes": inputs, "privateFixtureHashes": fixture_inputs,
    "proposedMetadataSha256": sha(proposed_path.read_bytes()),
    "inputSha256": sha((OUT / "words.bin").read_bytes()),
    "sourceFragmentsLfSha256": [sha(piece.encode()) for piece in pieces],
    "harnessSha256": sha(harness), "compiledSourceSha256": sha(kt.read_bytes()),
    "compiledJarSha256": sha(jar.read_bytes()), "toolchainRecordSha256": sha(tool_record.read_bytes()),
    "scriptSha256": sha(Path(__file__).read_bytes()),
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr), "exitCode": result.returncode,
    "expected": {
        "pinFamilies": ["2247960", "1912300", "1277960", "1540250"],
        "supplemental": "The native-unsafe 孟子 proposal is absent. 孟春 uses1912300 sense1 and the inspected Daijisen heading; its obsolete month sense is not an alternate reading.",
        "reuse": "うれしい metadata is unchanged and the native hasReadingToLearn excludes its kana-only identity from reading questions.",
    },
    "limits": [
        "Exact native WordCard, hasReadingToLearn, WordOption and ReadingOptions fragments, apart from package/import relocation.",
        "All actual typingAlternatives are preserved. typing_hint bindings remain recorded but are not consumed by ReadingOptions.",
        "Python YAML serialization, not the native importer/entity/database/ViewModel path.",
        "Four metadata-only proposals, not installed learner words. Their temporary titles are not meaning evidence.",
        "64 seeds in the complete candidate pool, a four-choice small pool, and a separately identified undersized diagnostic.",
        "No app UI, Android runtime, phone, font, typed-answer or installed-app grading test.",
    ],
}
(OUT / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                "utf-8", newline="\n")
assert not subprocess.check_output(["git", "status", "--porcelain"])
print(result.stdout.decode("utf-8"), end="")
print(json.dumps({"exitCode": result.returncode, "published": False}))
raise SystemExit(result.returncode)
