"""Record the measured filler correction without declaring pending reviews passed."""
from pathlib import Path
import copy
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "ae1dc7be3dcf87fb"
before = json.loads((F / "b210-document-round0.json").read_bytes())
result = copy.deepcopy(before)
assert len(result["articles"]) == 18
checks = json.loads((F / "b210-author-checks-v2" / "results.json").read_bytes())
captures = json.loads((F / "b210-author-v2-render" / "results.json").read_bytes())
assert captures["contentVersion"] == manifest["contentVersion"]
viewed = ["desktop-07.png", "mobile-07.png", "mobile-07-table-00.png",
          "mobile-15.png", "mobile-16.png"]
result.update({
    "round": 1, "snapshot": "bb68643ca658ebbc8b895b06778a4246c76bdfed",
    "contentVersion": manifest["contentVersion"],
    "manifestSha256": hashlib.sha256(manifest_raw).hexdigest(),
    "attempt": {
        "dimension": "Readability",
        "article": "words/敏捷.md",
        "edit": "Removed the measured filler 'simply' from the new article; no linguistic rule or quiz metadata changed.",
        "decision": "keep",
        "unchangedBaselineFailures": ["kanji/押.md", "words/押す.md"],
    },
    "actualAuthorPixelCoverage": {
        "provenance": "Carried observations from the author's B210 v2 capture pass before checkpoint 453; not a new inspection by this script.",
        "images": [{"name": name, "sha256": hashlib.sha256(
            (F / "b210-author-v2-render" / name).read_bytes()).hexdigest()} for name in viewed],
        "observedFailures": [],
        "limits": "Only five of forty-seven generated captures inspected. Only 於 has both author-inspected viewport captures; remaining complete pixel scope awaits independent review.",
    },
    "status": "signed-local-candidate-awaiting-independent-reconciliation",
    "stoppingReason": None,
    "limits": "This is an intermediate author round, not target completion, an independent verdict or publication. Semantic/policy questions and full render coverage remain pending.",
})
changed = []
for old, row in zip(before["articles"], result["articles"], strict=True):
    name = row["article"]
    row["sha256"] = manifest["files"][name]
    if row["sha256"] != old["sha256"]:
        changed.append(name)
    if name == "words/敏捷.md":
        assert row["scores"]["Readability"] == 3
        row["scores"]["Readability"] = 5
        row["limitations"] = [s for s in row["limitations"] if "simply" not in s]
        row["evidence"]["Readability"] = "The corrected new article passes both current plain-language lint checks; no inherited article was edited to silence its unchanged filler."
    if name == "kanji/於.md":
        row["scores"]["Scannability and visuals"] = 5
        row["limitations"] = [s for s in row["limitations"] if "visual hard-check cap" not in s]
        row["evidence"]["Scannability and visuals"] = "Author inspected current desktop/mobile full-page captures and the mobile table right edge, with no observed clipping or alignment defect. This does not resolve source-policy or grammar judgments."
    row["readabilityEvidence"] = "b210-author-checks-v2/results.json"
    row["priorReadabilityRun"] = row.pop("readabilityRun")
    row["average"] = sum(row["scores"].values()) / len(row["scores"])
    row["targetMet"] = row["average"] >= result["targetAverage"] and min(row["scores"].values()) >= result["minimumDimension"]
assert changed == ["words/敏捷.md"]
assert result["articles"][14]["article"] == "words/敏捷.md"
result["rawCurrentChecksSha256"] = hashlib.sha256(
    (F / "b210-author-checks-v2" / "results.json").read_bytes()).hexdigest()
result["rawCurrentChecks"] = checks
output = F / "b210-document-round1.json"
assert not output.exists()
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"articles": len(result["articles"]), "changedArticle": changed,
                  "authorPixels": len(viewed), "publication": "pending independent reviews"}))
