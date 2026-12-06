"""Exercise distinct divine-aid/luck options through the unchanged native word selector."""
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b204-review-native-word-contrast-v1"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
label = sys.argv[1]
assert re.fullmatch(r"[a-z0-9-]+", label)
run = OUT / label
assert not run.exists()
prior = json.loads((F / "b204-native-guards/six-author-v2/report.json").read_bytes())
original = (F / "b200-native-guards/compiler/Replay.kt").read_bytes()
assert sha(original) == prior["compiledSourceSha256"]
source = original.decode("utf-8").split("fun main(args: Array<String>) {", 1)[0]
source += (F / "b204_word_contrast_probe.kt").read_text("utf-8")
toolchain_path = F / "b203-native-reading/compiler/toolchain.json"
toolchain = json.loads(toolchain_path.read_bytes())
java = toolchain["command"][0]
assert sha(Path(java).read_bytes()) == toolchain["javaSha256"]
for value in toolchain["jars"].values():
    assert sha(Path(value["path"]).read_bytes()) == value["sha256"]
compiler = OUT / "compiler"
compiler.mkdir(parents=True, exist_ok=True)
kt, jar = compiler / "Replay.kt", compiler / "harness.jar"
if not kt.exists():
    kt.write_text(source, "utf-8", newline="\n")
    command = toolchain["command"][:toolchain["command"].index("-d")]
    command += ["-d", str(jar), str(kt)]
    compiled = subprocess.run(command, capture_output=True)
    (compiler / "stdout.txt").write_bytes(compiled.stdout)
    (compiler / "stderr.txt").write_bytes(compiled.stderr)
    (compiler / "command.json").write_text(json.dumps(command, indent=2) + "\n", "utf-8")
    assert compiled.returncode == 0, compiled.stderr.decode("utf-8")
assert kt.read_bytes().decode("utf-8") == source and jar.is_file()
run.mkdir()
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
names = sorted(name for name in manifest["files"] if name.startswith("words/") and name.endswith(".md"))
hashes = {}
with (run / "words.bin").open("wb") as stream:
    stream.write(struct.pack(">i", len(names)))
    for name in names:
        raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
        hashes[name] = sha(raw)
        assert hashes[name] == manifest["files"][name], name
        for value in (name[6:-3].encode("utf-8"), raw):
            stream.write(struct.pack(">i", len(value)))
            stream.write(value)
command = [java, "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
           "ReplayKt", str(run / "words.bin")]
result = subprocess.run(command, capture_output=True)
(run / "stdout.tsv").write_bytes(result.stdout)
(run / "stderr.txt").write_bytes(result.stderr)
record = {
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "headAtRun": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "allWordHashes": hashes, "inputSha256": sha((run / "words.bin").read_bytes()),
    "priorNativeReportSha256": sha((F / "b204-native-guards/six-author-v2/report.json").read_bytes()),
    "originalCompiledSourceSha256": sha(original), "compiledSourceSha256": sha(kt.read_bytes()),
    "compiledJarSha256": sha(jar.read_bytes()), "toolchainRecordSha256": sha(toolchain_path.read_bytes()),
    "exitCode": result.returncode, "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    "literalContrasts": [["天佑", "運"], ["天佑", "幸運"]],
    "limits": [
        "Unchanged native parser, entity adapters and selector from the previously source-bound compiled replay; only the main test driver changes.",
        "Four-card pools use each inspected pair plus camera and hotel, both target directions and both meaning modes, sixteen Kotlin seeds.",
        "Actual candidate inputs with CRLF-to-LF normalization, not the full importer, Android UI or physical device.",
        "Expected distinctness is an editorial judgment grounded in the inspected exact labels, complete word articles and dictionary senses, not a property inferred from the selector."
    ],
}
(run / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(result.stdout.decode("utf-8"), end="")
raise SystemExit(result.returncode)
