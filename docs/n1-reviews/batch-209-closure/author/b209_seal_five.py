"""Seal five B209 members without rewriting the preserved six-member evidence."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f"
MEMBERS = list("恕惇惟惣慧")
OLD, OUT = F / "b209-pre-deferral", F / "b209-draft-v3"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value, new=False):
    if new:
        assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert not OUT.exists()
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
deferral = json.loads((OLD / "deferral.json").read_bytes())
old_inventory = json.loads((F / "b209-draft-v2" / "inventory.json").read_bytes())
removed = {"kanji/悌.md", "words/悌.md", "strokes/悌.json"}
assert all(not ROOT.joinpath(*name.split("/")).exists() for name in removed)
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "a2108c4cfdb10a72" and len(manifest["files"]) == 10304
assert sum(len(v) for v in manifest.values() if isinstance(v, dict)) == 11372
assert not removed & manifest["files"].keys()
current_paths = sorted(old_inventory.keys() - removed)
assert len(current_paths) == 22
for name in current_paths:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    assert sha(raw) == old_inventory[name]["sha256"] == manifest["files"][name]
sources = ROOT / "docs" / "n1-sources"
for suffix in ("membership", "progress", "stroke-evidence"):
    name = f"batch-209-{suffix}.json"
    assert (sources / name).read_bytes() == (OLD / "docs" / "n1-sources" / name).read_bytes()
ledger = json.loads((sources / "batch-209-progress.json").read_bytes())
for key in ("members", "membership", "drafted"):
    assert ledger[key] == list("恕悌惇惟惣慧")
    ledger[key] = MEMBERS
for key in ("supportMappings", "readingDispositions", "curatedProjection"):
    ledger[key] = [row for row in ledger[key] if row["kanji"] != "悌"]
ledger["sourceRows"] = [row for row in ledger["sourceRows"] if row["kanji"] != "悌"]
ledger["requiredReciprocalPairs"] = [row for row in ledger["requiredReciprocalPairs"] if row[0] != "悌"]
ledger["quizAudit"].pop("悌")
ledger["wordQuizAudit"]["directExclusions"] = [
    row for row in ledger["wordQuizAudit"]["directExclusions"] if row["word"] != "悌"]
ledger["kanjiQuizAudit"]["directExclusions"] = [
    row for row in ledger["kanjiQuizAudit"]["directExclusions"] if row["kanji"] != "悌"]
word_pairs = {tuple(sorted((row["word"], other)))
              for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]}
kanji_pairs = {tuple(sorted((row["kanji"], other)))
               for row in ledger["kanjiQuizAudit"]["directExclusions"] for other in row["exclude"]}
assert len(word_pairs) == 33 and len(kanji_pairs) == 45
assert len(ledger["requiredReciprocalPairs"]) == 11
assert len(ledger["readingDispositions"]) == 17
assert sum(row["selected"] for row in ledger["readingDispositions"]) == 5
ledger["wordQuizAudit"]["scope"] = "Thirty-three distinct direct pairs for the five active words; the protected 忠恕/惇厚 pair remains. Earlier forty-one-pair runs are historical six-member evidence."
ledger["kanjiQuizAudit"]["scope"] = "Forty-five distinct direct pairs for the five active kanji; earlier fifty-five-pair runs are historical six-member evidence."
ledger["reciprocalPairScope"] = "Eleven: ten primary-spelling constituent pairs plus 総/総菜 in the single 惣菜 article."
ledger["selectionReason"] = "Five name-use rows continue after deferring 悌 for the observed reverse-word-reading ambiguity. 怜 remains pin/scope-constrained by absent 悧. Neither deferral authorizes an out-of-roster constituent."
ledger["draftOnlyAccounting"].update({
    "newKanji": 5, "newWords": 5, "newStrokeFiles": 5,
    "manifestFiles": len(manifest["files"]),
    "runtimeAggregateFiles": sum(len(v) for v in manifest.values() if isinstance(v, dict)),
    "notYetDelivered": MEMBERS,
})
for key in ("characterEntries", "readingSafetyAdditions"):
    ledger["sources"][key].pop("悌")
ledger["sources"]["readingSafetyQualifications"] = "Five supplemental recognition keys protect the active diagnostic choices, not new frozen metadata or model keys. Withdrawn 悌's Jitsu keys remain historical source evidence only."
ledger["sources"]["heldWindowRows"]["悌"] = {
    "sourceRow": 364, "reason": deferral["ruling"], "alternatives": deferral["alternatives"]}
ledger["deferrals"] = [{
    "kanji": "悌", "sourceRow": 364, "reason": deferral["ruling"],
    "evidenceRecord": "b209-pre-deferral/deferral.json",
    "evidenceSha256": sha((OLD / "deferral.json").read_bytes()),
    "additionalPinnedFamily": "1581930",
    "nativeScope": deferral["native"]["boundaries"], "alternatives": deferral["alternatives"],
}]
ledger["authorStageTransition"] = {
    "beforeContentVersion": deferral["priorDraftContentVersion"],
    "afterContentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "onlyRuntimeChange": "Withdraw the three unpublished 悌 paths; the other twenty-two runtime bodies are byte-identical after canonical LF normalization.",
    "historicalEvidence": "Original research decisions, publisher observations, authorRevision and six-member native results retain their original scope. Current active fields above are five-member; new checks and final author scoring are pending.",
    "acceptedAccountingUnchanged": True, "independentReview": "pending", "publication": "pending",
}
ledger["limits"].append("悌 is deferred, not delivered or declared linguistically invalid. The controlled partial-pool exposure does not establish current UI/scheduler reachability.")
save(sources / "batch-209-progress.json", ledger)
membership = json.loads((sources / "batch-209-membership.json").read_bytes())
membership["membership"] = MEMBERS
membership["members"] = [row for row in membership["members"] if row["kanji"] != "悌"]
save(sources / "batch-209-membership.json", membership)
strokes = json.loads((sources / "batch-209-stroke-evidence.json").read_bytes())
strokes["strokes"] = [row for row in strokes["strokes"] if row["kanji"] != "悌"]
save(sources / "batch-209-stroke-evidence.json", strokes)
OUT.mkdir()
inventory = {}
for name in current_paths:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    inventory[name] = {"sha256": sha(raw), "bytes": len(raw)}
save(OUT / "inventory.json", inventory, new=True)
selection = json.loads((F / "b209-draft-v2" / "selection.json").read_bytes())
selection["members"] = MEMBERS
selection["cards"].pop("悌")
selection["typingHints"].pop("words/悌.md")
for key in ("selections", "readingDispositions", "strokes"):
    selection[key] = [row for row in selection[key] if row["kanji"] != "悌"]
selection["held"]["悌"] = ledger["sources"]["heldWindowRows"]["悌"]
selection["contentVersion"] = manifest["contentVersion"]
selection["currentManifestSha256"] = sha(manifest_raw)
selection["deferrals"] = ledger["deferrals"]
selection["stageTransition"] = ledger["authorStageTransition"]
save(OUT / "selection.json", selection, new=True)
save(F / "b209-word-cases-v3.json", {
    "directGuards": {row["word"]: row["exclude"] for row in ledger["wordQuizAudit"]["directExclusions"]},
    "uniquePairCount": 33,
    "scope": "Same source-backed literal direct pairs minus the eight withdrawn 悌 pairs. No remaining exclusion or title was changed.",
}, new=True)
print(json.dumps({"members": MEMBERS, "runtimePaths": len(inventory), "articles": 17,
                  "readingDispositions": 17, "selected": 5, "reciprocalPairs": 11,
                  "kanjiPairs": 45, "wordPairs": 33,
                  "contentVersion": manifest["contentVersion"], "published": False}, ensure_ascii=False))
