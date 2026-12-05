"""Keep candidate-superset warnings separate from exact supported-pool reachability."""
import hashlib
import json
import re
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
digest = lambda data: hashlib.sha256(data).hexdigest()
capture = json.loads((files / "b199-author-draft-author-final.json").read_bytes())
focused = json.loads((files / "b199-reading-regression-author-final.json").read_bytes())
gates = files / "b199-gates-author-final"
codes = json.loads((gates / "results.json").read_bytes())
assert codes["reading_options"] == 1 and codes["reading_exposure"] == 0
assert focused["contentVersion"] == capture["contentVersion"] and not focused["hits"]
for name, expected in focused["inputHashes"].items():
    assert digest((root / name).read_bytes()) == capture["files"][name] == expected
raw = (gates / "reading_options.txt").read_text("utf-8")
hits = re.findall(r"^.*HIT \(can be drawn\):.*$", raw, re.MULTILINE)
assert len(hits) == 3 and all(key in line for key, line in zip(("ちん", "よう", "ろう"), hits, strict=True))
assert sum(len(row["cases"]) for row in focused["records"]) == 44
for target in focused["records"]:
    assert all(not row["alternateDrawable"] and set(row["deficits"]) == {"0"}
               for row in target["cases"])
exposure = (gates / "reading_exposure.txt").read_text("utf-8")
assert "0 production hit(s)" in exposure and "0 padded-session hit(s)" in exposure
assert "0 one-holder padded hit(s)" in exposure and "15 latent collision(s)" in exposure
source = root / "docs/n1-handoffs/2026-11-25/code/lean/reading_options.py"
exact = source.with_name("reading_exposure.py")
assert "need = 3" in source.read_text("utf-8")
assert "m = slots - len(chosen)" in exact.read_text("utf-8")
record = {
    "contentVersion": capture["contentVersion"], "snapshot": None,
    "rawExitCodes": {"reading_options": 1, "reading_exposure": 0},
    "rawCandidateSupersetHits": hits,
    "cause": "reading_options.analyse always retains three top-tier fallback keys (need = 3) and its report unions them with curated keys. It does not first subtract filled curated slots. reading_exposure.reach enumerates curated outcomes and consults fallback only for m = slots - len(chosen).",
    "source": [
        {"path": source.relative_to(root).as_posix(), "lines": [153, 175], "sha256": digest(source.read_bytes())},
        {"path": exact.relative_to(root).as_posix(), "lines": [114, 160], "sha256": digest(exact.read_bytes())},
    ],
    "focusedPools": 44, "focusedAlternateHits": [], "allFocusedCuratedDeficits": [0],
    "supportedFullExposure": {"productionHits": 0, "bareStarterHits": 0,
                              "oneHolderNonNameHits": 0, "oneHolderNameOnlyHits": 0,
                              "latentInventories": 15},
    "evidenceSha256": {
        "b199-gates-author-final/reading_options.txt": digest((gates / "reading_options.txt").read_bytes()),
        "b199-gates-author-final/reading_exposure.txt": digest((gates / "reading_exposure.txt").read_bytes()),
        "b199-reading-regression-author-final.json": digest((files / "b199-reading-regression-author-final.json").read_bytes()),
    },
    "limits": [
        "The raw three-problem report is preserved, not reclassified as a passing command.",
        "The initial 34 one-holder witnesses were real under the earlier curation and remain retained in the initial proof.",
        "The final claim is bounded to the modeled shipped N1/All, Starter and individually borrowed-holder pools, not arbitrary/custom/multi-holder subsets.",
        "Retained Python selector ports are not native execution or proof of linguistic adequacy."
    ],
}
out = files / "b199-reading-reconciliation.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"rawProblems": 3, "supportedPoolWitnesses": 0, "focusedPools": 44,
                  "latentInventories": 15}))
