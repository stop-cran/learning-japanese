"""Exercise literal semantic pairs with the pinned native parser and selector."""
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
OLD = F / "issue73-supported-integrity-1a6dd734e8ab" / "native-source"
OUT = F / "b203-native-meaning"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


label = sys.argv[1]
assert re.fullmatch(r"[a-z0-9-]+", label), label
OUT.mkdir(exist_ok=True)
run = OUT / label
run.mkdir(exist_ok=False)
provenance = json.loads((OLD / "provenance.json").read_bytes())
parser_name = "android/core/src/main/kotlin/io/github/stopcran/kanji/core/content/FrontMatter.kt"
parser_path = OLD.joinpath(*parser_name.split("/"))
parser_raw = parser_path.read_bytes()
assert sha(parser_raw) == provenance["sha256"][parser_name]
selector_path = F / "b203-native-QuizBuilder.kt"
selector_raw = selector_path.read_bytes()
assert sha(selector_raw) == "c3208d21958b053becfbb90fef78877f2ad67caf87b97924ee4f633c0e4c91ee"
parser = parser_raw.decode("utf-8").replace("\r\n", "\n")
selector = selector_raw.decode("utf-8").replace("\r\n", "\n")
assert parser.startswith("package io.github.stopcran.kanji.core.content\n")
assert selector.startswith("package io.github.stopcran.kanji.core.quiz\n\nimport kotlin.random.Random\n")
parser = parser.removeprefix("package io.github.stopcran.kanji.core.content\n")
selector = selector.removeprefix(
    "package io.github.stopcran.kanji.core.quiz\n\nimport kotlin.random.Random\n"
)
harness_path = F / "b203_native_meaning.kt"
source = (
    "import kotlin.random.Random\n"
    "class ContentException(message: String) : RuntimeException(message)\n"
    + parser + "\n" + selector + "\n" + harness_path.read_text("utf-8")
)
toolchain_path = F / "b203-native-reading/compiler/toolchain.json"
toolchain = json.loads(toolchain_path.read_bytes())
java = Path(toolchain["command"][0])
assert sha(java.read_bytes()) == toolchain["javaSha256"]
for row in toolchain["jars"].values():
    assert sha(Path(row["path"]).read_bytes()) == row["sha256"]
compiler = OUT / "compiler"
compiler.mkdir(exist_ok=True)
kt, jar = compiler / "Replay.kt", compiler / "harness.jar"
if not kt.exists():
    kt.write_text(source, "utf-8", newline="\n")
    command = toolchain["command"][:toolchain["command"].index("-d")]
    command += ["-d", str(jar), str(kt)]
    result = subprocess.run(command, capture_output=True)
    (compiler / "stdout.txt").write_bytes(result.stdout)
    (compiler / "stderr.txt").write_bytes(result.stderr)
    (compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
    assert result.returncode == 0, result.stderr.decode("utf-8")
assert kt.read_text("utf-8") == source and jar.is_file()
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
names = sorted(name for name in manifest["files"] if name.startswith("kanji/") and name.endswith(".md"))
hashes = {}
with (run / "kanji.bin").open("wb") as stream:
    stream.write(struct.pack(">i", len(names)))
    for name in names:
        raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
        hashes[name] = sha(raw)
        assert hashes[name] == manifest["files"][name], name
        for field in (name[6:-3].encode("utf-8"), raw):
            stream.write(struct.pack(">i", len(field)))
            stream.write(field)
command = [
    str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
    "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
    "ReplayKt", str(run / "kanji.bin"),
]
result = subprocess.run(command, capture_output=True)
(run / "stdout.tsv").write_bytes(result.stdout)
(run / "stderr.txt").write_bytes(result.stderr)
record = {
    "androidRevision": "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07",
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "allKanjiHashes": hashes, "inputSha256": sha((run / "kanji.bin").read_bytes()),
    "parserSha256": sha(parser_raw), "selectorSha256": sha(selector_raw),
    "harnessSha256": sha(harness_path.read_bytes()),
    "compiledSourceSha256": sha(kt.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainRecordSha256": sha(toolchain_path.read_bytes()),
    "exitCode": result.returncode,
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    "limits": [
        "Actual retained c253e650 FrontMatter and exact c253e650 QuizBuilder; only package/import relocation.",
        "ContentException is a compile stand-in; valid-header tests do not exercise that exception path.",
        "Literal nine-pair expectations are independent of metadata; two pool orders and 64 seeds each.",
        "Four-card partial fixtures include only the pair plus inspected 土 and 犬; two wrong alternatives remain after guarding.",
        "Full-pool execution is sampled, not exhaustive random reachability or linguistic certification.",
        "Not the importer, KanjiEntity/database, UI, native Android runtime, font or physical-device path.",
        "Existing hash-bound Java/Kotlin artifacts reused without dependency downloads.",
    ],
}
(run / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                               "utf-8", newline="\n")
print(result.stdout.decode("utf-8"))
print(json.dumps({"label": label, "exitCode": result.returncode,
                  "contentVersion": manifest["contentVersion"]}, ensure_ascii=False))
raise SystemExit(result.returncode)
