"""Bounded preselection witness; all writes are local to the coordinator's evidence area."""
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess as sp
import tempfile
import zipfile

import yaml


root = Path(__file__).resolve().parent
state = Path.home() / ".copilot" / "session-state"
writer = state / "6dd1a118-a06c-4937-9d2f-e1a66c7271cb" / "files"
files = state / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
android = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
repo = root / "lj-b197-verify"
app = "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
content = "12d2748770667f2a39a975d090d441b1b11e4733"
sha = lambda b: hashlib.sha256(b).hexdigest()
git = lambda p, *args: sp.check_output(["git", "-C", str(p), *args])
manifest = git(repo, "show", content + ":manifest.json")


def run_core(driver, main, data):
    tpath = writer / "b204-native-shaku-probe" / "compiler" / "toolchain.json"
    tool = json.loads(tpath.read_bytes())
    previous = json.loads((files / "n1-unpublished-tada-meaning-single-guard-20e595c1.json").read_bytes())
    assert sha(tpath.read_bytes()) == previous["toolchainSha256"], "toolchain pin"
    java = Path(tool["command"][0]).resolve()
    assert java.is_relative_to((writer / "b200-native-guards").resolve()) and sha(java.read_bytes()) == tool["javaSha256"], "java"
    cp = tool["command"][tool["command"].index("-cp") + 1]
    assert set(map(Path, cp.split(os.pathsep))) == {Path(x["path"]) for x in tool["jars"].values()}, "classpath"
    assert all(sha(Path(x["path"]).read_bytes()) == x["sha256"] for x in tool["jars"].values()), "compiler dependency"
    assert git(android, "rev-parse", "HEAD").decode().strip() == app, "Android HEAD"
    assert git(android, "status", "--porcelain", "--untracked-files=no") == b"", "Android tracked inputs"
    jar = android / "core" / "build" / "libs" / "core.jar"
    assert sha(jar.read_bytes()) == "bd178c1a06a38d54da3d7babbefe17e67269a2fa5178e9f12c088c91480ce7a0", "core jar"
    lib = os.pathsep.join([str(jar), tool["jars"]["kotlin-stdlib"]["path"]])
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        out = Path(tmp) / "witness.jar"
        sp.run([str(java), "-Xmx448m", "-cp", cp, "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
                "-nowarn", "-no-reflect", "-no-stdlib", "-jvm-target", "17", "-classpath", lib,
                "-d", str(out), str(driver)], check=True, timeout=120)
        result = sp.check_output([str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
                                  "-cp", str(out) + os.pathsep + lib, main], input=data, timeout=90)
    print(result.decode(), end="")
    return {"android": app, "content": content, "coreJarSha256": sha(jar.read_bytes()),
            "toolchainSha256": sha(tpath.read_bytes()), "harnessSha256": sha(driver.read_bytes()),
            "manifestSha256": sha(manifest), "inputProjectionSha256": sha(data), "observations": result.decode().splitlines()}


def articles(folder):
    assert sha(manifest) == "1112b2e2296f65016de92fadda7130916ce9bd6998c34db19dc379747b233413"
    hashes = json.loads(manifest)["files"]
    with zipfile.ZipFile(io.BytesIO(git(repo, "archive", "--format=zip", content, folder))) as z:
        for path in sorted(k for k in hashes if k.startswith(folder + "/") and k.endswith(".md")):
            b = z.read(path).replace(b"\r\n", b"\n")
            assert sha(b) == hashes[path], path
            yield yaml.load(b.decode("utf-8-sig").split("---", 2)[1], Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def rows_to_tsv(rows):
    assert all("\t" not in f and "\n" not in f for row in rows for f in row)
    return ("\n".join("\t".join(row) for row in rows) + "\n").encode()


def save(name, report):
    path = files / name
    if path.exists():
        assert json.loads(path.read_bytes()) == report, "Refusing to overwrite a different receipt"
    else:
        with path.open("x", encoding="utf-8", newline="\n") as fp:
            json.dump(report, fp, ensure_ascii=False, indent=2)
            fp.write("\n")
    print("receipt", sha(path.read_bytes()))


if __name__ == "__main__":
    rows = [[d["word"], d["reading"], ",".join(d["kanji"])] for d in articles("words")]
    assert len(rows) == 5808
    report = run_core(root / "N1MoshiReading.kt", "N1MoshiReadingKt", rows_to_tsv(rows))
    report.update(wordArticlesHashVerified=len(rows), limits=[
        "Stock WordQuizBuilder.options in Reading mode; word/reading/kanji are all fields used by this branch. Synthetic unpublished targets, no UI, Room or grading execution.",
        "Nikkoku recognizes もうじ as an older whole-word reading, separately from pinned 1912280. The 孟春 control only concerns もうじ, not general quiz/meaning safety.",
    ])
    save("n1-b206-moushi-word-collision-12d27487.json", report)
