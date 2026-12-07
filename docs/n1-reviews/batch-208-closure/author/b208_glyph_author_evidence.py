"""Add the glyph correction round and inspected render bindings, preserving history."""
from pathlib import Path
import copy
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
BEFORE = "1c4b43ec20bf4cf672aff57f9086c703fcd7511e"
sha = lambda data: hashlib.sha256(data).hexdigest()
dump = lambda obj: json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def save_once(path, record):
    raw = dump(record).encode("utf-8")
    if path.exists():
        assert path.read_bytes() == raw, ("existing artifact differs", path)
    else:
        path.write_bytes(raw)


manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert manifest["contentVersion"] == "0e65ad074e7a7033"
changed = {"kanji/包.md", "kanji/巴.md"}
previous = json.loads((F / "b208-review-final-render-bindings.json").read_bytes())
render = json.loads((F / "b208-glyph-render" / "results.json").read_bytes())
preview = json.loads((F / "b208-glyph-preview" / "inventory.json").read_bytes())
assert len(preview["articles"]) == 21 and len(render["captures"]) == 4
binding = {
    "contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
    "renderer": render["renderer"], "browser": render["browser"],
    "sources": {}, "captures": [],
    "freshVsCarried": {"freshFull": 4, "freshTableEdges": 2,
                      "carriedFull": 38, "carriedTableEdges": 12},
    "authorObservation": "Actually inspected both corrected articles at desktop/mobile and both mobile table-right edges: six fresh images, no unresolved rendering failure. Nineteen byte-identical bodies carry fifty earlier image observations. The separate glyph-source crop and same-font probe were also inspected, not counted as final article captures.",
    "limits": "Browser/GFM/local CSS, not Android/phone/font accessibility certification. Carried observations concern unchanged bodies, not new screenshots of the updated menu/header.",
}
for row in preview["articles"]:
    name = row["article"]
    raw = ROOT.joinpath(*name.split("/")).read_bytes()
    assert sha(raw) == row["rawSha256"]
    if name not in changed:
        assert previous["sources"][name]["rawSha256"] == row["rawSha256"]
        binding["sources"][name] = copy.deepcopy(previous["sources"][name])
        for old in previous["captures"]:
            if old["article"] == name:
                assert sha(Path(old["path"]).read_bytes()) == old["screenshotSha256"]
                for edge in old["rightEdgeImages"]:
                    assert sha(Path(edge["path"]).read_bytes()) == edge["sha256"]
                binding["captures"].append(copy.deepcopy(old))
        continue
    binding["sources"][name] = {
        **row, "previewFolder": str(F / "b208-glyph-preview"),
        "previewVersion": manifest["contentVersion"],
        "canonicalManifestSha256": manifest["files"][name],
        "observation": "Fresh final glyph-correction GFM and desktop/mobile inspection.",
    }
    for current in render["captures"]:
        if current["article"] != name:
            continue
        path = F / "b208-glyph-render" / current["screenshot"]
        assert sha(path.read_bytes()) == current["screenshotSha256"]
        edges = []
        for table in current["facts"]["tables"]:
            if "rightEdgeCapture" in table:
                image = F / "b208-glyph-render" / table["rightEdgeCapture"]
                assert sha(image.read_bytes()) == table["rightEdgeSha256"]
                edges.append({"path": str(image), "sha256": table["rightEdgeSha256"],
                              "actuallyInspected": True})
        binding["captures"].append({
            "article": name, "viewport": current["viewport"], "path": str(path),
            "screenshotSha256": current["screenshotSha256"], "facts": current["facts"],
            "rightEdgeImages": edges, "actuallyInspected": True,
            "observation": "Fresh final glyph-correction inspection.",
        })
assert len(binding["captures"]) == 42
assert sum(len(c["rightEdgeImages"]) for c in binding["captures"]) == 14
path = F / "b208-glyph-final-render-bindings.json"
save_once(path, binding)

prior_score = json.loads((F / "b208-document-reviewed.json").read_bytes())
rows = {row["path"]: copy.deepcopy(row) for row in prior_score["articles"]}
dimensions = list(rows["kanji/巴.md"]["scores"])
rows["kanji/包.md"] = {
    "path": "kanji/包.md", "scope": "Retained mnemonic/citation delta and its integration; not whole unchanged lesson certification.",
    "scores": dict(zip(dimensions, (4, 5, 5, 5, 4, 4, 5, 5, 4, 4))),
    "evidence": {
        "Correctness": "The primary official glyph and unchanged native stroke geometry support the qualified Japanese-form mnemonic.",
        "Purpose and positioning": "The wrap/enclose heading and wrapping examples establish the mnemonic's purpose.",
        "Readability": "Plain picturing instruction; whole-file readability lint passes.",
        "Structure": "The mnemonic remains in Meaning and origin, separate from readings and notes.",
        "Time to first success": "The wrapping picture supports recognizing a linked wrapping word; this is not an installation tutorial.",
        "Completeness": "The bounded shape correction preserves readings, examples, retained distinctions and metadata.",
        "Scannability and visuals": "Desktop/mobile and table-right edge actually inspected.",
        "Economy": "One corrected mnemonic and one primary-source link; no unrelated expansion.",
        "Maintainability": "A named, dated official source and exact PDF page support the comparison.",
        "Consistency and accessibility": "The mnemonic now agrees with 巴's comparison and the Japanese glyph; mobile table scroll is reachable.",
    },
}
baseline, final = [], []
for name in sorted(rows):
    row = rows[name]
    for key in ("beforeScores", "beforeAverage", "edit", "decision", "targetMet"):
        row.pop(key, None)
    revised = copy.deepcopy(row)
    revised["sha256"] = manifest["files"][name]
    if name in changed:
        prior = subprocess.check_output(["git", "show", BEFORE + ":" + name])
        row["sha256"] = sha(prior.replace(b"\r\n", b"\n"))
        row["scores"]["Correctness"] = 3
        row["evidence"]["Correctness"] = "The closed 巳 description conflicts with the actual open Japanese glyph. C1-F2 and the inspected official PDF establish the correction need."
        revised["evidence"]["Correctness"] = "Corrected to the usual modern Japanese 己-like form, supported by the inspected official PDF p140 and actual Yu Gothic rendering; original-reviewer confirmation remains pending."
        revised["edit"] = "Correct the shape passage, qualify its Japanese-form scope, and cite the official table."
        revised["decision"] = "keep"
    else:
        assert row["sha256"] == manifest["files"][name]
        revised["edit"] = "None; byte-identical teaching and prior bounded score carried."
        revised["decision"] = "carry unchanged"
    row["average"] = sum(row["scores"].values()) / 10
    revised["beforeScores"] = dict(row["scores"])
    revised["beforeAverage"] = row["average"]
    revised["average"] = sum(revised["scores"].values()) / 10
    revised["targetMet"] = min(revised["scores"].values()) >= 4 and revised["average"] >= 4.5
    assert revised["targetMet"]
    assert all(revised["scores"][d] >= v for d, v in row["scores"].items())
    baseline.append(row)
    final.append(revised)
record = {
    "beforeSnapshot": BEFORE, "contentVersion": manifest["contentVersion"],
    "manifestSha256": sha(manifest_raw), "audience": prior_score["audience"],
    "target": prior_score["target"], "rubricApplication": prior_score["rubricApplication"],
    "baselineTiming": "Additive, retrospective source-adjusted scorecard of the first corrected candidate. Earlier scorecards remain unchanged.",
    "earlierBaselineErratum": "The earlier C3-F1-based correctness cap on initial fa197's 巴 was unsupported: its 己 comparison was correct. The actual regression was introduced by the first correction at1c4b43ec; this round assesses that real regression and the coupled retained mnemonic, not a retroactive defect in the initial 巴.",
    "roundZero": baseline, "rounds": [{"round": 1, "articles": final}],
    "stopped": "Writer target met after the one bounded correction round, with no dimensional drop.",
    "independentAcceptance": "Pending original-reviewer confirmations.",
    "renderBindingsSha256": sha(path.read_bytes()),
    "limits": "Self-attended scoped score, not a learner study or independent correctness certificate; nineteen unchanged article scores are carried.",
}
target = F / "b208-document-glyph-final.json"
save_once(target, record)
diagnostics = json.loads((F / "b208-gates-glyph-v1" / "results.json").read_bytes())
assert diagnostics == {"audit": 0, "quiz_safety": 0, "reading_exposure": 0,
                       "reading_options": 0, "lint": 1, "meta_scan": 0,
                       "word_quiz": 0, "budget": 0, "grammar": 0}
lint = (F / "b208-gates-glyph-v1" / "lint.txt").read_text("utf-8")
assert "13 error(s), 33 warning(s)" in lint
proofs = {}
for kind, mode in (("kanji", "reading"), ("kanji", "meaning"), ("words", "reading"), ("words", "meaning")):
    source = F / f"b208-native-{kind}-final" / (mode + "-glyph-v1") / "report.json"
    native = json.loads(source.read_bytes())
    assert native["manifestSha256"] == sha(manifest_raw) and native["exitCode"] == 0
    proofs[kind + "-" + mode] = {"path": source.relative_to(F).as_posix(),
                                 "sha256": sha(source.read_bytes()), "resultLines": native["resultLines"]}
type_path = F / "b208-native-type-final-final-v2" / "report.json"
typed = json.loads(type_path.read_bytes())
assert typed["manifestSha256"] == sha(manifest_raw) and len(typed["changesFromInitial"]) == 2
ledger_path = ROOT / "docs" / "n1-sources" / "batch-208-progress.json"
ledger = json.loads(ledger_path.read_bytes())
ledger["sources"]["glyphCorrection"].update(
    state="Author source, canonical, native and rendered correction checks complete; original-reviewer confirmation pending.",
    validation={
        "native": proofs, "typeReportSha256": sha(type_path.read_bytes()),
        "diagnosticExitCodes": diagnostics, "legacyLint": "13 errors/33 warnings; not clean lint.",
        "renderBindingsSha256": sha(path.read_bytes()), "scorecardSha256": sha(target.read_bytes()),
        "freshFinalImagesInspected": 6, "carriedFinalImages": 50,
    })
ledger_path.write_text(dump(ledger), "utf-8", newline="\n")
print(json.dumps({"articleScopes": len(final), "freshImages": 6, "carriedImages": 50,
                  "contentVersion": manifest["contentVersion"], "confirmationPending": True}))
