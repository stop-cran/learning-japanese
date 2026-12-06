"""Run native selector sensitivity control, then the private B206 candidates."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import struct
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "12d2748770667f2a39a975d090d441b1b11e4733"
APP = "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
BIND = F / "b205-native-source-preselection-v1"
OUT = F / "b206-native-preselection-reading-v1"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def section(text, start, end):
    assert text.count(start) == text.count(end) == 1
    return text[text.index(start):text.index(end)]


def record(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not subprocess.check_output(["git", "status", "--porcelain"])
assert not OUT.exists()
env = dict(os.environ)
env["GH_TOKEN"] = subprocess.check_output(
    ["gh", "auth", "token", "--user", "stop-cran"], text=True).strip()
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"], env=env, text=True).strip() == "stop-cran"
observed_app = subprocess.check_output(
    ["gh", "api", "repos/stop-cran/kanji-cards-android/commits/main", "--jq", ".sha"],
    env=env, text=True).strip()
assert observed_app == APP
observed_at = datetime.now(timezone.utc).isoformat()
binding = json.loads((BIND / "receipt.json").read_bytes())
assert binding["observedMain"] == observed_app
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
harness = (F / "b206_probe_kanji_reading.kt").read_bytes()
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
record(compiler / "command.json", command)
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
assert len(cards) == 2045
proposed_path = F / "b206-preselection" / "proposed-kanji.json"
proposed = json.loads(proposed_path.read_bytes())
assert set(proposed) == set("奎嬉孟宏宥")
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
control = subprocess.run(command + ["unsafe-control"], capture_output=True)
(OUT / "control-stdout.tsv").write_bytes(control.stdout)
(OUT / "control-stderr.txt").write_bytes(control.stderr)
assert control.returncode != 0 and b"Attested alternatives appeared as wrong options" in control.stderr
result = subprocess.run(command + ["candidate"], capture_output=True)
(OUT / "stdout.tsv").write_bytes(result.stdout)
(OUT / "stderr.txt").write_bytes(result.stderr)
record(OUT / "report.json", {
    "status": "private-unpublished-five-candidate-probe", "contentBase": BASE,
    "observedAppMain": observed_app, "observedAtUtc": observed_at,
    "sourceBinding": binding, "sourceBindingSha256": sha((BIND / "receipt.json").read_bytes()),
    "sourceBindingDisposition": "Fresh app-head observation equals the immutable commit of the retained four-file capture; every retained file hash was rechecked. This is reuse of the exact source capture, not a fresh download. The current WordCard declaration, including default-empty typingAlternatives, replaces the older declaration in the retained prefix.",
    "manifestSha256": sha(manifest_bytes), "contentVersion": manifest["contentVersion"],
    "publishedKanjiHashes": inputs, "privateFixtureHashes": fixture_inputs,
    "proposedMetadataSha256": sha(proposed_path.read_bytes()),
    "inputSha256": sha((OUT / "kanji.bin").read_bytes()),
    "nativeFragmentLfSha256": sha(fragment.encode()), "harnessSha256": sha(harness),
    "compiledSourceSha256": sha(kt.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainRecordSha256": sha(tool_record.read_bytes()),
    "control": {
        "description": "Sensitivity control only: deliberately prefer 万 for 孟, exposing source-verified non-frozen マン. Never a published or authored card.",
        "exitCode": control.returncode, "stdoutSha256": sha(control.stdout), "stderrSha256": sha(control.stderr),
    },
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr), "exitCode": result.returncode,
    "limits": [
        "2045 existing manifest-bound kanji plus five private metadata proposals; no learner drafts installed.",
        "Actual FrontMatter parser, ReadingCard and KanjiReadingQuiz fragments; retained prefix stand-ins and extraction boundaries remain.",
        "Five selected raw readings give five full native keys, including うれしい and なだめる, not truncated okurigana stems.",
        "64 seeds per N1/All/Starter+target/one-holder pool; holder search uses ask(kind), as the actual donor selector does, not only the first three scheduled keys.",
        "Extra source-only readings include qualified historical character glosses as conservative never-wrong inputs, not modern spelling claims.",
        "Priority guards depend on donor availability. No exhaustive arbitrary/custom/sparse/learned-state-pool safety is established.",
        "No app importer, ViewModel, Type grading, device, phone, font or linguistic certification; no dependency download."
    ],
})
assert not subprocess.check_output(["git", "status", "--porcelain"])
print("CONTROL", control.stdout.decode("utf-8").splitlines()[-1], "exit", control.returncode)
print(result.stdout.decode("utf-8"), end="")
print(json.dumps({"exitCode": result.returncode, "published": False}))
raise SystemExit(result.returncode)
