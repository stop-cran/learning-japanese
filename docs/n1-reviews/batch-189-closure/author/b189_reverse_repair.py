"""Preserve the draft and test a bounded repair before editing retained 態."""
from copy import deepcopy
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
base = "820171441344d381647139af76c196de3a7a0639"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == base
assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "diff", "--cached", "--name-only"]).strip()
paths = subprocess.check_output([
    "git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", "ls-files", "-m", "-o", "--exclude-standard",
]).decode("utf-8").splitlines()
assert len(paths) == len(set(paths)) == 53
out = files / "b189-author-initial"
out.mkdir(exist_ok=False)
hashes = {}
for name in paths:
    data = (root / name).read_bytes()
    target = out / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    hashes[name] = hashlib.sha256(data).hexdigest()
(files / "b189-author-draft-before-corrections.json").write_text(json.dumps({
    "baseCommit": base, "files": hashes,
    "preservedBytes": str(out), "published": False,
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

kc, _ = n1lib.load_cards()
proposal = ["急", "能", "息", "月", "北", "小"]
assert kc["態"][0]["distractors"] == proposal[:3]
cases = []
for phase in ("initial", "proposed"):
    cards = []
    for ch, (fm, _) in kc.items():
        fm = deepcopy(fm)
        if phase == "proposed" and ch == "態":
            fm["distractors"] = proposal
        cards.append(exposure.PCard(ch, fm))
    by_id = {card.kanji: card for card in cards}
    target = by_id["態"]
    starter = [card for card in cards if "starter" in card.tags]
    holders = [card for card in cards if card.kanji != "態"
               and "てい" in {key for _, key in card.usable("on")}]
    pools = exposure.pools_of(cards) + [
        (exposure.STARTER_LABEL, exposure.starter_pool(starter, target)),
    ]
    pools += [
        ("Starter plus 態 plus " + holder.kanji,
         list({card.kanji: card for card in starter + [target, holder]}.values()))
        for holder in holders
    ]
    for label, pool in pools:
        result = exposure.reach(target, "on", ro.key("タイ"), pool, ro.excluded_keys(target))
        hit = "てい" in result["reachable"]
        if phase == "proposed":
            assert not hit, label
        cases.append({
            "phase": phase, "pool": label, "attestedKey": "てい",
            "reachableAsWrong": hit, "curatedCards": result["curated_cards"],
            "deficits": result["deficits"],
        })
assert any(row["reachableAsWrong"] and row["pool"] == "Starter plus 態 plus 艇"
           for row in cases if row["phase"] == "initial")
(files / "b189-reading-plan.json").write_text(json.dumps({
    "target": "態", "proposedDistractors": proposal, "cases": cases,
    "scope": "Preserve the three original curated comparisons and add three real starter shape comparisons. No metadata reading or exclusion changes.",
    "limits": "Exact retained reachability model, not native execution or arbitrary-pool certification. Dictionary evidence and comparison cards still require inspection.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

previous = json.loads((root / "docs/n1-sources/batch-189-jmdict-selection.json").read_bytes())
data = n1lib.build_jmdict_cache()
forms = ["態", "態と", "月", "北", "小"]
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in forms
}
assert all(by_form.values())
ids = sorted(set(previous["entryIds"]) | {eid for rows in by_form.values() for eid in rows})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
added = [entry for entry in ET.fromstring(packet)
         if entry.findtext("ent_seq") not in previous["entryIds"]]
directory = files / "b189-evidence/reverse-repair"
directory.mkdir(exist_ok=False)
(directory / "families.xml").write_bytes(packet)
(directory / "selection.json").write_text(json.dumps({
    **previous, "entryIds": ids,
    "requestedForms": {**previous["requestedForms"], **by_form},
    "limits": "193 preceding families inspected; new reverse-repair families await full inspection.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
text = "\n".join(ET.tostring(entry, encoding="unicode") for entry in added)
assert len(text.encode("utf-8")) < 18000
(directory / "new-families.txt").write_text(text, "utf-8", newline="\n")
print(json.dumps({
    "preservedDraftPaths": len(paths), "modeledCases": len(cases),
    "initialWrongKeyCases": sum(row["reachableAsWrong"] for row in cases if row["phase"] == "initial"),
    "proposedWrongKeyCases": sum(row["reachableAsWrong"] for row in cases if row["phase"] == "proposed"),
    "completeFamilies": len(ids), "newFamilies": len(added),
    "newEntryIds": [entry.findtext("ent_seq") for entry in added],
}, ensure_ascii=False))
