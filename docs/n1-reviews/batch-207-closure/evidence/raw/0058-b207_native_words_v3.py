"""Replay installed word metadata with byte-bound native reading/meaning selectors."""
from pathlib import Path
import hashlib
import json
import os
import re
import struct
import subprocess
import sys

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
BIND = F / "b205-native-source-preselection-v1"
OUT = F / "b207-native-words-v3"
mode, label = sys.argv[1:3]
assert mode in ("reading", "meaning") and re.fullmatch(r"[a-z0-9-]+", label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def section(text, start, end):
    assert text.count(start) == text.count(end) == 1
    return text[text.index(start):text.index(end)]


run = OUT / (mode + "-" + label)
assert not run.exists()
binding_path = BIND / "receipt.json"
binding = json.loads(binding_path.read_bytes())
raw_source = (BIND / "Words.kt").read_bytes()
assert sha(raw_source) == binding["bindings"]["Words.kt"]["sha256"]
text = raw_source.decode().replace("\r\n", "\n")
pieces = [
    section(text, "data class WordCard(", "/** Ask for a separate reading"),
    section(text, "fun hasReadingToLearn(", "/** A first meaning question"),
    section(text, "data class WordOption(", "/**\n * Builds answer options"),
    section(text, "object WordQuizBuilder {", "/**\n * Options for the reading quiz"),
    section(text, "object ReadingOptions {", "/**\n * Decides when to offer"),
]
cases_path = F / "b207-word-cases-v2.json"
cases = json.loads(cases_path.read_bytes())
pairs = sorted({tuple(sorted((word, other)))
                for word, others in cases["directGuards"].items() for other in others})
assert len(pairs) == cases["uniquePairCount"] == 21
harness_path = F / "b207_native_words_v3.kt"
harness = harness_path.read_text("utf-8")
assert harness.count("/* LITERAL_PAIRS */") == 1
literal = ",\n        ".join(json.dumps(a, ensure_ascii=False) + " to " +
                             json.dumps(b, ensure_ascii=False) for a, b in pairs)
harness = harness.replace("/* LITERAL_PAIRS */", literal)
native_source = (
    "import kotlin.random.Random\n"
    "enum class WordDirection { JpToEn, EnToJp, Reading, Type, Picture, WordToPicture }\n\n"
    + "\n".join(pieces) + harness
)
tool_record = F / "b203-native-reading" / "compiler" / "toolchain.json"
toolchain = json.loads(tool_record.read_bytes())
java = Path(toolchain["command"][0])
assert sha(java.read_bytes()) == toolchain["javaSha256"]
for row in toolchain["jars"].values():
    assert sha(Path(row["path"]).read_bytes()) == row["sha256"]
run.mkdir(parents=True)
compiler = OUT / "compiler"
compiler.mkdir(exist_ok=True)
kt, jar = compiler / "Replay.kt", compiler / "harness.jar"
if not kt.exists():
    kt.write_text(native_source, "utf-8", newline="\n")
    command = toolchain["command"][:toolchain["command"].index("-d")] + ["-d", str(jar), str(kt)]
    result = subprocess.run(command, capture_output=True)
    (compiler / "stdout.txt").write_bytes(result.stdout)
    (compiler / "stderr.txt").write_bytes(result.stderr)
    (compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
    assert result.returncode == 0, result.stderr.decode("utf-8")
assert kt.read_text("utf-8") == native_source and jar.is_file()
manifest_bytes = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
inputs, cards = {}, []
names = sorted(name for name in manifest["files"] if name.startswith("words/") and name.endswith(".md"))
assert len(names) == 5818
for name in names:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name], name
    inputs[name] = sha(raw)
    meta = yaml.safe_load(raw.decode("utf-8-sig").split("---", 2)[1])
    assert {key for key in meta if "typing" in key.lower()} <= {"typing_hint", "typing_alternatives"}, name
    cards.append(meta)
with (run / "words.bin").open("wb") as stream:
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
           "ReplayKt", str(run / "words.bin"), mode]
result = subprocess.run(command, capture_output=True)
(run / "stdout.tsv").write_bytes(result.stdout)
(run / "stderr.txt").write_bytes(result.stderr)
record = {
    "status": "installed-unpublished-candidate", "mode": mode,
    "androidRevision": "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20",
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "uncommittedChangesIncluded": bool(subprocess.check_output(["git", "status", "--porcelain"]).strip()),
    "sourceBindingSha256": sha(binding_path.read_bytes()), "nativeWordsSha256": sha(raw_source),
    "manifestSha256": sha(manifest_bytes), "contentVersion": manifest["contentVersion"],
    "allWordHashes": inputs, "inputSha256": sha((run / "words.bin").read_bytes()),
    "sourceFragmentsLfSha256": [sha(piece.encode()) for piece in pieces],
    "literalCasesSha256": sha(cases_path.read_bytes()), "literalMeaningPairs": pairs,
    "harnessTemplateSha256": sha(harness_path.read_bytes()),
    "compiledSourceSha256": sha(kt.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainRecordSha256": sha(tool_record.read_bytes()),
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr), "exitCode": result.returncode,
    "resultLines": [line for line in result.stdout.decode("utf-8").splitlines() if line.startswith("result\t")],
    "typingAlternativesPassed": {card["word"]: card["typing_alternatives"]
                                 for card in cards if "typing_alternatives" in card},
    "typingHintSourceRecords": sum("typing_hint" in card for card in cards),
    "limits": [
        "Exact native WordCard, hasReadingToLearn, WordOption, WordQuizBuilder and ReadingOptions fragments.",
        "A six-value WordDirection compile stand-in supplies identities, not scheduling, gating or UI properties.",
        "Python YAML serialization supplies all eleven WordCard constructor fields, including actual typingAlternatives; not the native importer/entity/database path.",
        "The actual typing_hint source fields are not consumed by these selectors; no typed-answer claim.",
        "Meaning counterfactual removes only six new words' direct exclusions from the current corpus; it is not an earlier published snapshot.",
        "Both meaning directions, pair/neutral targets and two pool orders use 64 seeds. Three returned choices are distinct from four-choice availability.",
        "Reading includes two full-pool orders, a stocked small pool, an explicitly undersized diagnostic pool (one through four options), and each actual alternate-reading holder with 猫 and 犬. The v1 harness wrongly required at least two undersized options for 岩, whose reading has no generated mutations; that author-harness assertion is corrected, not an app/content change.",
        "The unsafe unpublished 巌/いわお word has been removed after the preserved v2 witness; its reading is source-only on the kanji card. Retained 峰 also protects ね, separately counted as a pre-existing issue70 diagnostic. Other protected sets contain their source-verified primary reading, not a guarantee that unrecorded readings are impossible.",
        "These are actual installed articles, with no synthetic replacements. Any new-word protected-reading exposure fails; the pre-existing 峰 diagnostic is reported separately, never called a clean result.",
        "Finite JVM selection witnesses, not exhaustive random, arbitrary-pool, full-app, Android, device, font or linguistic certification.",
    ],
}
(run / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                "utf-8", newline="\n")
print("\n".join(record["resultLines"]))
print(json.dumps({"mode": mode, "exitCode": result.returncode,
                  "contentVersion": manifest["contentVersion"], "report": str(run / "report.json")}))
raise SystemExit(result.returncode)
