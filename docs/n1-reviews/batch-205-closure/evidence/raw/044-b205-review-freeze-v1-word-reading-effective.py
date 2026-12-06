"""Account for exact-string deduplication before finding native corpus cutoff tiers."""
import hashlib
import itertools
import json
import random
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-205-progress.json").read_bytes())
new = sorted({r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]})
source = root / "docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py"
code = source.read_text("utf-8").split('print("# Word-quiz option audit")')[0]
namespace = {"__name__": "bounded_word_port", "__file__": str(source)}
saved = sys.argv
sys.argv = [str(source), str(root), *new]
exec(compile(code, str(source), "exec"), namespace)
sys.argv = saved
words, all_pool = namespace["W"], namespace["RPOOL"]
mutations, closeness, attested = (namespace[name] for name in ("mutations", "closeness", "attested"))


def exact(target, pool):
    generated = mutations(target["reading"])
    providers = [c for c in pool if c["word"] != target["word"]]
    best = {}
    for candidate in providers:
        reading = candidate["reading"]
        best[reading] = max(best.get(reading, -1), closeness(target, candidate))
    reached, outcomes = set(), []
    for first in itertools.combinations(generated, min(2, len(generated))):
        used = {target["reading"], *first}
        needed = 3 - len(first)
        reached.update(first)
        remaining = {reading: score for reading, score in best.items() if reading not in used}
        assert len(remaining) >= needed, "This bounded proof requires the observed sufficient corpus"
        counts = {}
        for score in remaining.values():
            counts[score] = counts.get(score, 0) + 1
        available = 0
        for threshold in sorted(counts, reverse=True):
            available += counts[threshold]
            if available >= needed:
                break
        corpus = {reading for reading, score in remaining.items() if score >= threshold}
        reached.update(corpus)
        outcomes.append({"initialGenerated": list(first), "corpusNeeded": needed,
                         "lastScore": threshold, "corpusKeys": sorted(corpus)})
    assert target["reading"] not in reached
    return reached, outcomes


def sampled(target, pool, seed):
    rng = random.Random(seed)
    generated = mutations(target["reading"])
    rng.shuffle(generated)
    used, chosen = {target["reading"]}, []
    def add(reading):
        if len(chosen) < 3 and reading not in used:
            used.add(reading)
            chosen.append(reading)
    for reading in generated[:2]:
        add(reading)
    candidates = [c for c in pool if c["word"] != target["word"]]
    rng.shuffle(candidates)
    candidates.sort(key=lambda c: -closeness(target, c))
    for candidate in candidates:
        add(candidate["reading"])
    for reading in generated[2:]:
        add(reading)
    return chosen


external = ledger["sources"]["supplementalWordReadings"]
pinned_attested = attested
def accepted(word):
    return pinned_attested(word) | set(external.get(word, {}).get("readings", []))
attested = accepted

rows, failures = [], []
for word in new:
    target = words[word]
    reached, outcomes = exact(target, all_pool)
    hits = sorted(reached & attested(word))
    failures.extend({"word": word, "reading": key} for key in hits)
    for seed in range(100):
        drawn = sampled(target, all_pool, seed)
        assert len(drawn) == len(set(drawn)) == 3 and set(drawn) <= reached
    rows.append({"word": word, "attestedReadings": sorted(attested(word)),
                 "reachableWrongKeys": sorted(reached), "attestedWrongKeys": hits,
                 "generatedOutcomes": len(outcomes),
                 **({"exactOutcomes": outcomes} if word in ("叶える", "叶う", "快哉", "啄木", "喬木", "嘉納", "圭角") else {})})
old_pool = [c for c in all_pool if c["word"] not in new]
offered = {words[word]["reading"] for word in new}
reverse = []
for target in old_pool:
    relevant = (attested(target["word"]) - {target["reading"]}) & offered
    if not relevant:
        continue
    before, _ = exact(target, old_pool)
    after, _ = exact(target, all_pool)
    for key in sorted(relevant):
        row = {"target": target["word"], "attestedKey": key, "beforeDrawable": key in before,
               "afterDrawable": key in after, "newlyDrawable": key in after and key not in before}
        reverse.append(row)
        if row["newlyDrawable"]:
            failures.append(row)
native = files / "b205-native-source-preselection-v1" / "Words.kt"
binding = json.loads((native.parent / "receipt.json").read_bytes())
assert hashlib.sha256(native.read_bytes()).hexdigest() == binding["bindings"]["Words.kt"]["sha256"]
addition = "    /** Exact written-word IDs accepted only for this word\'s Type prompt. */\n    val typingAlternatives: List<String> = emptyList(),\n"
old_native = (files / "b192-native-Words.kt").read_text("utf-8")
new_native = native.read_text("utf-8")
assert new_native.count(addition) == 1 and new_native.replace(addition, "") == old_native
record = {
    "snapshot": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "nativeRevision": "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20",
    "nativeFile": "core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt",
    "nativeFileSha256": hashlib.sha256(native.read_bytes()).hexdigest(),
    "algorithm": "Enumerate all initial generated pairs. For each, remove used strings before counting distinct corpus strings; a duplicated reading is ranked by its highest-scoring provider. Include every tie at the actual last needed score. Assert sufficient corpus. Crosscheck with 100 native-order Python-port samples per new target.",
    "supplementalAnswerInventory": external, "runtimeCacheUnmodified": True, "newTargets": rows, "reverseAttestedChecks": reverse, "problems": failures,
    "limits": "Bounded Python model, not native execution. Reuses retained mutation, closeness and pool-predicate functions. The independent accepted-answer inventory combines the pinned JMdict family with recorded external alternatives; the native-model cache and selection algorithm are not modified. Exact-string handling corrects the retained printed cutoff; does not certify every future stack, arbitrary pool or word-meaning pair."
}

manifest_bytes = (root / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
dirty = bool(subprocess.check_output(["git", "status", "--porcelain"]).strip())
for name, digest in manifest["files"].items():
    if name.startswith("words/") and name.endswith(".md"):
        assert hashlib.sha256((root / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == digest, name
record.update(
    snapshot=None if dirty else record["snapshot"],
    baseCommit=ledger["baseCommit"],
    uncommittedChangesIncluded=dirty,
    manifestSha256=hashlib.sha256(manifest_bytes).hexdigest(),
    contentVersion=manifest["contentVersion"],
    wordCorpusDigest=hashlib.sha256(json.dumps(
        {name: digest for name, digest in manifest["files"].items() if name.startswith("words/")},
        ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
)
(files / "b205-review-freeze-v1-word-reading-proof.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"newTargets": len(rows), "sampledDraws": 100 * len(rows),
                  "reverseChecks": len(reverse), "problems": failures,
                  "supplementalAlternatives": external}, ensure_ascii=False))
assert not failures
