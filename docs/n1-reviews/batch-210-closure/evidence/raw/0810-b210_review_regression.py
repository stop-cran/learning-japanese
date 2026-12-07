"""Replay the three reproduced quiz defects against actual installed card bytes."""
from pathlib import Path
import ast
import base64
import hashlib
import json
import re
import struct
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
label, mode = sys.argv[1:]
assert re.fullmatch("[a-z0-9-]+", label) and mode in ("all", "meaning", "speed", "seal")
OUT = F / ("b210-review-regression-" + label)
assert not OUT.exists()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
red = json.loads((F / "b210-review-red-v1" / "receipt.json").read_bytes())
tool = F / "b204-native-shaku-probe" / "compiler" / "toolchain.json"
assert sha(tool.read_bytes()) == red["toolchainSha256"]
tool_data = json.loads(tool.read_bytes())
assert sha(Path(tool_data["command"][0]).read_bytes()) == tool_data["javaSha256"]
assert all(sha(Path(v["path"]).read_bytes()) == v["sha256"]
           for v in tool_data["jars"].values())
app = Path.home() / "scratch" / "realcontent-b205" / "kanji-cards-android"
assert subprocess.check_output(["git", "-C", str(app), "rev-parse", "HEAD"]).decode().strip() == red["androidRevision"]
assert not subprocess.check_output(["git", "-C", str(app), "status", "--porcelain", "--untracked-files=no"])
core = app / "core" / "build" / "libs" / "core.jar"
assert sha(core.read_bytes()) == red["coreJarSha256"]
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
cards, hashes = {}, {}
for name, expected in manifest["files"].items():
    if name.startswith(("kanji/", "words/")) and name.endswith(".md"):
        raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
        assert sha(raw) == expected, name
        cards[name], hashes[name] = raw, expected
OUT.mkdir()
failures, outcomes = [], {}


def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")


if mode in ("all", "meaning"):
    driver = F / "b210_review_meaning.kt"
    jar = F / "b210-review-red-v1" / "meaning.jar"
    assert sha(driver.read_bytes()) == red["meaning"]["harnessSha256"]
    assert sha(jar.read_bytes()) == red["meaning"]["jarSha256"]
    names = sorted(n for n in cards if n.startswith("kanji/"))
    data_file = OUT / "kanji.bin"
    with data_file.open("wb") as stream:
        stream.write(struct.pack(">i", len(names)))
        for name in names:
            for value in (name[6:-3].encode(), cards[name]):
                stream.write(struct.pack(">i", len(value)))
                stream.write(value)
    command = [*red["meaning"]["command"][:-1], str(data_file)]
    result = subprocess.run(command, capture_output=True, timeout=120)
    (OUT / "meaning-stdout.tsv").write_bytes(result.stdout)
    (OUT / "meaning-stderr.txt").write_bytes(result.stderr)
    summary = result.stdout.decode().splitlines()[-1]
    wanted = f"result\tmeaning-review\t{len(names)}\t384\t0"
    if result.returncode != 0 or summary != wanted:
        failures.append({"case": "C2-F2", "wanted": wanted, "actual": summary,
                         "exitCode": result.returncode})
    outcomes["meaning"] = {"command": command, "inputSha256": sha(data_file.read_bytes()),
                           "stdoutSha256": sha(result.stdout), "result": summary,
                           "exitCode": result.returncode}
    print(summary)

if mode in ("all", "speed", "seal"):
    old = F / "b210-native-type-draft-v2"
    old_report = json.loads((old / "report.json").read_bytes())
    jar = old / "harness.jar"
    assert sha(jar.read_bytes()) == red["type"]["jarSha256"]
    command = red["type"]["command"]
    for path in command[command.index("-cp") + 1].split(";"):
        p = Path(path)
        if p.name in old_report["runtimeDependencySha256"]:
            assert sha(p.read_bytes()) == old_report["runtimeDependencySha256"][p.name]
    tree = ast.parse((F / "b210_native_type_v1.py").read_text("utf-8"))
    probes, = [ast.literal_eval(node.value) for node in tree.body
               if isinstance(node, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == "PROBES" for t in node.targets)]
    probes += [("速い", "捷い"), ("速い", "疾い"), ("速い", "早い"),
               ("押捺", "押なつ"), ("押す", "押印"), ("押す", "捺印")]
    names = sorted(n for n in cards if n.startswith("words/"))
    peer_readings = {"押印": "おういん", "捺印": "なついん"}
    for word, reading in peer_readings.items():
        if f"words/{word}.md" in cards:
            probes += [(word, answer) for answer in
                       [word, reading, *(w for w in ("押捺", "押印", "捺印") if w != word),
                        "押す", "おす", "印", "判子", "朱印", "署名"]]
    rows = [["W", name, base64.b64encode(cards[name]).decode("ascii")] for name in names]
    rows += [["T", *pair] for pair in probes]
    data = ("\n".join("\t".join(row) for row in rows) + "\n").encode()
    (OUT / "type-input.tsv").write_bytes(data)
    result = subprocess.run(command, input=data, capture_output=True, timeout=120)
    (OUT / "type-stdout.tsv").write_bytes(result.stdout)
    (OUT / "type-stderr.txt").write_bytes(result.stderr)
    assert result.returncode == 0, result.stderr.decode()
    lines = result.stdout.decode().splitlines()
    assert lines[-1] == f"summary\t{len(names)}\t{len(probes)}"
    observations = {}
    for pair, line in zip(probes, lines[:-1], strict=True):
        row = line.split("\t")
        assert tuple(row[:2]) == pair and row[2] == "Exact" and row[3] in ("Exact", "KanaOnly"), row
        observations[pair] = row
    expected = []
    if mode in ("all", "speed"):
        expected += [("速い", s, "Wrong", "速") for s in ("捷い", "疾い", "早い")]
    if mode in ("all", "seal"):
        expected += [("押捺", w, "Alternative", None) for w in ("押印", "捺印", "押す")]
        expected += [("押捺", "おす", "KanaOnly", None),
                     ("押捺", "押なつ", "Wrong", "If using なつ, write 捺")]
        expected += [("押す", w, "Wrong", "-") for w in ("押捺", "押印", "捺印")]
        for word, reading in peer_readings.items():
            if f"words/{word}.md" not in cards:
                failures.append({"case": "C2-F1", "missingRequiredPeer": word})
                continue
            expected += [(word, word, "Exact", None), (word, reading, "KanaOnly", None)]
            expected += [(word, w, "Alternative", None) for w in ("押捺", "押印", "捺印", "押す")
                         if w != word]
            expected += [(word, "おす", "KanaOnly", None)]
            expected += [(word, w, "Wrong", None) for w in ("印", "判子", "朱印", "署名")]
    for word, answer, grade, hint in expected:
        row = observations[(word, answer)]
        if row[4] != grade or (hint is not None and row[6] != hint):
            failures.append({"case": "C2-F3" if word == "速い" else "C2-F1",
                             "word": word, "answer": answer,
                             "expectedGrade": grade, "expectedHint": hint, "actual": row})
    outcomes["type"] = {"command": command, "cases": len(probes), "parsedWords": len(names),
                        "inputSha256": sha(data), "stdoutSha256": sha(result.stdout),
                        "expectations": expected, "rows": [r for r in observations.values()
                            if r[0] in ("押捺", "押印", "捺印", "押す", "速い")]}
    print(lines[-1])

save("receipt.json", {
    "label": label, "mode": mode,
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "allInputHashes": hashes, "androidRevision": red["androidRevision"],
    "coreJarSha256": red["coreJarSha256"], "toolchainSha256": red["toolchainSha256"],
    "redReceiptSha256": sha((F / "b210-review-red-v1" / "receipt.json").read_bytes()),
    "outcomes": outcomes, "failures": failures,
    "limits": [
        "Real previously bound parsers/graders/selectors on current normalized card bytes; no header substitution.",
        "Finite behavioral witnesses, not linguistic certification or exhaustive pool coverage.",
        "Hint expectations select an explicitly reviewed spelling operation; a hint does not change grading.",
        "No app UI, importer, scheduler, Android device or font claim.",
    ],
})
print(json.dumps({"mode": mode, "failedExpectations": len(failures)}, ensure_ascii=False))
raise SystemExit(1 if failures else 0)
