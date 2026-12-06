"""Replay installed manifest-bound kanji using the sealed native B206 harness."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import struct
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
OLD = F / "b206-native-preselection-reading-v1"
BIND = F / "b205-native-source-preselection-v1"
OUT = F / "b206-native-installed-reading-v1"
APP = "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"
sha = lambda raw: hashlib.sha256(raw).hexdigest()

assert not OUT.exists()
old_report = json.loads((OLD / "report.json").read_bytes())
binding = json.loads((BIND / "receipt.json").read_bytes())
assert sha((BIND / "receipt.json").read_bytes()) == old_report["sourceBindingSha256"]
for name, row in binding["bindings"].items():
    assert sha((BIND / name).read_bytes()) == row["sha256"]
tool_record = F / "b203-native-reading" / "compiler" / "toolchain.json"
assert sha(tool_record.read_bytes()) == old_report["toolchainRecordSha256"]
toolchain = json.loads(tool_record.read_bytes())
java = Path(toolchain["command"][0])
assert sha(java.read_bytes()) == toolchain["javaSha256"]
for row in toolchain["jars"].values():
    assert sha(Path(row["path"]).read_bytes()) == row["sha256"]
kt, jar = OLD / "compiler" / "Replay.kt", OLD / "compiler" / "harness.jar"
assert sha(kt.read_bytes()) == old_report["compiledSourceSha256"]
assert sha(jar.read_bytes()) == old_report["compiledJarSha256"]
assert sha((F / "b206_probe_kanji_reading.kt").read_bytes()) == old_report["harnessSha256"]
env = dict(os.environ)
env["GH_TOKEN"] = subprocess.check_output(["gh", "auth", "token", "--user", "stop-cran"], text=True).strip()
assert subprocess.check_output(["gh", "api", "user", "--jq", ".login"], env=env, text=True).strip() == "stop-cran"
observed_app = subprocess.check_output(
    ["gh", "api", "repos/stop-cran/kanji-cards-android/commits/main", "--jq", ".sha"],
    env=env, text=True).strip()
assert observed_app == APP
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
names = sorted(name for name in manifest["files"] if name.startswith("kanji/") and name.endswith(".md"))
assert len(names) == 2050
OUT.mkdir()
hashes = {}
with (OUT / "kanji.bin").open("wb") as stream:
    stream.write(struct.pack(">i", len(names)))
    for name in names:
        raw = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
        hashes[name] = sha(raw)
        assert hashes[name] == manifest["files"][name]
        for field in (name[6:-3].encode(), raw):
            stream.write(struct.pack(">i", len(field)))
            stream.write(field)
command = [str(java), "-Xmx384m", "-Dfile.encoding=UTF-8", "-Dsun.stdout.encoding=UTF-8",
           "-cp", os.pathsep.join([str(jar), toolchain["jars"]["kotlin-stdlib"]["path"]]),
           "ReplayKt", str(OUT / "kanji.bin")]
control = subprocess.run(command + ["unsafe-control"], capture_output=True)
(OUT / "control-stdout.tsv").write_bytes(control.stdout)
(OUT / "control-stderr.txt").write_bytes(control.stderr)
assert control.returncode != 0 and b"Attested alternatives appeared as wrong options" in control.stderr
result = subprocess.run(command + ["candidate"], capture_output=True)
(OUT / "stdout.tsv").write_bytes(result.stdout)
(OUT / "stderr.txt").write_bytes(result.stderr)
record = {
    "status": "installed-unpublished-candidate",
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "uncommittedChangesIncluded": bool(subprocess.check_output(["git", "status", "--porcelain"]).strip()),
    "observedAppMain": observed_app, "observedAtUtc": datetime.now(timezone.utc).isoformat(),
    "sourceBindingSha256": sha((BIND / "receipt.json").read_bytes()),
    "reusedHarnessReportSha256": sha((OLD / "report.json").read_bytes()),
    "manifestSha256": sha(manifest_raw), "contentVersion": manifest["contentVersion"],
    "allKanjiHashes": hashes, "inputSha256": sha((OUT / "kanji.bin").read_bytes()),
    "compiledSourceSha256": sha(kt.read_bytes()), "compiledJarSha256": sha(jar.read_bytes()),
    "toolchainRecordSha256": sha(tool_record.read_bytes()),
    "control": {"exitCode": control.returncode, "stdoutSha256": sha(control.stdout), "stderrSha256": sha(control.stderr)},
    "exitCode": result.returncode, "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    "resultLines": [line for line in result.stdout.decode().splitlines() if line.startswith("result\t")],
    "limits": [
        "All 2050 installed kanji were serialized from manifest-verified normalized bytes; no private header substitutions.",
        "Reuses the exact hash-verified native fragments, harness and compiler output from the preselection receipt; this is a fresh input replay, not a fresh compilation.",
        "64 seeds for each N1/All/Starter-plus-target/one-holder case; donor search uses all ask(kind) keys.",
        "The unsafe-control branch substitutes only 孟's preferred donors to establish exposure sensitivity; it is not installed content.",
        "Source-only historical glosses are conservative never-wrong inputs, not modern written-word claims.",
        "No arbitrary sparse/custom/learned-state-pool, native importer/Room/ViewModel/UI/device/font or exhaustive linguistic guarantee.",
    ],
}
(OUT / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("CONTROL", control.stdout.decode().splitlines()[-1], "exit", control.returncode)
print("\n".join(record["resultLines"]))
raise SystemExit(result.returncode)
