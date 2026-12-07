"""Test actual B207 Type hints and grading with the unchanged real core."""
from pathlib import Path
import base64
import hashlib
import json
import os
import re
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b207-native-type"
APP = "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
ANDROID = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert not OUT.exists()
tool_file = F / "b204-native-shaku-probe" / "compiler" / "toolchain.json"
assert sha(tool_file.read_bytes()) == "b4ab43cf177a87976252bd5ebfc2d936e33f2f4a4cffbf91c267279d2d5797ed"
tool = json.loads(tool_file.read_bytes())
java = Path(tool["command"][0])
assert sha(java.read_bytes()) == tool["javaSha256"]
assert all(sha(Path(v["path"]).read_bytes()) == v["sha256"] for v in tool["jars"].values())
assert subprocess.check_output(["git", "-C", str(ANDROID), "rev-parse", "HEAD"]).decode().strip() == APP
assert not subprocess.check_output(["git", "-C", str(ANDROID), "status", "--porcelain", "--untracked-files=no"])
core = ANDROID / "core" / "build" / "libs" / "core.jar"
assert sha(core.read_bytes()) == "bd178c1a06a38d54da3d7babbefe17e67269a2fa5178e9f12c088c91480ce7a0"
cache = Path.home() / ".gradle" / "caches" / "modules-2" / "files-2.1" / "org.jetbrains.kotlinx"
deps = []
for module in ("kotlinx-serialization-core-jvm", "kotlinx-serialization-json-jvm"):
    dep, = (cache / module / "1.8.1").glob(f"*/{module}-1.8.1.jar")
    assert hashlib.sha1(dep.read_bytes()).hexdigest() == dep.parent.name
    deps.append(dep)
original = F / "zehi-type-cues-078eff5f436e" / "N1ReviewedSpellingType.kt"
old_receipt = json.loads((original.parent / "trial.json").read_bytes())
assert sha(original.read_bytes()) == old_receipt["harnessSha256"]
OUT.mkdir()
driver, jar = OUT / "N1ReviewedSpellingType.kt", OUT / "harness.jar"
driver.write_bytes(original.read_bytes())
lib = os.pathsep.join([str(core), tool["jars"]["kotlin-stdlib"]["path"]])
cp = tool["command"][tool["command"].index("-cp") + 1]
command = [str(java), "-Xmx448m", "-cp", cp, "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
           "-nowarn", "-no-reflect", "-no-stdlib", "-jvm-target", "17",
           "-classpath", lib, "-d", str(jar), str(driver)]
compiled = subprocess.run(command, capture_output=True, timeout=120)
(OUT / "compile-stdout.txt").write_bytes(compiled.stdout)
(OUT / "compile-stderr.txt").write_bytes(compiled.stderr)
save(OUT / "compile-command.json", command)
assert compiled.returncode == 0, compiled.stderr.decode()
probes = [
    ("尭尭", "尭々"), ("尭尭", "堯堯"), ("尭尭", "堯々"),
    ("峻別", "峻別"), ("峻別", "しゅんべつ"),
    ("嵩", "かさ"), ("嵩む", "かさむ"),
    ("分水嶺", "分水嶺"), ("巌壁", "岩壁"),
    ("岩", "巌"), ("岩", "磐"), ("岩", "巖"),
    ("峰", "嶺"), ("峰", "峯"),
    ("ちょっと", "少し"), ("にわたって", "に亘って"),
    ("ぜひ", "是非"), ("ぜひとも", "是非共"),
]
targets = {"尭尭": "尭; no 々", "嵩": "kanji", "嵩む": "嵩",
           "巌壁": "巌", "岩": "石 at the bottom", "峰": "山 on the left"}
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
names = sorted(n for n in manifest["files"] if n.startswith("words/") and n.endswith(".md"))
assert len(names) == 5818
words = {}
for name in names:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name]
    words[name] = raw
command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), lib, *map(str, deps)]), "N1ReviewedSpellingTypeKt"]
observed = {}
for stage in ("without-target-hints", "installed"):
    rows, hashes = [], {}
    for name, installed in words.items():
        word = name[6:-3]
        raw = installed
        if stage == "without-target-hints" and word in targets:
            line = f"typing_hint: {targets[word]}\n".encode()
            assert raw.count(line) == 1
            raw = raw.replace(line, b"")
        hashes[name] = sha(raw)
        rows.append(["W", name, base64.b64encode(raw).decode("ascii")])
    rows += [["T", *pair] for pair in probes]
    data = ("\n".join("\t".join(row) for row in rows) + "\n").encode()
    (OUT / f"{stage}-input.tsv").write_bytes(data)
    result = subprocess.run(command, input=data, capture_output=True, timeout=120)
    (OUT / f"{stage}-stdout.tsv").write_bytes(result.stdout)
    (OUT / f"{stage}-stderr.txt").write_bytes(result.stderr)
    assert result.returncode == 0, result.stderr.decode()
    lines = result.stdout.decode().splitlines()
    assert lines[-1] == f"summary\t5818\t{len(probes)}"
    cases = []
    for pair, line in zip(probes, lines[:-1], strict=True):
        head, typed, exact, kana, verdict, matched, hint, peer = line.split("\t")
        assert pair == (head, typed) and exact == "Exact" and kana in ("Exact", "KanaOnly")
        cases.append({"head": head, "typed": typed, "canonical": exact, "reading": kana,
                      "verdict": verdict, "matched": matched,
                      "hint": None if hint == "-" else hint, "peer": peer})
    observed[stage] = cases
    save(OUT / f"{stage}.json", {"stage": stage, "androidRevision": APP,
        "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
        "allInputHashes": hashes, "inputSha256": sha(data), "exitCode": result.returncode,
        "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr), "cases": cases})
for old, new in zip(observed["without-target-hints"], observed["installed"], strict=True):
    expected = {**old, "hint": targets[old["head"]]} if old["head"] in targets else old
    assert new == expected, (old, new)
assert next(r for r in observed["installed"] if r["head"] == "ちょっと")["verdict"] == "Alternative"
assert all(r["hint"] == targets[r["head"]] for r in observed["installed"] if r["head"] in targets)
save(OUT / "report.json", {
    "androidRevision": APP, "status": "installed-unpublished-draft",
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "parsedWordsPerStage": len(words), "casesPerStage": len(probes),
    "coreJarSha256": sha(core.read_bytes()), "toolchainSha256": sha(tool_file.read_bytes()),
    "harnessSha256": sha(driver.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "runtimeDependencySha256": {p.name: sha(p.read_bytes()) for p in deps},
    "unchangedGrading": True, "targetHints": targets,
    "limits": [
        "Real ContentParser and TypedAnswer; the driver constructs actual WordCard fields, including typingAlternatives, but hints remain separate.",
        "The counterfactual removes only six installed hints from the same current corpus. It is not a published historical baseline.",
        "Eighteen supplied inputs, not exhaustive Type-prompt uniqueness or unrestricted semantic substitutability.",
        "磐/巖 and 峯 are additional source-family probes, not newly taught primary articles or a claim that the existing shape cues distinguish every conceivable historical spelling.",
        "No UI/Room/importer/scheduler/device verification. Existing Alternative and hint controls are retained.",
    ],
})
print("\n".join((OUT / "installed-stdout.tsv").read_text("utf-8").splitlines()))
print("PASS: all 18 sampled grades unchanged; six actual Type-only hints parsed.")
