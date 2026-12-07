"""Freeze bounded correction material without replacing any blind-review packet."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "1c4b43ec20bf4cf672aff57f9086c703fcd7511e"
INITIAL = "fa197b9370bb546a22e550997e9005304c63e038"
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
OUT = F / ("b208-confirmation-" + SHA[:12])
git = ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false"]
sha = lambda b: hashlib.sha256(b).hexdigest()
assert subprocess.check_output(git + ["rev-parse", "HEAD"]).decode().strip() == SHA
assert not subprocess.check_output(git + ["status", "--porcelain"]).strip()
assert not OUT.exists()
OUT.mkdir()
inventory = {}


def blob(ref, name):
    return subprocess.check_output(git + ["show", ref + ":" + name])


def put(name, text, origin=None):
    raw = text.encode("utf-8") if isinstance(text, str) else text
    assert len(raw) < 19000, (name, len(raw))
    path = OUT / name
    assert not path.exists()
    path.write_bytes(raw)
    inventory[name] = {"sha256": sha(raw), "bytes": len(raw),
                       "lines": len(raw.decode("utf-8").splitlines()), "origin": origin}


def chunks(prefix, blocks):
    text, count = "", 1
    for block in blocks:
        assert len(block.encode("utf-8")) < 16500
        if text and len((text + block).encode("utf-8")) > 16500:
            put(f"{prefix}-{count:02d}.txt", text)
            text, count = "", count + 1
        text += block
    if text:
        put(f"{prefix}-{count:02d}.txt", text)


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


manifest_raw = blob(SHA, "manifest.json")
manifest = json.loads(manifest_raw)
manifest_sha = sha(manifest_raw)
ledger_raw = blob(SHA, "docs/n1-sources/batch-208-progress.json")
ledger = json.loads(ledger_raw)
freeze = json.loads((F / "b208-review-freeze-corrected-v1.json").read_bytes())
assert freeze["snapshot"] == SHA and freeze["manifestSha256"] == manifest_sha
all_articles = sorted(json.loads((F / "b208-review-checks-v5" / "results.json").read_bytes())["articleBindings"])
changed = sorted(json.loads((F / "b208-draft-v5" / "review-correction.json").read_bytes())["changedArticles"])
assert len(all_articles) == 20 and len(changed) == 12
bindings = {}
groups = {"changed-articles": [], "unchanged-articles": []}
for name in all_articles:
    current, before = blob(SHA, name), blob(INITIAL, name)
    assert sha(current.replace(b"\r\n", b"\n")) == manifest["files"][name]
    assert (current != before) == (name in changed)
    bindings[name] = {"initialSha256": sha(before), "currentSha256": sha(current),
                      "changed": name in changed}
    target = "changed-articles" if name in changed else "unchanged-articles"
    body = "\n".join(f"{i}: {line}" for i, line in enumerate(current.decode("utf-8").splitlines(), 1))
    groups[target].append(f"=== {name}; commit {SHA}; sha256 {sha(current)} ===\n{body}\n\n")
for prefix, blocks in groups.items():
    chunks(prefix, blocks)
put("article-bindings.json", json_text(bindings))
diff = subprocess.check_output(git + ["diff", "--no-ext-diff", INITIAL, SHA, "--", "kanji", "words"])
chunks("learner-diff", ["diff --git" + part for part in diff.decode("utf-8").split("diff --git")[1:]])

old_xml = blob(INITIAL, "docs/n1-sources/batch-208-jmdict.xml")
new_xml = blob(SHA, "docs/n1-sources/batch-208-jmdict.xml")


def families(raw):
    entries = re.findall(rb"<entry>.*?</entry>", raw, re.S)
    return {re.search(rb"<ent_seq>(\d+)</ent_seq>", e).group(1).decode(): e for e in entries}


before, after = families(old_xml), families(new_xml)
assert len(before) == 144 and len(after) == 148
assert all(after[key] == value for key, value in before.items())
new_ids = sorted(set(after) - set(before))
assert new_ids == ["1250620", "1372410", "1482000", "2848938"]
dictionary = json.loads((F / "b208-review-dictionary" / "receipt.json").read_bytes())
chunks("review-families", [
    f"=== Complete committed JMdict family {key} ===\n{after[key].decode('utf-8')}\n\n"
    for key in sorted(dictionary["entries"])
])
put("dictionary-consolidation.json", json_text({
    "snapshot": SHA, "initialSnapshot": INITIAL, "previousFamilies": 144, "currentFamilies": 148,
    "oldFamiliesPreservedByteForByte": True, "addedIds": new_ids,
    "previousXmlSha256": sha(old_xml), "currentXmlSha256": sha(new_xml),
    "adjudicationReceipt": dictionary,
    "qualification": "The full-pin validation in the earlier receipt is carried evidence. This builder freshly compared all144 old family slices and selected12 complete families from the signed148-family corpus.",
}))
put("publisher-rechecks.json", (F / "b208-writer-source-recheck.json").read_bytes(),
    "Writer observations; not fresh retrieval by the confirmer.")
adjudication = json.loads((F / "b208-c2-adjudication.json").read_bytes())
put("type-publisher-observations.json", json_text({
    "originalSnapshot": INITIAL, "checkedOn": adjudication["checkedOn"],
    "freshPublisherObservations": adjudication["freshPublisherObservations"],
    "limits": "Fresh writer reads from the earlier adjudication stage; carried unless a confirmer fetches the named sources.",
}))
for facet in ("correctness", "consistency", "comprehensibility"):
    folder = F / "b208-review-runs" / facet / "initial"
    for i, path in enumerate(sorted(folder.glob("report-*.md")), 1):
        chunks("prior-" + facet + f"-report{i}", [line + "\n" for line in path.read_text("utf-8").splitlines()])
    receipt = json.loads((folder / "receipt.json").read_bytes())
    put("prior-" + facet + "-model.json", json_text({
        key: receipt[key] for key in ("sessionId", "requestedModel", "selectedModel",
                                     "observedResponseModels", "observedUsageModels", "families",
                                     "singleVerifiedFamily", "maxCallsPerResponse", "reports")
    }))
put("prior-consistency-adjudication.txt",
    (F / "b208-review-runs" / "consistency" / "adjudication" / "report-1.md").read_bytes())

native_reports = []
for kind, mode in (("kanji", "reading"), ("kanji", "meaning"),
                   ("words", "reading"), ("words", "meaning")):
    path = F / f"b208-native-{kind}-final" / (mode + "-corrected-v1") / "report.json"
    record = json.loads(path.read_bytes())
    assert record["manifestSha256"] == manifest_sha and record["exitCode"] == 0
    hash_key = "allKanjiHashes" if kind == "kanji" else "allWordHashes"
    hashes = record.pop(hash_key)
    assert len(hashes) == (2061 if kind == "kanji" else 5824)
    assert all(manifest["files"][key] == value for key, value in hashes.items())
    record["reportPath"] = str(path)
    record["reportSha256"] = sha(path.read_bytes())
    record["allCorpusInputHashesMatchedCurrentSignedManifest"] = len(hashes)
    native_reports.append(json_text(record) + "\n")
chunks("native-reports", native_reports)
type_folder = F / "b208-native-type-final-v1"
put("type-report.json", (type_folder / "report.json").read_bytes())
type_results = json.loads((type_folder / "installed.json").read_bytes())
input_hashes = type_results.pop("allInputHashes")
assert len(input_hashes) == 5824
assert all(manifest["files"][k] == v for k, v in input_hashes.items())
put("type-cases.json", json_text(type_results))
put("type-grading-delta.json", (type_folder / "grading-delta.json").read_bytes())
put("archive-delta.json", (F / ("b208-manifest-" + SHA[:12] + ".json")).read_bytes())
put("signed-freeze.json", json_text(freeze))
put("legacy-lint.txt", (F / "b208-gates-review-v5" / "lint.txt").read_bytes())
put("diagnostic-results.json", (F / "b208-gates-review-v5" / "results.json").read_bytes())
for label in ("audit", "budget", "packages"):
    put("signed-" + label + ".txt", (F / "b208-freeze-gates-corrected-v1" / (label + ".txt")).read_bytes())

visual = json.loads((F / "b208-review-final-render-bindings.json").read_bytes())
fresh_images, carried_images = [], []
for c in visual["captures"]:
    dest = fresh_images if c["article"] in changed else carried_images
    dest.append({"article": c["article"], "viewport": c["viewport"],
                 "path": c["path"], "sha256": c["screenshotSha256"]})
    for image in c["rightEdgeImages"]:
        dest.append({"article": c["article"], "viewport": "mobile table-right edge",
                     "path": image["path"], "sha256": image["sha256"]})
assert len(fresh_images) == 30 and len(carried_images) == 23
chunks("fresh-render-index", [json_text(row) + "\n" for row in fresh_images])
put("carried-render-index.json", json_text(carried_images))
put("render-scope.json", json_text({
    "snapshot": SHA, "contentVersion": manifest["contentVersion"],
    "manifestSha256": manifest_sha, "renderer": visual["renderer"], "browser": visual["browser"],
    "freshImages": 30, "carriedImages": 23,
    "limits": visual["limits"],
    "observation": "All30 fresh captures were inspected by the writer. Earlier23 observations apply only to eight byte-identical article bodies. These are not independent confirmation observations.",
}))

put("snapshot.txt", (
    f"B208 original-reviewer correction confirmation\nSnapshot: {SHA}\nInitial: {INITIAL}\nBase: {BASE}\n"
    f"contentVersion: {manifest['contentVersion']}\nmanifest SHA256: {manifest_sha}\n"
    f"Source ledger SHA256: {sha(ledger_raw)}\n"
    "Clean signed local correction; unpublished. No source-row, frozen-reading, selected-key, stable-identity or level change.\n"
    "Scope: six new kanji, six new words, seven retained kanji plus the newly scoped retained word 俊足 =20 articles.\n"
    "12 article bodies changed since the original review; eight are byte-identical. Retained-file conclusions apply to introduced passages/interactions only.\n"
    "Base delta:18 added runtime paths, eight modified, zero removed;11,357 runtime hashes and11,358 packaged files including the manifest.\n"
    "Support allocation remains13 reciprocal pairs,18 raw reading dispositions and six selected keys. Dictionary families increased144 to148, with all prior family slices preserved.\n"
    "This is a confirmation stage, not a new blind initial review. Original reports and initial unsafe witnesses are preserved. Writer scorecards are excluded.\n"
    "Native runs were performed on the then-dirty initial HEAD, bound to this corrected contentVersion/manifest; their corpus input hashes have now been matched to this signed candidate. They were not rerun after this commit.\n"
    "Known limitations: obsolete/pre-existing legacy lint13 errors/30 warnings; no full-app, Android, physical-phone, exhaustive semantic-uniqueness or future-publication claim.\n"
))
put("scope-and-source-delta.json", json_text({
    "scope": ledger["draftOnlyAccounting"],
    "supplementalReadingChange": "弘 ひろめる added to contributor evidence only, not frozen arrays or selected keys.",
    "newMeaningGuards": [["庄", "館"], ["弘", "布"], ["彬", "粋"], ["広報", "掲示"]],
    "newTypeAlternative": {"prompt": "俊彦", "acceptedWrittenAlternative": "俊足",
                           "notReciprocal": True, "駿足Accepted": False},
    "sourceOnlyLimits": ledger["limits"],
}))
put("inventory.json", json_text(inventory))
print(json.dumps({"packet": str(OUT), "inventorySha256": sha((OUT / "inventory.json").read_bytes()),
                  "files": len(inventory), "changedArticles": len(changed),
                  "articleCount": len(all_articles), "currentFamilies": 148}, ensure_ascii=False))
