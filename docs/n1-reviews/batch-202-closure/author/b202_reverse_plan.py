"""Preserve the current draft and model a three-comparison repair for 布."""
from copy import deepcopy
from pathlib import Path
import hashlib
import json
import subprocess

import n1lib
import reading_exposure as exposure
import reading_options as ro

root, files = Path.cwd(), Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-202-progress.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == ledger["baseCommit"]
paths = subprocess.check_output([
    "git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
    "ls-files", "-m", "-o", "--exclude-standard",
]).decode("utf-8").splitlines()
expected = {r["article"] for r in ledger["changedReusedPassages"]} | {"manifest.json"}
expected |= {f"{folder}/{c}.{ext}" for c in ledger["membership"]
             for folder, ext in (("kanji", "md"), ("strokes", "json"))}
expected |= {r["article"] for r in ledger["supportMappings"] if r["newArticle"]}
expected |= {p.relative_to(root).as_posix()
             for p in (root / "docs/n1-sources").glob("batch-202-*")}
assert len(paths) == len(set(paths)) and set(paths) == expected
out = files / "b202-before-reverse-repair"
out.mkdir(exist_ok=False)
hashes = {}
for name in paths:
    raw = root.joinpath(*name.split("/")).read_bytes()
    dest = out.joinpath(*name.split("/"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
    hashes[name] = hashlib.sha256(raw).hexdigest()

kc, _ = n1lib.load_cards()
assert kc["布"][0]["distractors"] == ["市", "師", "希"]
proposal = ["右", "左", "内"]
cases = []
for phase in ("initial", "proposed"):
    cards = []
    for ch, (fm, _) in kc.items():
        fm = deepcopy(fm)
        if phase == "proposed" and ch == "布":
            fm["distractors"] = proposal
        cards.append(exposure.PCard(ch, fm))
    by_id = {card.kanji: card for card in cards}
    target, holder = by_id["布"], by_id["之"]
    starter = [card for card in cards if "starter" in card.tags]
    assert all(by_id[c] in starter for c in proposal)
    pools = exposure.pools_of(cards) + [
        ("Starter plus 布", starter + [target]),
        ("Starter plus 布 plus 之", starter + [target, holder]),
    ]
    for label, pool in pools:
        for kind in ro.KINDS:
            for raw in target.quiz_readings(kind):
                result = exposure.reach(target, kind, ro.key(raw), pool, ro.excluded_keys(target))
                hit = "の" in result["reachable"]
                if phase == "proposed":
                    assert not hit and set(result["deficits"]) == {0}, (label, kind, raw)
                cases.append({
                    "phase": phase, "pool": label, "kind": kind, "prompt": raw,
                    "attestedKey": "の", "reachableAsWrong": hit,
                    "curatedCards": result["curated_cards"], "deficits": result["deficits"],
                })
assert any(r["phase"] == "initial" and r["pool"] == "Starter plus 布 plus 之"
           and r["prompt"] == "ぬの" and r["reachableAsWrong"] for r in cases)
record = {
    "baseCommit": ledger["baseCommit"], "preservedDraft": str(out), "hashes": hashes,
    "target": "布", "proposedDistractors": proposal, "cases": cases,
    "source": "JMdict 2671670: 幅/布, の, cloth-breadth unit after native numerals; no spelling/reading flags.",
    "scope": "Replace three visual comparisons with three inspected Starter comparisons; preserve source readings, quiz selection, identity, level and exclusions.",
    "limits": "Retained exact-reachability port, not native execution or arbitrary-pool certification. Proposed, not a file edit.",
}
(files / "b202-reverse-plan.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "preservedPaths": len(paths), "modeledCases": len(cases),
    "initialWrongKeyCases": sum(r["phase"] == "initial" and r["reachableAsWrong"] for r in cases),
    "proposedWrongKeyCases": sum(r["phase"] == "proposed" and r["reachableAsWrong"] for r in cases),
}, ensure_ascii=False))
