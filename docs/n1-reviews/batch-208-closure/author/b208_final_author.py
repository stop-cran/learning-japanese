"""Record the retained scoring round and the exact visually inspected render set."""
from pathlib import Path
import copy
import hashlib
import json

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda data: hashlib.sha256(data).hexdigest()
changed = {"kanji/報.md", "words/巽位.md"}
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "8d4d521d814c8152"
old = json.loads((F / "b208-document-round0.json").read_bytes())
checks = json.loads((F / "b208-author-final-checks-v2" / "results.json").read_bytes())
assert checks["manifestSha256"] == sha(manifest_raw)
assert all(row["exitCode"] == 0 for row in checks["results"].values())
records = copy.deepcopy(old["articles"])
for i, row in enumerate(records):
    name = row["path"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    before = (F / "b208-draft-v3").joinpath(*name.split("/")).read_bytes()
    assert (raw != before) == (name in changed)
    row["beforeScores"] = dict(row["scores"])
    row["beforeAverage"] = row["average"]
    if name in changed:
        assert row["scores"]["Readability"] == 3
        row["scores"]["Readability"] = 5
        row["edit"] = "Removed only the inherited adverb 'quite'." if name.startswith("kanji/") else "Removed only the adverb 'simply'."
        row["decision"] = "keep"
    else:
        row["edit"] = "none; the exact article bytes are unchanged"
        row["decision"] = "retain round-zero text"
    row["sha256"] = sha(raw)
    row["evidence"]["Readability"] = (
        f"b208-author-final-checks-v2/readability-{i:02d}.txt: actual full-file "
        "sentences and filler checks both pass. Other human dimensions were reassessed; "
        "neither literal adverb removal changes Japanese, register, examples or structural claims."
    )
    row["average"] = sum(row["scores"].values()) / 10
    row["targetMet"] = min(row["scores"].values()) >= 4 and row["average"] >= 4.5
    assert row["targetMet"]
    assert all(row["scores"][key] >= value for key, value in row["beforeScores"].items())
    assert row["average"] > row["beforeAverage"] if name in changed else row["average"] == row["beforeAverage"]
record = {
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "audience": old["audience"], "target": old["target"],
    "rubricApplication": old["rubricApplication"], "authorStatus": old["authorStatus"],
    "roundZero": {"path": "b208-document-round0.json",
                  "sha256": sha((F / "b208-document-round0.json").read_bytes())},
    "rounds": 1, "attemptedDimension": "Readability",
    "articles": records,
    "stopped": "Target met on all nineteen bounded article scopes; seventeen required no edit and two improved after one literal wording edit each.",
    "rejectedAttempts": [],
    "unresolvedInScoredScope": [],
    "limits": "Self-attended writer scoring, not independent review. Retained articles are not recertified outside the stated changed-passage/interaction scope. The recorded audience adaptation is explicit.",
}
render_record = {
    "contentVersion": manifest["contentVersion"],
    "renderer": "GitHub Markdown API with local responsive CSS in headless Edge",
    "sources": {}, "captures": [],
    "authorObservation": "All 51 v3 individual captures were inspected. The two edited articles were re-inspected in four v4 full-page captures plus 報's table-right-edge capture; both edits render cleanly. Other article-body bytes are identical, so their initial visual observations carry forward, not a new pixel read.",
    "freshVsCarried": "Four current full-page images and one current table edge; thirty-four full-page images and twelve table edges carry exact unchanged article bodies from v3.",
    "limits": "Desktop1280x900/mobile390x844 GFM/local-CSS browser captures, not Android/physical-phone/font/accessibility acceptance. Mobile tables require horizontal scrolling; all recorded last-column cells were inspected.",
}
for version in ("v3", "v4"):
    preview = F / f"b208-author-{version}-preview"
    renders = F / f"b208-author-{version}-render"
    source = json.loads((preview / "inventory.json").read_bytes())
    captures = json.loads((renders / "results.json").read_bytes())
    assert len(source["articles"]) == 19 and len(captures["captures"]) == 38
    for item in source["articles"]:
        name = item["article"]
        if (name in changed) != (version == "v4"):
            continue
        raw = ROOT.joinpath(*name.split("/")).read_bytes()
        assert sha(raw) == item["rawSha256"]
        assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
        render_record["sources"][name] = {
            **item, "canonicalManifestSha256": manifest["files"][name],
            "previewVersion": source["contentVersion"], "previewFolder": str(preview),
        }
        for capture in captures["captures"]:
            if capture["article"] != name:
                continue
            image = renders / capture["screenshot"]
            assert sha(image.read_bytes()) == capture["screenshotSha256"]
            edges = []
            for table in capture["facts"]["tables"]:
                if "rightEdgeCapture" in table:
                    edge = renders / table["rightEdgeCapture"]
                    assert sha(edge.read_bytes()) == table["rightEdgeSha256"]
                    edges.append({"path": str(edge), "sha256": table["rightEdgeSha256"],
                                  "actuallyInspected": True})
            render_record["captures"].append({
                "article": name, "viewport": capture["viewport"], "path": str(image),
                "screenshotSha256": capture["screenshotSha256"], "facts": capture["facts"],
                "rightEdgeImages": edges, "actuallyInspected": True,
                "observation": "fresh final-version inspection" if name in changed else "carried inspection of byte-identical article",
            })
assert len(render_record["sources"]) == 19 and len(render_record["captures"]) == 38
assert sum(len(row["rightEdgeImages"]) for row in render_record["captures"]) == 13
for name, value in (("b208-document-final.json", record),
                    ("b208-final-render-bindings.json", render_record)):
    path = F / name
    assert not path.exists()
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "scoredArticles": len(records), "rounds": 1, "targetMet": True,
    "beforeAverage": sum(r["beforeAverage"] for r in records) / 19,
    "afterAverage": sum(r["average"] for r in records) / 19,
    "fullRenderImages": 38, "tableEdgeImages": 13,
    "freshFinalPixelInspections": 5, "carriedImageInspections": 46,
}))
