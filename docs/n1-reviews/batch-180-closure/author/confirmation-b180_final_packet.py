"""Prepare a small final confirmation without changing either earlier packet."""
import hashlib
import json
import subprocess
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
state = json.loads((files / "b180-panel-state.json").read_bytes())
runs = files / "b180-review-runs"
previous = (runs / "followup-snapshot").read_text("ascii").strip()


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


def write(path, data):
    assert not path.exists(), path
    path.write_text(data, "utf-8", newline="\n")


def save(path, data):
    write(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


head = git("rev-parse", "HEAD").decode().strip()
assert head != previous and not git("status", "--porcelain").strip()
assert set(git("diff", "--name-only", previous, head, "--", "kanji", "words", "strokes").decode().splitlines()) == {"words/漏る.md"}
before = git("show", previous + ":words/漏る.md").decode()
after = git("show", head + ":words/漏る.md").decode()
assert yaml.safe_load(before.split("---", 2)[1]) == yaml.safe_load(after.split("---", 2)[1])
assert "In the first example, から marks where it passes through." in after
last = ""
for name in ("claude", "gpt", "grok"):
    trace = json.loads((runs / (name + "-followup-trace.json")).read_bytes())
    assert trace["snapshot"] == previous and not trace["confirmationFilesWithoutExactFullReturn"]
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
    assert last < trace["firstCall"] <= trace["lastEvent"]
    last = trace["lastEvent"]
packet = Path(state["packet"]) / ("final-" + head[:12])
packet.mkdir(exist_ok=False)
articles = ("words/漏る.md", "words/煩う.md", "words/漏らす.md")
write(packet / "confirm-articles-1.txt", "\n\n".join(
    "FILE " + name + "\n" + git("show", head + ":" + name).decode() for name in articles))
write(packet / "confirm-diff-1.txt", git(
    "diff", "--unified=3", previous, head, "--", "words", "kanji", "strokes").decode())
quotation = json.loads((files / "b180-followup-source-recheck.json").read_bytes())
assert quotation["reviewedSnapshot"] == previous
save(packet / "confirm-source-evidence.json", quotation)
ledger_blob = git("show", head + ":docs/n1-sources/batch-180-progress.json")
ledger = json.loads(ledger_blob)
rows = [row for row in ledger["supportMappings"] if row["article"] == "words/漏らす.md"]
assert len(rows) == 1 and rows[0]["senseNumbers"] == [1, 2, 3, 4, 5, 6]
old_rows = [row for row in json.loads(git("show", previous + ":docs/n1-sources/batch-180-progress.json"))["supportMappings"]
            if row["article"] == "words/漏らす.md"]
assert rows == old_rows
save(packet / "confirm-ledger-row.json", {
    "snapshot": head, "source": "docs/n1-sources/batch-180-progress.json",
    "sourceBlobSha256": hashlib.sha256(ledger_blob).hexdigest(),
    "field": "supportMappings", "exactDecodedRow": rows[0],
    "sameLiteralRowAtPreviousCorrection": previous,
    "limit": "This is the actual row extracted from the signed source record, not the earlier narrative change summary.",
})
manifest = json.loads((files / f"b180-manifest-{head[:12]}.json").read_bytes())
assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
save(packet / "confirm-manifest.json", manifest)
reading = json.loads((files / "b180-word-reading-proof.json").read_bytes())
assert reading["snapshot"] == head
save(packet / "confirm-word-reading.json", reading)
package_output = (files / "b180-packages-final.txt").read_text("utf-8")
assert head in package_output
write(packet / "confirm-packages.txt", package_output)
save(packet / "confirm-scope.json", {
    "initialSnapshot": state["snapshot"], "previousCorrection": previous, "finalSnapshot": head,
    "changedRuntimeArticles": ["words/漏る.md"], "unchangedFrontMatter": True,
    "unchangedAdditionalArticlesSupplied": ["words/煩う.md", "words/漏らす.md"],
    "purpose": "Scope the から note to its actual first example; retain the exact quotation attribution and literal support-mapping row. The three complete supplied articles and actual diff expose the whole bounded change.",
    "priorProofScope": "Only prose changes from the previous correction. Titles, readings, all exclusions and every other article remain identical; the prior 52-pair and complete Bonno inventories retain exactly the same selector inputs. New exact-manifest and word-reading proofs are supplied. No native or device claim.",
})
inventory = {}
for path in sorted(packet.glob("confirm-*")):
    payload = path.read_bytes()
    assert len(payload) < 20000, path
    inventory[path.name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
save(packet / "confirmation-inventory.json", {"snapshot": head, "files": inventory})
write(runs / "final-snapshot", head + "\n")
save(files / "b180-final-state.json", {"snapshot": head, "previousSnapshot": previous, "packet": str(packet)})
common = (
    f"Final bounded B180 confirmation, revision {head}, compared with your previous correction {previous}. "
    "Retain your own original and followup findings; no other review is supplied. "
    "Read every exact path below completely, one tool call per response, serially. No edits, commands, delegation "
    "or unrelated paths. Only words/漏る.md changed in runtime articles; the other two supplied articles are unchanged "
    "and accompany the exact evidence. Reconcile residual findings/limits and check the small delta for regressions "
    "in your assigned facet and scoped coverage. Do not reopen unrelated optional expansions or claim fresh access "
    "from supplied author evidence. State assigned verdicts and unresolved claims explicitly. "
)
specific = {
    "claude": (
        "Address your N1 marker-note scope and N2 quotation/attribution. The new successful author fetch records "
        "the exact short clause and printed attribution, with placeholder expansion explained. Confirm it against "
        "the unchanged article; preserve your denied fetch. The second 漏る translation now uses Since for ので. "
        "Do not infer a strongest spelling from reading priority tags or require mirrored word exclusions; "
        "neither proposition is adopted into the learner text."
    ),
    "gpt": (
        "Address the remaining literal 漏らす support-row evidence gap using confirm-ledger-row.json and the full "
        "unchanged article. The exact signed row already held senses 1-6 at the previous correction. "
        "Check that the only new runtime edit is contextual prose with identical metadata; the accepted Bonno "
        "tier and two-pair safeguards are not being changed or expanded. Maintain the full-pool and model-only limits."
    ),
    "grok": (
        "Check the final explicit first-example reference and causal English translation for comprehensibility "
        "and scoped coverage. Exact short quotation/attribution evidence and the literal 漏らす mapping are also "
        "provided; distinguish them from fresh reviewer access. Reconcile any remaining own limits without "
        "expanding unrelated optional teaching."
    ),
}
paths = "\n".join(str(packet / name) for name in inventory)
for name in specific:
    write(Path(state["packet"]) / f"{name}-final-task.txt", common + specific[name] + "\n\n" + paths + "\n")
print(json.dumps({"snapshot": head, "finalPacketFiles": len(inventory),
                  "largestBytes": max(row["bytes"] for row in inventory.values())}))
