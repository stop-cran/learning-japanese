"""Replay the preserved curation input against the final forty native cases."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
old_dir = F / "b201-native-guards" / "green-curation"
new_dir = F / "b201-native-guards" / "green-labels"
old = json.loads((old_dir / "report.json").read_bytes())
new = json.loads((new_dir / "report.json").read_bytes())
assert old["exitCode"] == new["exitCode"] == 0
assert old["contentVersion"] == "7d79a87f7ed74b58"
assert new["contentVersion"] == "41929426ecf19223"
assert old["compiledJarSha256"] == new["compiledJarSha256"]
assert old["androidRevision"] == new["androidRevision"]
raw = (old_dir / "words.bin").read_bytes()
assert sha(raw) == old["wordInputSha256"]
pairs_raw = (new_dir / "pairs.tsv").read_bytes()
assert sha(pairs_raw) == new["pairsSha256"]
pair_set = lambda raw: {frozenset(line.split("\t")) for line in raw.decode().splitlines()}
before_pairs = pair_set((old_dir / "pairs.tsv").read_bytes())
after_pairs = pair_set(pairs_raw)
rulings = json.loads((F / "b201-author-label-rulings.json").read_bytes())
added = {frozenset(row["pair"]) for row in rulings["additionalDirectPairs"]}
assert len(before_pairs) == 27 and len(after_pairs) == 40
assert after_pairs - before_pairs == added and before_pairs <= after_pairs

out = F / "b201-native-guards" / "red-incremental-labels"
out.mkdir(exist_ok=False)
(out / "pairs.tsv").write_bytes(pairs_raw)
compiler = F / "b200-native-guards" / "compiler"
assert sha((compiler / "harness.jar").read_bytes()) == new["compiledJarSha256"]
command = json.loads((compiler / "command.json").read_bytes())
result = subprocess.run([*command, str(old_dir / "words.bin"), str(out / "pairs.tsv")],
                        capture_output=True)
(out / "stdout.tsv").write_bytes(result.stdout)
(out / "stderr.txt").write_bytes(result.stderr)
lines = result.stdout.decode("utf-8").splitlines()
pair_rows = [line.split("\t") for line in lines if line.startswith("pair\t")]
bad = [row for row in pair_rows if int(row[4])]
assert result.returncode == 1 and len(pair_rows) == 160
assert len(bad) == 52 and all(int(row[4]) == 16 for row in bad)
assert {frozenset(row[1:3]) for row in bad} == added
assert all(int(row[4]) == 0 for row in pair_rows if frozenset(row[1:3]) in before_pairs)
summary = lines[-1].split("\t")
assert summary[:6] == ["result", "5786", "40", "32", "2560", "1024"]
green_lines = (new_dir / "stdout.tsv").read_bytes()
assert sha(green_lines) == new["stdoutSha256"]
assert green_lines.decode().splitlines()[-1] == "result\t5786\t40\t32\t2560\t1024\t0"
record = {
    "androidRevision": old["androidRevision"],
    "beforeContentVersion": old["contentVersion"],
    "afterContentVersion": new["contentVersion"],
    "beforeReportSha256": sha((old_dir / "report.json").read_bytes()),
    "afterReportSha256": sha((new_dir / "report.json").read_bytes()),
    "beforeWordsFile": "b201-native-guards/green-curation/words.bin",
    "beforeWordsSha256": sha(raw),
    "pairsSha256": sha(pairs_raw),
    "compiledJarSha256": new["compiledJarSha256"],
    "stdoutSha256": sha(result.stdout), "stderrSha256": sha(result.stderr),
    "exitCode": result.returncode,
    "pairCases": 40, "preservedCases": 27, "additionalCases": 13,
    "partialFailingSummaryRows": len(bad),
    "partialUnsafeDraws": sum(int(row[4]) for row in bad),
    "partialDraws": 2560, "fullPoolDraws": 1024,
    "redTotalSummarizedFailures": int(summary[6]),
    "greenTotalSummarizedFailures": 0,
    "limits": [
        "RED uses the existing archived uncommitted curation draft, not the controlled fixture that removed all guards and not a historical published revision.",
        "Both target roles and both meaning directions, sixteen seeds. Third-target checks are separately exercised by the Python selector port.",
        "The extracted JVM path retains its documented stand-ins and is not Room/Compose, installed Android, phone, arbitrary-pool or linguistic approval.",
    ],
}
(out / "report.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(lines[-1])
print(json.dumps({key: record[key] for key in
                  ("partialFailingSummaryRows", "partialUnsafeDraws",
                   "redTotalSummarizedFailures", "greenTotalSummarizedFailures")}))
