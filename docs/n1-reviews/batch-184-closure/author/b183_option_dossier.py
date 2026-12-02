"""Deduplicate complete meaning-label evidence without semantic filtering."""
import hashlib
import itertools
import json
import random
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip()
snapshot = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
ledger = json.loads((root / "docs/n1-sources/batch-183-progress.json").read_bytes())
new = {row["article"][6:-3] for row in ledger["supportMappings"] if row["newArticle"]}
regressions = json.loads((files / "b183-meaning-regressions.json").read_bytes())
targets = new | {row["target"] for row in regressions["targets"]}
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
sys.argv = [str(source), str(root), *sorted(targets)]
exec(compile(code, str(source), "exec"), namespace)
current = namespace["W"]
retained = (files / "b173_meaning_regressions.py").read_text("utf-8")
functions = retained[retained.index("def summary("):retained.index("\nrows = []")]
exec(compile(functions, str(files / "b183-retained-meaning-functions.py"), "exec"))

rows, all_words = [], set()
for target in sorted(targets):
    tier = summary(current, target)
    observed = set()
    for seed in range(100):
        observed.update(sampled(current, target, seed))
    for word in observed:
        assert not namespace["excluded"](current[target], current[word])
    all_words.update(tier | observed)
    rows.append({
        "target": target, "title": current[target]["title"], "newArticle": target in new,
        "modeledWords": sorted(tier), "sampledWords": sorted(observed),
        "sampledOutsideModeledTier": sorted(observed - tier),
    })
for row in regressions["targets"]:
    match = next(value for value in rows if value["target"] == row["target"])
    assert match["modeledWords"] == [value["word"] for value in row["currentModeledTier"]]
    assert match["sampledOutsideModeledTier"] == [
        value["word"] for value in row["sampledOutsidePrintedTier"]]
native = json.loads((files / "b183-native-source.json").read_bytes())
assert regressions["nativeSourceSha256"] == next(
    row["sha256"] for row in native["files"] if row["path"].endswith("/Words.kt"))
ids = {word: f"L{number:04d}" for number, word in enumerate(sorted(all_words), 1)}
for row in rows:
    for field in ("modeledWords", "sampledWords", "sampledOutsideModeledTier"):
        row[field] = [ids[word] for word in row[field]]
record = {
    "snapshot": snapshot, "nativeRevision": native["revision"],
    "manifestSha256": hashlib.sha256((root / "manifest.json").read_bytes()).hexdigest(),
    "newTargets": len(new), "allTargets": len(targets), "sampledDraws": 100 * len(targets),
    "labels": [{"id": ids[word], "word": word, "title": current[word]["title"]}
               for word in sorted(all_words)],
    "targets": rows,
    "limits": "Complete deduplicated label inventory, not semantic filtering. Modeled tiers retain the old cutoff approximation; sampled outside-tier labels are included separately. Native-order Python samples are not exhaustive reachability or native execution. Every new word and every direct-pair target is included.",
}
(files / "b183-meaning-label-dossier.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({key: record[key] for key in ("snapshot", "newTargets", "allTargets", "sampledDraws")})[:-1]
      + f', "distinctLabels": {len(ids)}}}')
