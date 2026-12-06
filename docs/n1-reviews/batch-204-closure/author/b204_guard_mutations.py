"""Verify that the native pair tests reject missing guards in private binary fixtures."""
from pathlib import Path
import hashlib
import io
import json
import os
import re
import struct
import subprocess

F = Path(__file__).parent
OUT = F / "b204-native-guard-mutations-v1"
OUT.mkdir(exist_ok=False)
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def mutate_input(raw, targets):
    source, output = io.BytesIO(raw), io.BytesIO()

    def integer():
        return struct.unpack(">i", source.read(4))[0]

    def field():
        return source.read(integer())

    count = integer()
    output.write(struct.pack(">i", count))
    changed = {}
    seen = set()
    for _ in range(count):
        identity, original = field(), field()
        name, revised = identity.decode("utf-8"), original
        if name in targets:
            seen.add(name)
            parts = original.decode("utf-8").split("---", 2)
            assert len(parts) == 3 and not parts[0]
            header, replacements = re.subn(r"(?m)^quiz_exclusions: \[[^\n]*\]\n", "", parts[1])
            assert replacements in (0, 1)
            if replacements:
                revised = ("---" + header + "---" + parts[2]).encode()
                changed[name] = {"originalSha256": sha(original), "fixtureSha256": sha(revised)}
        for value in (identity, revised):
            output.write(struct.pack(">i", len(value)))
            output.write(value)
    assert not source.read(1) and seen == targets
    return output.getvalue(), changed


records = []
for kind in ("kanji", "words"):
    native_dir = F / ("b204-native-meaning" if kind == "kanji" else "b204-native-guards")
    positive = native_dir / "six-author-v2"
    report = json.loads((positive / "report.json").read_bytes())
    assert report["exitCode"] == 0
    cases_path = F / ("b204-kanji-cases.json" if kind == "kanji" else "b204-word-cases.json")
    cases = json.loads(cases_path.read_bytes())
    input_path = positive / ("kanji.bin" if kind == "kanji" else "words.bin")
    original = input_path.read_bytes()
    assert sha(original) == report["inputSha256" if kind == "kanji" else "wordInputSha256"]
    fixture, changed = mutate_input(original, set(cases["directGuards"]))
    expected_changed = set(cases["directGuards"]) if kind == "kanji" else {
        "天佑", "倭人", "偲ぶ", "匡正", "叡知"
    }
    assert set(changed) == expected_changed
    run = OUT / kind
    run.mkdir()
    fixture_path = run / input_path.name
    fixture_path.write_bytes(fixture)
    if kind == "kanji":
        toolchain = json.loads((F / "b203-native-reading/compiler/toolchain.json").read_bytes())
        java = toolchain["command"][0]
        assert sha(Path(java).read_bytes()) == toolchain["javaSha256"]
        jar = native_dir / "compiler/harness.jar"
        assert sha(jar.read_bytes()) == report["compiledJarSha256"]
        command = [
            java, "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
            "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
            "ReplayKt", str(fixture_path),
        ]
    else:
        jar = F / "b200-native-guards/compiler/harness.jar"
        assert sha(jar.read_bytes()) == report["compiledJarSha256"]
        command = json.loads((F / "b200-native-guards/compiler/command.json").read_bytes())
        command += [str(fixture_path), str(positive / "pairs.tsv")]
    result = subprocess.run(command, capture_output=True)
    (run / "stdout.tsv").write_bytes(result.stdout)
    (run / "stderr.txt").write_bytes(result.stderr)
    final = result.stdout.decode("utf-8").splitlines()[-1].split("\t")
    positive_final = (positive / "stdout.tsv").read_text("utf-8").splitlines()[-1].split("\t")
    assert final[:-1] == positive_final[:-1] and final[0] == "result"
    assert result.returncode == 1 and int(final[-1]) > 0
    assert b"Exception in thread" in result.stderr
    row = {
        "kind": kind, "fixtureOnly": True, "contentVersion": report["contentVersion"],
        "positiveReportSha256": sha((positive / "report.json").read_bytes()),
        "caseInventorySha256": sha(cases_path.read_bytes()), "originalInputSha256": sha(original),
        "fixtureInputSha256": sha(fixture), "changedHeaders": changed,
        "compiledJarSha256": sha(jar.read_bytes()), "exitCode": result.returncode,
        "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
        "result": "\t".join(final), "expectedRejection": True,
    }
    records.append(row)
    print(json.dumps({"kind": kind, "changedHeaders": list(changed),
                      "negativeControl": "rejected", "result": row["result"]}, ensure_ascii=False))
record = {
    "controls": records,
    "limits": [
        "Only private binary fixtures lose new-card exclusions; no worktree card, manifest, selected source or positive receipt changed.",
        "Same literal expectations, compiled parser/selector and coverage counts as the positive runs.",
        "Mutation sensitivity establishes behavior coverage, not linguistic correctness of every conservative guard.",
        "No full importer, Android UI, physical device or arbitrary-pool certification.",
    ],
}
(OUT / "receipt.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                  "utf-8", newline="\n")
