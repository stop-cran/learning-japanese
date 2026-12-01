"""Preserve original blind reports, packets and author evidence without rewriting them."""
import hashlib
import json
import shutil
from pathlib import Path
from b173_panel import PROFILES

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b173-panel-state.json").read_bytes())
runs = files / "b173-review-runs"
packet = Path(state["packet"])
out = root / "docs/n1-reviews/batch-173-closure"
assert not out.exists(), "Keep the original archive; do not overwrite"
rows, last = [], ""
for name, (model, facet) in PROFILES.items():
    trace = json.loads((runs / f"{name}-initial-trace.json").read_bytes())
    assert trace["snapshot"] == state["snapshot"]
    assert trace["dispatchModels"] == trace["responseModels"] == [model]
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert len(trace["completeSharedArticlesVerified"]) == 27
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
    report = runs / f"{name}-initial.md"
    assert hashlib.sha256(report.read_bytes()).hexdigest() == trace["reportSha256"]
    rows.append({"stage": "initial", "snapshot": state["snapshot"], "facet": facet,
                 "responseModel": model, "dispatchModels": trace["dispatchModels"],
                 "firstCall": trace["firstCall"], "finished": last,
                 "assistantResponses": trace["responses"], "unsuccessfulToolCalls": trace["unsuccessfulToolCalls"],
                 "report": f"reports/{name}-initial.md", "sha256": trace["reportSha256"],
                 "trace": f"reports/{name}-initial-trace.json", "rawLogSha256": trace["logSha256"],
                 "verifiedCompleteSharedArticles": 27})

(out / "reports").mkdir(parents=True)
(out / ".gitattributes").write_text(
    "reports/* -text -whitespace\npacket/** -text -whitespace\nconfirmation-packet/** -text -whitespace\n",
    "utf-8", newline="\n")
for name in PROFILES:
    for suffix in (".md", "-trace.json"):
        shutil.copyfile(runs / f"{name}-initial{suffix}", out / "reports" / f"{name}-initial{suffix}")
(out / "initial-provenance.json").write_text(json.dumps({
    "snapshot": state["snapshot"], "reports": rows,
    "limits": "Three verified distinct dispatch/response families; serial reviewers and tool calls. Exact returned-text coverage is observable, not proof of comprehension. Raw logs remain private."
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")

inventory = json.loads((packet / "inventory.json").read_bytes())
(out / "packet").mkdir()
for name, record in inventory.items():
    data = (packet / name).read_bytes()
    assert len(data) == record["bytes"] and hashlib.sha256(data).hexdigest() == record["sha256"]
    (out / "packet" / name).write_bytes(data)
shutil.copyfile(packet / "inventory.json", out / "packet/inventory.json")

author = out / "author"
author.mkdir()
for name in (
    "b173_content.py", "b173_render.py", "b173_prepare.py", "b173_external_evidence.py",
    "b173_refresh.py", "b173_gates.py", "b173_local_proofs.py", "b173-local-proofs.json",
    "b173_reverse_kanji.py", "b173-reverse-kanji.json", "b173_panel.py",
    "b173_trace.py", "b173_manifest_evidence.py", "b173_publish.py", "b173_archive.py",
    "b171_legacy_check.py", "b171_reverse_kanji.py",
):
    shutil.copyfile(files / name, author / name)
for phase in ("initial", "corrected"):
    shutil.copytree(files / ("b173-gates-" + phase), author / phase)
shutil.copyfile(files / ("b173-manifest-" + state["snapshot"][:12] + ".json"),
                author / "initial-manifest.json")
(author / "scope.json").write_text(json.dumps({
    "snapshot": state["snapshot"],
    "generatorLimit": "b173_content.py and b173_render.py are initial one-shot authoring inputs. The committed snapshot, not rerunning the renderer, is the corrected teaching artifact; pre-review option/prose corrections were made directly and recorded in the ledger and gate runs.",
    "baselineLint": "All 15 errors and 31 surviving warnings are pre-existing in exact base Git blobs. Three missing-Metadata warnings were removed by the added word-source references. No new article has a lint error or warning.",
    "readingExposure": "The original three non-name one-holder cases are retained. The corrected run reports zero production, Starter-only and non-name one-holder hits; four latent inventory collisions remain outside these modeled reachable sets.",
    "limitations": "Retained ports and scoped inventories, not a native Android run, native-speaker review or whole-set acceptance. Author reasoning is separate from the blind initial packet."
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"archivedInitialReports": len(rows), "snapshot": state["snapshot"],
                  "packetFiles": len(inventory) + 1, "reviewClosed": False}))
