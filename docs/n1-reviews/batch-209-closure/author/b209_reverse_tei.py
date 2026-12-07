"""Probe the retained 弟 question using the already byte-bound native selectors."""
from pathlib import Path
import hashlib
import json
import os
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b209-reverse-tei-native-v1"
PRIOR = F / "b209-native-words" / "reading-draft-v2"
sha = lambda data: hashlib.sha256(data).hexdigest()
assert not OUT.exists()
prior = json.loads((PRIOR / "report.json").read_bytes())
toolpath = F / "b203-native-reading" / "compiler" / "toolchain.json"
tool = json.loads(toolpath.read_bytes())
java = Path(tool["command"][0])
assert sha(java.read_bytes()) == tool["javaSha256"]
for row in tool["jars"].values():
    assert sha(Path(row["path"]).read_bytes()) == row["sha256"]
native = F / "b209-native-words" / "compiler" / "harness.jar"
source = F / "b209-native-words" / "compiler" / "Replay.kt"
inputs = PRIOR / "words.bin"
assert sha(native.read_bytes()) == prior["compiledJarSha256"]
assert sha(source.read_bytes()) == prior["compiledSourceSha256"]
assert sha(inputs.read_bytes()) == prior["inputSha256"]
assert sha((ROOT / "manifest.json").read_bytes()) == prior["manifestSha256"]
OUT.mkdir()
kt = F / "b209_reverse_tei.kt"
jar = OUT / "reverse.jar"
command = tool["command"][:tool["command"].index("-d")]
cp = command.index("-classpath") + 1
command[cp] += os.pathsep + str(native)
command += ["-d", str(jar), str(kt)]
compiled = subprocess.run(command, capture_output=True)
(OUT / "compile-stdout.txt").write_bytes(compiled.stdout)
(OUT / "compile-stderr.txt").write_bytes(compiled.stderr)
assert compiled.returncode == 0, compiled.stderr.decode("utf-8")
run = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
       "-cp", os.pathsep.join([str(jar), str(native), tool["jars"]["kotlin-stdlib"]["path"]]),
       "B209_reverse_teiKt", str(inputs)]
result = subprocess.run(run, capture_output=True)
(OUT / "stdout.tsv").write_bytes(result.stdout)
(OUT / "stderr.txt").write_bytes(result.stderr)
(OUT / "report.json").write_text(json.dumps({
    "androidRevision": prior["androidRevision"],
    "contentVersion": prior["contentVersion"], "manifestSha256": prior["manifestSha256"],
    "priorReportSha256": sha((PRIOR / "report.json").read_bytes()),
    "compiledNativeSourceSha256": sha(source.read_bytes()),
    "nativeJarSha256": sha(native.read_bytes()), "inputSha256": sha(inputs.read_bytes()),
    "harnessSha256": sha(kt.read_bytes()), "probeJarSha256": sha(jar.read_bytes()),
    "toolchainSha256": sha(toolpath.read_bytes()), "compileCommand": command, "runCommand": run,
    "exitCode": result.returncode, "stdoutSha256": sha(result.stdout),
    "stderrSha256": sha(result.stderr),
    "limits": [
        "Reuses the exact native-selector fragments and six-value WordDirection stand-in from the byte-bound current B209 run.",
        "Only the retained 弟 target and new 悌 donor; sixty-four seeds per named pool.",
        "The three/four-card partial pools are controlled selector inputs, not proof of current UI, scheduler, import or phone reachability.",
        "The exclusions case is an in-memory counterfactual, not a content edit or proposed unsupported reading guard.",
    ],
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(result.stdout.decode("utf-8"), end="")
if result.stderr:
    print(result.stderr.decode("utf-8"), end="")
raise SystemExit(result.returncode)
