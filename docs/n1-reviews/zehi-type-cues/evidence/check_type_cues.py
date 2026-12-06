"""Rebind the existing real-core Type witness to the accepted B206 content."""
import argparse
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile

OUT = Path(__file__).resolve().parent
F = OUT.parent
ROOT = Path.cwd()
COORDINATOR = F.parent.parent / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
ANDROID = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
BASE = "078eff5f436e8b8e4800e48184feef739d624d89"
APP = "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
MANIFEST_SHA = "b382db381a6ca4d4f9488244a20e8820fea78c80b8ccdc73dd7a49c57bd51ca2"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "--no-pager", "-c", "core.longpaths=true", "-C", str(root), *args])


def save(name, value):
    payload = (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
    path = OUT / name
    if path.exists():
        assert path.read_bytes() == payload, "Refusing to overwrite a different receipt"
    else:
        path.write_bytes(payload)
    print("receipt", path.name, sha(payload))


def run_parser(data):
    tool_file = F / "b204-native-shaku-probe" / "compiler" / "toolchain.json"
    assert sha(tool_file.read_bytes()) == "b4ab43cf177a87976252bd5ebfc2d936e33f2f4a4cffbf91c267279d2d5797ed"
    tool = json.loads(tool_file.read_bytes())
    java = Path(tool["command"][0])
    assert sha(java.read_bytes()) == tool["javaSha256"]
    assert all(sha(Path(v["path"]).read_bytes()) == v["sha256"] for v in tool["jars"].values())
    cp = tool["command"][tool["command"].index("-cp") + 1]
    assert set(cp.split(os.pathsep)) == {v["path"] for v in tool["jars"].values()}
    assert git(ANDROID, "rev-parse", "HEAD").decode().strip() == APP
    assert not git(ANDROID, "status", "--porcelain", "--untracked-files=no")
    jar = ANDROID / "core" / "build" / "libs" / "core.jar"
    assert sha(jar.read_bytes()) == "bd178c1a06a38d54da3d7babbefe17e67269a2fa5178e9f12c088c91480ce7a0"
    assert b'serialization = "1.8.1"' in git(ANDROID, "show", APP + ":gradle/libs.versions.toml")
    cache = Path.home() / ".gradle" / "caches" / "modules-2" / "files-2.1" / "org.jetbrains.kotlinx"
    deps = []
    for module in ("kotlinx-serialization-core-jvm", "kotlinx-serialization-json-jvm"):
        dep, = (cache / module / "1.8.1").glob(f"*/{module}-1.8.1.jar")
        assert hashlib.sha1(dep.read_bytes()).hexdigest() == dep.parent.name
        deps.append(dep)
    original_driver = COORDINATOR / "n1-zehi-type-cues-12d27487" / "N1ReviewedSpellingType.kt"
    driver = OUT / "N1ReviewedSpellingType.kt"
    assert driver.read_bytes() == original_driver.read_bytes()
    lib = os.pathsep.join([str(jar), tool["jars"]["kotlin-stdlib"]["path"]])
    with tempfile.TemporaryDirectory(dir=OUT) as temporary:
        binary = Path(temporary) / "witness.jar"
        subprocess.run([java, "-Xmx448m", "-cp", cp, "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
                        "-nowarn", "-no-reflect", "-no-stdlib", "-jvm-target", "17",
                        "-classpath", lib, "-d", binary, driver], check=True, timeout=120)
        full = os.pathsep.join([str(binary), lib, *map(str, deps)])
        output = subprocess.check_output([java, "-Xmx384m", "-Dfile.encoding=UTF-8",
                                          "-Dsun.stdout.encoding=UTF-8", "-cp", full,
                                          "N1ReviewedSpellingTypeKt"], input=data, timeout=120)
    print(output.decode(), end="")
    return {
        "android": APP, "content": BASE, "manifestSha256": MANIFEST_SHA,
        "toolchainSha256": sha(tool_file.read_bytes()), "coreJarSha256": sha(jar.read_bytes()),
        "runtimeDependencySha256": {p.name: sha(p.read_bytes()) for p in deps},
        "inputProjectionSha256": sha(data), "harnessSha256": sha(driver.read_bytes()),
        "observations": output.decode().splitlines(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trial", type=Path, help="Root containing the two changed word files")
    args = parser.parse_args()
    cohort = (COORDINATOR / "n1-alternate-headword-support-20e595c1.json").read_bytes()
    assert sha(cohort) == "a2d1346e7783c0eae00eebb06b23b063acb3c5f1d5744cd44c3c6c7c80f8c88b"
    cases = [(w["headword"], w["spelling"]) for c in json.loads(cohort)["cases"] for w in c["witnesses"]]
    assert len(cases) == len(set(cases)) == 23
    probes = cases + [("ちょっと", "少し"), ("ぜひとも", "是非共"), ("友", "朋")]
    manifest = git(ROOT, "show", BASE + ":manifest.json")
    assert sha(manifest) == MANIFEST_SHA
    hashes = json.loads(manifest)["files"]
    targets = {f"words/{word}.md" for word in ("ぜひ", "ぜひとも")}
    rows, changes = [], {}
    with zipfile.ZipFile(io.BytesIO(git(ROOT, "archive", "--format=zip", BASE, "words"))) as archive:
        for path in sorted(p for p in hashes if p.startswith("words/") and p.endswith(".md")):
            old = archive.read(path).replace(b"\r\n", b"\n")
            assert sha(old) == hashes[path], path
            body = (args.trial / path).read_bytes().replace(b"\r\n", b"\n") if args.trial and path in targets else old
            if body != old:
                before, after = b"type: kango\n", b"type: kango\ntyping_hint: hiragana\n"
                assert old.count(before) == body.count(after) == 1
                assert old.replace(before, after) == body
                changes[path] = {"before": sha(old), "after": sha(body)}
            rows.append(["W", path, base64.b64encode(body).decode("ascii")])
    assert len(rows) == 5812 and set(changes) == (targets if args.trial else set())
    all_rows = rows + [["T", *pair] for pair in probes]
    assert all("\t" not in value and "\n" not in value for row in all_rows for value in row)
    run = run_parser(("\n".join("\t".join(row) for row in all_rows) + "\n").encode())
    assert run["observations"][-1] == "summary\t5812\t26"
    observations = []
    for pair, line in zip(probes, run["observations"][:-1], strict=True):
        head, typed, exact, kana, verdict, matched, hint, peer = line.split("\t")
        assert pair == (head, typed) and exact == "Exact" and kana in ("Exact", "KanaOnly")
        observations.append({
            "head": head, "typed": typed, "canonical": exact, "reading": kana,
            "verdict": verdict, "matched": matched, "hint": None if hint == "-" else hint, "peer": peer,
        })
    assert observations[-3]["verdict"] == "Alternative" and observations[-3]["matched"] == "少し"
    targeted = [row for row in observations if row["head"] in {"ぜひ", "ぜひとも"}]
    assert {(row["head"], row["typed"]) for row in targeted} == {
        ("ぜひ", "是非"), ("ぜひとも", "是非とも"), ("ぜひとも", "是非共"),
    }
    assert all(row["verdict"] == "Wrong" and row["peer"] == "absent" for row in targeted)
    if args.trial:
        baseline = json.loads((OUT / "baseline.json").read_bytes())
        assert baseline["content"] == BASE and baseline["manifestSha256"] == MANIFEST_SHA
        for old, new in zip(baseline["cases"], observations, strict=True):
            expected = {**old, "hint": "hiragana"} if old["head"] in {"ぜひ", "ぜひとも"} else old
            assert new == expected, (old, new)
    run.update(
        cases=observations, changes=changes, cohortSha256=sha(cohort),
        runnerSha256=sha(Path(__file__).read_bytes()), parsedWords=5812,
        scope="23 pre-B206 alternate-spelling witnesses plus three controls, against the entire current word corpus and the actual core parser/grader. Not an exhaustive current-mapping audit, UI, device, Room or scheduler run. Only the two script cues may change; all 26 sampled grading outcomes must remain identical.",
    )
    save("trial.json" if args.trial else "baseline.json", run)
    missing = [row["head"] + "/" + row["typed"] for row in targeted if row["hint"] != "hiragana"]
    if missing:
        raise SystemExit("FAIL: missing Type-only hiragana cue for " + ", ".join(missing))
    print("PASS: three rejected taught spellings have the hiragana cue; all 26 grading outcomes are preserved.")


if __name__ == "__main__":
    main()
