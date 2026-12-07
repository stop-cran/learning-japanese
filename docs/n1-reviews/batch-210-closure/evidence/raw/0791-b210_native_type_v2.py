"""Run the real Type parser/grader on a hash-bound B210 draft and its control."""
from pathlib import Path
import base64
import hashlib
import json
import os
import re
import subprocess
import sys

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
APP = "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
ANDROID = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
TARGETS = {'敏捷', '押捺', '斐然', '正義の名において', '惇厚', '押す', '速い', '押印', '捺印'}
PROBES = [
    ('敏捷', '敏捷'),
    ('敏捷', 'びんしょう'),
    ('敏捷', '利口'),
    ('敏捷', '賢い'),
    ('敏捷', '鋭い'),
    ('敏捷', '速い'),
    ('敏捷', '早い'),
    ('敏捷', 'きびきび'),
    ('敏捷', '敏感'),
    ('押捺', '押捺'),
    ('押捺', 'おうなつ'),
    ('押捺', '押す'),
    ('押捺', 'おす'),
    ('押捺', '押印'),
    ('押捺', '捺印'),
    ('押す', '押す'),
    ('押す', 'おす'),
    ('押す', '押捺'),
    ('押す', 'おうなつ'),
    ('惇厚', '惇厚'),
    ('惇厚', 'とんこう'),
    ('惇厚', '敦厚'),
    ('斐然', '斐然'),
    ('斐然', 'ひぜん'),
    ('斐然', '美しい'),
    ('斐然', 'きれい'),
    ('斐然', '優雅'),
    ('斐然', '立派'),
    ('正義の名において', '正義の名において'),
    ('正義の名において', 'せいぎのなにおいて'),
    ('正義の名において', '正義の名に於て'),
    ('正義の名において', '正義の名に於いて'),
    ('ちょっと', '少し'),
    ('にわたって', 'に亘って'),
    ('ぜひ', '是非'),
    ('ぜひとも', '是非共'),
    ('速い', '捷い'),
    ('速い', '疾い'),
    ('速い', '早い'),
    ('押捺', '押なつ'),
    ('押す', '押印'),
    ('押す', '捺印'),
    ('押印', '押印'),
    ('押印', 'おういん'),
    ('押印', '押捺'),
    ('押印', '捺印'),
    ('押印', '押す'),
    ('押印', 'おす'),
    ('押印', '印'),
    ('押印', '判子'),
    ('押印', '朱印'),
    ('押印', '署名'),
    ('捺印', '捺印'),
    ('捺印', 'なついん'),
    ('捺印', '押捺'),
    ('捺印', '押印'),
    ('捺印', '押す'),
    ('捺印', 'おす'),
    ('捺印', '印'),
    ('捺印', '判子'),
    ('捺印', '朱印'),
    ('捺印', '署名'),
]
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


label, = sys.argv[1:]
assert re.fullmatch("[a-z0-9-]+", label)
OUT = F / ("b210-native-type-" + label)
assert not OUT.exists()
tool_file = F / "b204-native-shaku-probe" / "compiler" / "toolchain.json"
assert sha(tool_file.read_bytes()) == "b4ab43cf177a87976252bd5ebfc2d936e33f2f4a4cffbf91c267279d2d5797ed"
tool = json.loads(tool_file.read_bytes())
java = Path(tool["command"][0])
assert sha(java.read_bytes()) == tool["javaSha256"]
assert all(sha(Path(row["path"]).read_bytes()) == row["sha256"]
           for row in tool["jars"].values())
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
assert sha(original.read_bytes()) == json.loads((original.parent / "trial.json").read_bytes())["harnessSha256"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
names = sorted(n for n in manifest["files"] if n.startswith("words/") and n.endswith(".md"))
assert len(names) == 5835
words, metadata = {}, {}
for name in names:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == manifest["files"][name], name
    words[name] = raw
    if name[6:-3] in TARGETS:
        metadata[name[6:-3]] = yaml.safe_load(raw.decode().split("---", 2)[1])
assert set(metadata) == TARGETS
OUT.mkdir()
driver, jar = OUT / original.name, OUT / "harness.jar"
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
command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), lib, *map(str, deps)]), "N1ReviewedSpellingTypeKt"]
observed = {}
for stage in ("without-target-declarations", "installed"):
    rows, hashes, removed = [], {}, {}
    for name, installed in words.items():
        raw = installed
        if stage == "without-target-declarations" and name[6:-3] in TARGETS:
            fields = re.findall(rb"^typing_(?:hint|alternatives): .*\n", raw, re.M)
            for field in fields:
                assert raw.count(field) == 1
                raw = raw.replace(field, b"")
            removed[name] = [field.decode().strip() for field in fields]
        hashes[name] = sha(raw)
        rows.append(["W", name, base64.b64encode(raw).decode("ascii")])
    rows += [["T", *pair] for pair in PROBES]
    data = ("\n".join("\t".join(row) for row in rows) + "\n").encode()
    (OUT / f"{stage}-input.tsv").write_bytes(data)
    result = subprocess.run(command, input=data, capture_output=True, timeout=120)
    (OUT / f"{stage}-stdout.tsv").write_bytes(result.stdout)
    (OUT / f"{stage}-stderr.txt").write_bytes(result.stderr)
    assert result.returncode == 0, result.stderr.decode()
    lines = result.stdout.decode().splitlines()
    assert lines[-1] == f"summary\t5835\t{len(PROBES)}"
    cases = []
    for pair, line in zip(PROBES, lines[:-1], strict=True):
        head, typed, exact, kana, verdict, matched, hint, peer = line.split("\t")
        assert pair == (head, typed) and exact == "Exact" and kana in ("Exact", "KanaOnly")
        cases.append({"head": head, "typed": typed, "canonical": exact, "reading": kana,
                      "verdict": verdict, "matched": matched,
                      "hint": None if hint == "-" else hint, "peer": peer})
    observed[stage] = cases
    save(OUT / f"{stage}.json", {
        "stage": stage, "androidRevision": APP, "manifestSha256": sha(manifest_raw),
        "contentVersion": manifest["contentVersion"], "allInputHashes": hashes,
        "removedDeclarations": removed, "inputSha256": sha(data), "exitCode": result.returncode,
        "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr), "cases": cases,
    })
changes = [{"before": before, "after": after} for before, after in
           zip(observed["without-target-declarations"], observed["installed"], strict=True)
           if before != after]
for before, after in zip(observed["without-target-declarations"], observed["installed"], strict=True):
    if before["head"] not in TARGETS:
        assert before == after
assert next(r for r in observed["installed"] if r["head"] == "ちょっと")["verdict"] == "Alternative"
save(OUT / "report.json", {
    "androidRevision": APP, "status": "installed-unpublished-draft",
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "parsedWordsPerStage": len(words), "casesPerStage": len(PROBES),
    "targetMetadata": metadata, "changes": changes,
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "baseCommit": "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359",
    "gradeChanges": [row for row in changes if row["before"]["verdict"] != row["after"]["verdict"]],
    "coreJarSha256": sha(core.read_bytes()), "toolchainSha256": sha(tool_file.read_bytes()),
    "harnessSha256": sha(driver.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "runtimeDependencySha256": {p.name: sha(p.read_bytes()) for p in deps},
    "limits": [
        "Real ContentParser and TypedAnswer, with actual WordCard fields including typingAlternatives; hints are parsed separately.",
        "The control removes only these nine targets' Type declarations from the current draft, not from a historical publication.",
        "Grades are observed, not linguistic judgments. Absent aliases are not fabricated as WordCard IDs.",
        "Finite selected inputs and four prior controls; not exhaustive prompt uniqueness or semantic substitutability.",
        "No UI feedback wording, importer/database/scheduler, Android, phone or font verification.",
    ],
})
print("\n".join((OUT / "installed-stdout.tsv").read_text("utf-8").splitlines()))
print(json.dumps({"parsedWordsPerStage": len(words), "casesPerStage": len(PROBES),
                  "changedResults": len(changes), "contentVersion": manifest["contentVersion"]}))
