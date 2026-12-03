"""Build a narrow, immutable confirmation packet for the three new pairs."""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

import yaml

from b191_semantic_dossier import FIELDS

root, files = Path.cwd(), Path(__file__).parent
before = "6addb7535f4eed4299e389316620d6cf31bc8fec"
head = "51515e9e48ed152f025eb3b07f7d7057a01b2db1"


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


def blob(ref, name):
    return git("show", ref + ":" + name)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load(name):
    return json.loads((files / name).read_bytes())


def text(ref, name):
    return blob(ref, name).decode("utf-8").replace("\r\n", "\n")


assert git("rev-parse", "HEAD").decode().strip() == head
assert not git("status", "--porcelain").strip()
assert git("rev-parse", head + "^").decode().strip() == before
out = files / ("b191-semantic-confirmation-" + head[:12])
assert not out.exists(), out
documents = {}


def emit(prefix, content):
    parts, part = [], ""
    for line in content.splitlines(keepends=True):
        assert len(line.encode("utf-8")) <= 15000
        if len((part + line).encode("utf-8")) > 15500:
            parts.append(part)
            part = ""
        part += line
    if part:
        parts.append(part)
    assert "".join(parts) == content
    for number, content in enumerate(parts, 1):
        documents[f"{prefix}-{number:02d}.txt"] = content


old_manifest, manifest = (json.loads(blob(ref, "manifest.json")) for ref in (before, head))
changed = {name for name in manifest["files"]
           if manifest["files"][name] != old_manifest["files"].get(name)}
assert changed == {"words/襲う.md", "words/胸襟.md"}
for key in set(old_manifest) | set(manifest):
    if key not in {"files", "contentVersion"}:
        assert old_manifest[key] == manifest[key]
assert old_manifest["files"].keys() == manifest["files"].keys()
green = load("b191-semantic-pairs-green.json")
red = load("b191-semantic-pairs-red.json")
bindings = {}
for word in ("襲う", "胸襟", "叩く", "突く", "気"):
    name = f"words/{word}.md"
    old, new = text(before, name), text(head, name)
    old_meta, new_meta = (yaml.safe_load(value.split("---", 2)[1]) for value in (old, new))
    added = {"襲う": ["叩く", "突く"], "胸襟": ["気"]}.get(word, [])
    if added:
        assert new_meta["quiz_exclusions"] == old_meta["quiz_exclusions"] + added
        assert {k: v for k, v in old_meta.items() if k != "quiz_exclusions"} == {
            k: v for k, v in new_meta.items() if k != "quiz_exclusions"}
        assert old.split("---", 2)[2] == new.split("---", 2)[2]
    else:
        assert old == new
    checkout = (root / name).read_bytes()
    assert sha(checkout) == green["runtimePaths"][name]
    assert checkout.replace(b"\r\n", b"\n").decode("utf-8") == new
    assert sha(new.encode("utf-8")) == manifest["files"][name]
    bindings[name] = {
        "beforeManifestHash": old_manifest["files"][name],
        "currentManifestHash": manifest["files"][name],
        "greenAndCurrentCheckoutSha256": green["runtimePaths"][name],
        "currentRawGitBlobSha256": sha(blob(head, name)),
        "bodyUnchanged": True, "addedExclusions": added,
    }
    documents[f"article-{word}.md"] = f"FILE {name}\n" + new

dictionary_path = "docs/n1-sources/batch-191-jmdict.xml"
old_entries = {entry.findtext("ent_seq"): entry
               for entry in ET.fromstring(blob(before, dictionary_path))}
entries = {entry.findtext("ent_seq"): entry
           for entry in ET.fromstring(blob(head, dictionary_path))}
assert len(old_entries) == 172 and len(entries) == 175
for entry_id, entry in old_entries.items():
    assert ET.tostring(entry) == ET.tostring(entries[entry_id]), entry_id
supplement_path = files / "b191-semantic-followup-families.xml"
supplement = ET.fromstring(supplement_path.read_bytes())
for entry in supplement:
    assert ET.tostring(entry).rstrip() == ET.tostring(entries[entry.findtext("ent_seq")]).rstrip()
emit("complete-source-families", supplement_path.read_text("utf-8"))
emit("actual-diff", git("diff", "--unified=3", before, head).decode("utf-8"))
documents["own-addendum.md"] = (files / "b191-review-runs/gpt-semantic-addendum-1.md").read_text("utf-8")
native = (files / "b191-native-Words.kt").read_text("utf-8")
lines = native.splitlines()
documents["native-selector.txt"] = (
    "Pinned Android 3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5, Words.kt lines 161-216.\n"
    + "".join(f"{n}: {line}\n" for n, line in enumerate(lines[160:216], 161))
)
for label, record in (("red", red), ("green", green)):
    documents[f"direct-{label}.json"] = json.dumps(record, ensure_ascii=False, indent=1) + "\n"


def vectors(record):
    result = {}
    for row in record["targets"]:
        vector = {field: {(label["word"], label["title"]) for label in row[field]} for field in FIELDS}
        assert row["target"] not in result or result[row["target"]] == vector
        result[row["target"]] = vector
    return result


old_proof = load("b191-meaning-regressions-review-correction.json")
proof = load("b191-meaning-regressions-semantic-correction.json")
assert proof["snapshot"] == head and proof["contentVersion"] == manifest["contentVersion"]
old_vectors, current_vectors = vectors(old_proof), vectors(proof)
old_pairs = {tuple(pair) for pair in old_proof["pairs"]}
pairs = {tuple(pair) for pair in proof["pairs"]}
expected_pairs = {tuple(sorted(pair)) for pair in green["pairs"]}
assert pairs - old_pairs == expected_pairs and not old_pairs - pairs
assert not old_vectors.keys() - current_vectors.keys()
added_targets = sorted(current_vectors.keys() - old_vectors.keys())
assert set(added_targets) <= {"叩く", "突く", "気"}
deltas, unchanged = [], []
for target in sorted(old_vectors):
    if old_vectors[target] == current_vectors[target]:
        unchanged.append(target)
        continue
    deltas.append(f"TARGET {target}\n")
    for field in FIELDS:
        additions = current_vectors[target][field] - old_vectors[target][field]
        removals = old_vectors[target][field] - current_vectors[target][field]
        deltas.append(f"{field}: +{len(additions)} -{len(removals)}\n")
        deltas.extend(f"+ {word} | {title}\n" for word, title in sorted(additions))
        deltas.extend(f"- {word} | {title}\n" for word, title in sorted(removals))
emit("existing-vector-deltas", "".join(deltas) or "All previously recorded vectors are equal in all four fields.\n")
pair_fixtures = [row for row in proof["partialPoolChecks"]
                 if tuple(sorted((row["target"], row["forbidden"]))) in expected_pairs]
assert len(pair_fixtures) == 6
assert all(not row["afterDrawable"] and row["afterWrongChoices"] == 2 for row in pair_fixtures)
documents["vector-binding.json"] = json.dumps({
    "currentSnapshot": head,
    "previousProofSha256": sha((files / "b191-meaning-regressions-review-correction.json").read_bytes()),
    "currentProof": "b191-meaning-regressions-semantic-correction.json",
    "currentProofSha256": sha((files / "b191-meaning-regressions-semantic-correction.json").read_bytes()),
    "oldDirectPairs": len(old_pairs), "currentDirectPairs": len(pairs),
    "oldDirectionalFixtures": len(old_proof["partialPoolChecks"]),
    "currentDirectionalFixtures": len(proof["partialPoolChecks"]),
    "newPairFixtures": pair_fixtures,
    "oldTargets": len(old_vectors), "currentTargets": len(current_vectors),
    "unchangedTargets": unchanged,
    "changedTargets": sorted(set(old_vectors) - set(unchanged)),
    "newlyRecordedExistingTargets": {
        target: {field: len(current_vectors[target][field]) for field in FIELDS}
        for target in added_targets
    },
    "limits": "Newly recorded target vectors result from expanding the explicit regression-pair inventory, not from creating new runtime words or proving new exposure. The full raw proof remains available; this confirmation does not ask for a new whole-corpus review. Named direct-regression records independently compare all five affected target roles before/after, with no newly observed labels in the 100-seed samples.",
}, ensure_ascii=False, indent=2) + "\n"
old_gate = (files / "b191-gates-review-correction/word_quiz.txt").read_text("utf-8-sig")
gate = (files / "b191-gates-semantic-correction/word_quiz.txt").read_text("utf-8-sig")
emit("printed-audit-diff", "".join(difflib.unified_diff(
    old_gate.splitlines(True), gate.splitlines(True),
    fromfile="prior-word-quiz.txt", tofile="current-word-quiz.txt"
)) or "The printed audit is unchanged.\n")
documents["hash-bindings.json"] = json.dumps({
    "previousReviewedSnapshot": before, "currentSnapshot": head,
    "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(blob(head, "manifest.json")), "articles": bindings,
    "allOtherRuntimeHashEntriesUnchanged": True,
    "allWordAndKanjiReadingInputsUnchanged": True,
    "prior172CompleteFamiliesPreserved": True,
    "addedCompleteFamilies": sorted(entries.keys() - old_entries.keys()),
    "dictionaryArchiveSha256": sha((files / "n1-inputs/JMdict_e.gz").read_bytes()),
    "redRecordSha256": sha((files / "b191-semantic-pairs-red.json").read_bytes()),
    "greenRecordSha256": sha((files / "b191-semantic-pairs-green.json").read_bytes()),
    "historicalHeadsPreserved": True,
    "nativeWordsSha256": sha((files / "b191-native-Words.kt").read_bytes()),
    "limits": "Raw checkout, raw Git blob and LF-normalized manifest hashes are deliberately separate. Original regression HEADs remain historical; their input-byte continuity binds the measured fixes to the current signed commit. No new render or native-device run is claimed.",
}, ensure_ascii=False, indent=2) + "\n"
documents["snapshot.txt"] = (
    f"Current signed snapshot: {head}\nPrevious reviewed snapshot: {before}\n"
    f"Content version: {manifest['contentVersion']}\n"
    "Scope: same-reviewer consistency/quiz-safety confirmation of your two findings covering three direct pairs. "
    "This is not another full-batch semantic review.\n"
    "Runtime changes only append 叩く and 突く to 襲う's exclusions and 気 to 胸襟's exclusions. "
    "All teaching prose, titles, identities and reading inputs are unchanged. "
    "Three complete comparator families were appended to the canonical source packet; all previous 172 are preserved.\n"
    "Own-addendum.md is your original report. No other facet's findings are included. "
    "Inspect both complete corrected articles, the three comparators, the five complete source families, "
    "the actual diff, byte bindings, native selector and direct red/green records. "
    "Existing-vector-deltas retains the four evidence fields separately. "
    "The source record remains confirmation-pending rather than self-approved.\n"
    "Assess the remedies and changed-scope regressions; reconcile each finding as resolved, partially resolved, "
    "unresolved, withdrawn or optional. Preserve inherited verdicts and real limits. "
    "No native Android/phone run, exhaustive random reachability or new render is claimed. "
    "No need to re-read unchanged broad label inventories, other facets, or all 45 articles.\n"
)
assert all(len(value.encode("utf-8")) <= 17000 for value in documents.values())
out.mkdir()
for name, content in documents.items():
    (out / name).write_text(content, "utf-8", newline="\n")
inventory = {
    name: {"bytes": len(content.encode("utf-8")), "lines": len(content.splitlines()),
           "sha256": sha(content.encode("utf-8"))}
    for name, content in documents.items()
}
(out / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8")
state_path = files / "b191-app-review-state.json"
state = json.loads(state_path.read_bytes())
case = state["reviewers"]["gpt-semantic"]
assert "confirmation" not in case
case["confirmation"] = {
    "snapshot": head, "packet": out.name,
    "extendsReceipt": "gpt-semantic-addendum-receipt.json",
    "facet": "Same-facet confirmation of the 襲う/叩く, 襲う/突く and 胸襟/気 direct-pair remedies and changed-scope regression checks",
    "deliveryScope": "Only this correction packet. Other verdicts remain inherited from the earlier reports; no repeated whole-batch semantic read is requested or implied.",
    "requiredPayloads": list(documents), "additionalRequiredPayloads": [],
    "extraPackets": {}, "extraRequiredPayloads": {},
}
state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "snapshot": head, "payloads": len(documents),
    "bytes": sum(row["bytes"] for row in inventory.values()),
    "directPairs": len(pairs), "directionalFixtures": len(proof["partialPoolChecks"]),
    "changedPreviouslyRecordedVectors": sorted(set(old_vectors) - set(unchanged)),
    "newlyRecordedTargets": added_targets,
}, ensure_ascii=False))
