"""Reproduce the three consistency findings against the unchanged signed candidate."""
from pathlib import Path
import hashlib
import json
import os
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "bb68643ca658ebbc8b895b06778a4246c76bdfed"
OUT = F / "b210-review-red-v1"
digest = lambda raw: hashlib.sha256(raw).hexdigest()
assert not OUT.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SHA
manifest = subprocess.check_output(["git", "show", SHA + ":manifest.json"])
mf = digest(manifest)
old = F / "b210-native-type-draft-v2"
previous = json.loads((old / "report.json").read_bytes())
assert previous["manifestSha256"] == mf
tool_file = F / "b204-native-shaku-probe" / "compiler" / "toolchain.json"
assert digest(tool_file.read_bytes()) == previous["toolchainSha256"]
tool = json.loads(tool_file.read_bytes())
java = Path(tool["command"][0])
assert digest(java.read_bytes()) == tool["javaSha256"]
assert all(digest(Path(row["path"]).read_bytes()) == row["sha256"]
           for row in tool["jars"].values())
app = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
assert subprocess.check_output(["git", "-C", str(app), "rev-parse", "HEAD"]).decode().strip() == previous["androidRevision"]
core = app / "core" / "build" / "libs" / "core.jar"
assert digest(core.read_bytes()) == previous["coreJarSha256"]
lib = os.pathsep.join([str(core), tool["jars"]["kotlin-stdlib"]["path"]])
OUT.mkdir()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


driver = F / "b210_review_meaning.kt"
jar = OUT / "meaning.jar"
cp = tool["command"][tool["command"].index("-cp") + 1]
compile_command = [
    str(java), "-Xmx448m", "-cp", cp, "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
    "-nowarn", "-no-reflect", "-no-stdlib", "-jvm-target", "17",
    "-classpath", lib, "-d", str(jar), str(driver),
]
compiled = subprocess.run(compile_command, capture_output=True, timeout=120)
(OUT / "compile-stdout.txt").write_bytes(compiled.stdout)
(OUT / "compile-stderr.txt").write_bytes(compiled.stderr)
assert compiled.returncode == 0, compiled.stderr.decode()
old_kanji = F / "b210-native-kanji-v1" / "meaning-draft-v2"
kanji_record = json.loads((old_kanji / "report.json").read_bytes())
data_file = old_kanji / "kanji.bin"
assert kanji_record["manifestSha256"] == mf
assert digest(data_file.read_bytes()) == kanji_record["inputSha256"]
meaning_command = [
    str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
    "-cp", os.pathsep.join([str(jar), lib]), "B210_review_meaningKt", str(data_file),
]
meaning = subprocess.run(meaning_command, capture_output=True, timeout=120)
(OUT / "meaning-stdout.tsv").write_bytes(meaning.stdout)
(OUT / "meaning-stderr.txt").write_bytes(meaning.stderr)
assert meaning.returncode == 1
assert meaning.stdout.decode().splitlines()[-1] == "result\tmeaning-review\t2071\t384\t384"

type_jar = old / "harness.jar"
assert digest(type_jar.read_bytes()) == previous["compiledJarSha256"]
stage = json.loads((old / "installed.json").read_bytes())
original_input = (old / "installed-input.tsv").read_bytes()
assert digest(original_input) == stage["inputSha256"]
additional = [("速い", "捷い"), ("速い", "疾い"), ("速い", "早い"), ("押捺", "押なつ")]
extra = "".join("\t".join(("T", *row)) + "\n" for row in additional).encode()
(OUT / "additional-type-cases.tsv").write_bytes(extra)
data = original_input + extra
cache = Path.home() / ".gradle" / "caches" / "modules-2" / "files-2.1" / "org.jetbrains.kotlinx"
deps = []
for module in ("kotlinx-serialization-core-jvm", "kotlinx-serialization-json-jvm"):
    dep, = (cache / module / "1.8.1").glob(f"*/{module}-1.8.1.jar")
    assert digest(dep.read_bytes()) == previous["runtimeDependencySha256"][dep.name]
    deps.append(dep)
type_command = [
    str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
    "-cp", os.pathsep.join([str(type_jar), lib, *map(str, deps)]), "N1ReviewedSpellingTypeKt",
]
typed = subprocess.run(type_command, input=data, capture_output=True, timeout=120)
(OUT / "type-stdout.tsv").write_bytes(typed.stdout)
(OUT / "type-stderr.txt").write_bytes(typed.stderr)
assert typed.returncode == 0
lines = typed.stdout.decode().splitlines()
before = (old / "installed-stdout.tsv").read_text("utf-8").splitlines()
assert lines[:36] == before[:-1] and lines[-1] == "summary\t5833\t40"
observations = [line.split("\t") for line in lines[:-1]]
selected = [row for row in observations
            if (row[0], row[1]) in additional + [("押捺", "押印"), ("押捺", "捺印")]]
assert len(selected) == 6 and all(row[4] == "Wrong" and row[6] == "-" for row in selected)
save("receipt.json", {
    "snapshot": SHA, "manifestSha256": mf, "contentVersion": json.loads(manifest)["contentVersion"],
    "androidRevision": previous["androidRevision"], "coreJarSha256": digest(core.read_bytes()),
    "toolchainSha256": digest(tool_file.read_bytes()),
    "meaning": {
        "command": meaning_command, "compileCommand": compile_command,
        "harnessSha256": digest(driver.read_bytes()), "jarSha256": digest(jar.read_bytes()),
        "inputSource": str(data_file.relative_to(F)), "inputSha256": kanji_record["inputSha256"],
        "exitCode": meaning.returncode, "draws": 384, "collisions": 384,
        "expectedRed": True, "stdoutSha256": digest(meaning.stdout),
    },
    "type": {
        "command": type_command, "jarSha256": digest(type_jar.read_bytes()),
        "baseInput": str((old / "installed-input.tsv").relative_to(F)),
        "baseInputSha256": stage["inputSha256"], "appendedCases": additional,
        "inputSha256": digest(data), "exitCode": typed.returncode,
        "cases": 40, "original36RowsUnchanged": True, "observedProblemRows": selected,
        "stdoutSha256": digest(typed.stdout),
    },
    "limits": [
        "Unchanged real core and frozen input, not a header-substitution or selector reimplementation.",
        "The Meaning failure is expected reproduction evidence, not an accepted gate.",
        "Type Wrong is a grading observation; dictionary and visible-clue evidence separately establish why it matters.",
        "Four appended cases expose related spelling boundaries without manufacturing alias IDs.",
        "No app UI, importer, scheduler, Android phone or font test.",
    ],
})
print(meaning.stdout.decode())
for row in selected:
    print("\t".join(row))
print("Expected reproduction captured; candidate unchanged and unaccepted.")
