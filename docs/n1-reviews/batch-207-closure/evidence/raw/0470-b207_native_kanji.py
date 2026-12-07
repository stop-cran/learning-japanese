"""Replay B207 through the existing, hash-bound real Android core JAR."""
from pathlib import Path
import hashlib
import json
import os
import re
import struct
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
APP = "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
ANDROID = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
OUT = F / "b207-native-kanji"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def git(*args):
    return subprocess.check_output(["git", "--no-pager", "-c", "core.longpaths=true",
                                    "-C", str(ANDROID), *args])


mode, label = sys.argv[1:3]
assert mode in ("reading", "meaning") and re.fullmatch("[a-z0-9-]+", label)
run = OUT / f"{mode}-{label}"
assert not run.exists()
assert git("rev-parse", "HEAD").decode().strip() == APP
assert not git("status", "--porcelain", "--untracked-files=no")
core = ANDROID / "core" / "build" / "libs" / "core.jar"
assert sha(core.read_bytes()) == "bd178c1a06a38d54da3d7babbefe17e67269a2fa5178e9f12c088c91480ce7a0"
tool_file = F / "b204-native-shaku-probe" / "compiler" / "toolchain.json"
assert sha(tool_file.read_bytes()) == "b4ab43cf177a87976252bd5ebfc2d936e33f2f4a4cffbf91c267279d2d5797ed"
tool = json.loads(tool_file.read_bytes())
java = Path(tool["command"][0])
assert sha(java.read_bytes()) == tool["javaSha256"]
assert all(sha(Path(v["path"]).read_bytes()) == v["sha256"] for v in tool["jars"].values())
cp = tool["command"][tool["command"].index("-cp") + 1]
assert set(cp.split(os.pathsep)) == {v["path"] for v in tool["jars"].values()}
lib = os.pathsep.join([str(core), tool["jars"]["kotlin-stdlib"]["path"]])
run.mkdir(parents=True)
compiler = OUT / "compiler"
compiler.mkdir(exist_ok=True)
driver, jar = F / "b207_native_kanji.kt", compiler / "harness.jar"
copied = compiler / "B207.kt"
if not copied.exists():
    copied.write_bytes(driver.read_bytes())
    command = [str(java), "-Xmx448m", "-cp", cp, "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
               "-nowarn", "-no-reflect", "-no-stdlib", "-jvm-target", "17",
               "-classpath", lib, "-d", str(jar), str(copied)]
    result = subprocess.run(command, capture_output=True, timeout=120)
    (compiler / "stdout.txt").write_bytes(result.stdout)
    (compiler / "stderr.txt").write_bytes(result.stderr)
    save(compiler / "command.json", command)
    assert result.returncode == 0, result.stderr.decode("utf-8")
assert copied.read_bytes() == driver.read_bytes() and jar.is_file()
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
names = sorted(n for n in manifest["files"] if n.startswith("kanji/") and n.endswith(".md"))
assert len(names) == 2055
hashes = {}
with (run / "kanji.bin").open("wb") as stream:
    stream.write(struct.pack(">i", len(names)))
    for name in names:
        raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
        assert sha(raw) == manifest["files"][name]
        hashes[name] = sha(raw)
        for value in (name[6:-3].encode(), raw):
            stream.write(struct.pack(">i", len(value)))
            stream.write(value)
command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), lib]), "B207Kt", str(run / "kanji.bin"), mode]
control = None
if mode == "reading":
    result = subprocess.run(command + ["unsafe-control"], capture_output=True, timeout=180)
    (run / "control-stdout.tsv").write_bytes(result.stdout)
    (run / "control-stderr.txt").write_bytes(result.stderr)
    assert result.returncode != 0 and b"Attested alternatives appeared as wrong options" in result.stderr
    control = {"exitCode": result.returncode, "stdoutSha256": sha(result.stdout),
               "stderrSha256": sha(result.stderr),
               "resultLines": [l for l in result.stdout.decode().splitlines() if l.startswith("result\t")]}
result = subprocess.run(command, capture_output=True, timeout=180)
(run / "stdout.tsv").write_bytes(result.stdout)
(run / "stderr.txt").write_bytes(result.stderr)
record = {
    "androidRevision": APP, "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "status": "installed-unpublished-draft", "mode": mode,
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "allKanjiHashes": hashes, "coreJarSha256": sha(core.read_bytes()),
    "harnessSha256": sha(driver.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainSha256": sha(tool_file.read_bytes()),
    "inputSha256": sha((run / "kanji.bin").read_bytes()),
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    "exitCode": result.returncode, "control": control,
    "resultLines": [l for l in result.stdout.decode().splitlines() if l.startswith("result\t")],
    "limits": [
        "Actual core FrontMatter, ReadingCard, ReadingKey, KanjiReadingQuiz and QuizBuilder. No selector reimplementation or header substitution in the candidate.",
        "The exact previously built core JAR is reused after SHA and source-tree checks; this is not a new whole-app build.",
        "Eight selected raw readings make seven queued keys because 嵩's かさ and かさ.む share one stem. Full source arrays are retained.",
        "Conservative extras: 峻 きびしい/おおきい and 巌 がけ from the inspected KanjiPedia character entries; 嶺 ね from the recorded Daijisen word evidence. No frozen metadata expansion.",
        "Control replaces only 嶺's preferred donors with 根/今/目 and must expose ね; it is never installed.",
        "Reading tests use 64 seeds in All, cumulative N1, Starter plus target, and each source-reading-holder pool. Donor bounds enumerate choices of present preferred donors, not arbitrary missing-donor pools.",
        "Meaning tests cover literal direct pairs in two partial-pool orders and two full-pool orders. Sparse pools legitimately offer fewer choices.",
        "No UI, importer, Room, scheduler, font, physical-device or exhaustive semantic/random guarantee.",
    ],
}
save(run / "report.json", record)
if control:
    print("CONTROL", *control["resultLines"], "exit", control["exitCode"])
print("\n".join(record["resultLines"]))
if result.returncode:
    print(result.stderr.decode(), file=sys.stderr)
raise SystemExit(result.returncode)
