"""Freeze a bounded seven-article follow-up without rewriting initial evidence."""
from pathlib import Path

F = Path(__file__).parent
setup = (F / "b191_packet.py").read_text("utf-8").split('new = [f"kanji/', 1)[0]
setup = setup.replace("b191", "b205").replace("B191", "B205")
setup = setup.replace("batch-191", "batch-205").replace('"191"', '"205"')
setup = setup.replace('"b205-packet-"', '"b205-confirmation-stage-"')
exec(compile(setup, "B205 confirmation setup", "exec"))

assert snapshot == "87919d6d087083f727bf01fd30513ef7aa9c5110"
initial = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
version = manifest["contentVersion"]
assert version == "0f55c38aad02f21e"
destination = files / ("b205-confirmation-" + snapshot[:12])
assert not destination.exists()
bindings, source_blobs = {}, {}


def retained(name, expected=None):
    raw = files.joinpath(*name.split("/")).read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, name
    bindings[name] = digest
    return raw


def source(name):
    raw = blob(name)
    source_blobs[name] = {
        "sha256": sha(raw),
        "gitBlob": git("rev-parse", snapshot + ":" + name).decode().strip(),
    }
    return raw.decode("utf-8").replace("\r\n", "\n")


checks = json.loads(source("docs/n1-sources/batch-205-review-checks.json"))
addendum = json.loads(source("docs/n1-sources/batch-205-review-sources.json"))
changed = [row["article"] for row in checks["articles"] if row["changedSinceInitialReview"]]
assert len(changed) == 7
actual_changed = git("diff", "--name-only", initial, snapshot, "--", "kanji", "words").decode().splitlines()
assert set(changed) == set(actual_changed)
for row in checks["articles"]:
    assert sha(blob(row["article"]).replace(b"\r\n", b"\n")) == row["runtimeSha256"]
    if not row["changedSinceInitialReview"]:
        assert blob(row["article"]) == git("show", initial + ":" + row["article"])
for kind in ("kanji", "words"):
    documents("common-" + kind, [
        "FILE " + name + "\n" + source(name) for name in changed if name.startswith(kind + "/")
    ])
document("review-diff", git("diff", "--unified=5", initial, snapshot,
                            "--", *changed).decode("utf-8"))
document("ledger-diff", git("diff", "--unified=3", initial, snapshot, "--",
                            "docs/n1-sources/batch-205-progress.json").decode("utf-8"))
document("source-addendum", json.dumps(addendum, ensure_ascii=False, indent=1))
documents("comparison", ["FILE " + name + "\n" + source(name)
                         for name in ("words/杏.md", "words/角.md")])

families = {}
for name in ("batch-205-jmdict.xml", "batch-205-review-jmdict.xml"):
    for entry in ET.fromstring(source("docs/n1-sources/" + name)):
        eid = entry.findtext("ent_seq")
        assert eid not in families, eid
        families[eid] = entry
assert len(families) == 132
ids = set(addendum["entryIds"])
for row in addendum["observations"]:
    ids.update(row.get("entryIds", []))
for name in changed:
    ids.update(re.findall(r"\b\d{7}\b", source(name)))
assert ids <= families.keys(), ids - families.keys()
documents("families", [ET.tostring(families[eid], encoding="unicode") for eid in sorted(ids)])
json_document("family-index", {
    "completeEntryIds": sorted(ids),
    "count": len(ids),
    "availableAcrossOriginalAndSupplement": 132,
    "limits": "Bounded complete lexical families for the corrections, not another full-corpus read.",
})

reconciliation = json.loads(source("docs/n1-sources/batch-205-review-reconciliation.json"))
for row in reconciliation["initialReviews"]:
    facet = row["session"].split("-")[0]
    facet = {"18201f79": "correctness", "255a9dea": "consistency",
             "1b735895": "comprehensibility"}[facet]
    document("original-" + facet, retained(row["report"], row["reportSha256"]).decode("utf-8"))

for name, expected in checks["artifactBindings"].items():
    retained(name, expected)
summary = {key: checks[key] for key in (
    "contentVersion", "manifestSha256", "articles", "canonicalAudit", "validation",
    "unitTests", "initialGateExitCodes", "correctedAuditRerun",
    "newNormalizedMetadataScanSignals", "legacyLint", "additionalWordPair", "glyphRangeCheck",
)}
summary["limits"] = [
    "Carried run evidence bound to identical committed runtime bytes, not fresh execution by a reviewer.",
    "Legacy lint remains exit 1. The first canonical audit failure was fixed and retained.",
    "Finite native selections do not establish Type grading, importer, UI, device or arbitrary-pool safety.",
    "Original scoring stopped below target; the corrective reassessment claims no numerical improvement.",
]
json_document("mechanical-summary", summary)
json_document("native-current", checks["native"])
pre_guard_name = "b205-native-words-review-v3/meaning-pre-guard/report.json"
pre_guard = json.loads(retained(pre_guard_name))
current = json.loads(retained("b205-native-words-review-v3/meaning-guarded-v1/report.json"))
initial_manifest = json.loads(git("show", initial + ":manifest.json"))
for report, expected_manifest in ((pre_guard, initial_manifest), (current, manifest)):
    assert report["contentVersion"] == expected_manifest["contentVersion"]
    assert {key for key, value in report.items()
            if isinstance(value, dict) and len(value) > 50} == {"allWordHashes"}
    for field in ("allWordHashes", "candidateWordHashes"):
        if field in report:
            hashes = report[field]
            assert hashes == {name: digest for name, digest in expected_manifest["files"].items()
                              if name.startswith("words/") and name.endswith(".md")}
            report[field] = {"verifiedManifestBindings": len(hashes)}
for field in ("compiledSourceSha256", "compiledJarSha256"):
    assert pre_guard[field] == current[field]
assert pre_guard["exitCode"] == 1 and current["exitCode"] == 0
json_document("word-pair-red-green", {
    "preGuard": pre_guard, "guarded": current,
    "limits": "Large per-word hash maps are verified then summarized; the hash-bound original reports remain available.",
})
json_document("word-cases", json.loads(retained("b205-word-cases-v3.json")))

archive_name = "b205-manifest-" + snapshot[:12] + ".json"
archive = json.loads(retained(archive_name))
assert archive["snapshot"] == snapshot and archive["contentVersion"] == version
assert archive["verifiedRuntimeHashes"] == 11309 and not archive["missingOrMismatchedRuntimePaths"]
json_document("committed-runtime", archive)
package_text = retained("b205-review-correction-package-v2.txt").decode("utf-8")
assert package_text.splitlines()[0] == f"commit {snapshot} contentVersion {version}"
assert "total 11310 files, 39120236 compressed" in package_text
document("committed-packages", package_text)
json_document("render-locations", checks["renders"])

old_packet = files / ("b205-packet-" + initial[:12])
old_inventory = json.loads((old_packet / "inventory.json").read_bytes())
serial_reads = []
for leaf, bounds, alias in (
    ("support-policy-01.txt", None, "serial-support-policy.txt"),
    ("rubric-01.txt", None, "serial-rubric.txt"),
    ("comparison-19.txt", (45, 120), "serial-comparison-19.txt"),
    ("comparison-17.txt", (162, 270), "serial-comparison-17.txt"),
):
    raw = retained(old_packet.name + "/" + leaf, old_inventory[leaf]["sha256"])
    lines = raw.decode("utf-8").splitlines()
    excerpt = lines if bounds is None else lines[bounds[0] - 1:bounds[1]]
    put(alias, "\n".join(excerpt))
    serial_reads.append({
        "packetFile": alias, "original": old_packet.name + "/" + leaf,
        "originalSha256": sha(raw), "requestedOriginalRange": bounds,
        "actualLines": len(excerpt), "kind": "Immutable original packet text.",
    })

receipt_name = "b205-review-runs/consistency-0c2c5184542d-receipt.json"
receipt = json.loads(retained(receipt_name))
events_raw = (files.parent.parent / receipt["sessionId"] / "events.jsonl").read_bytes()
initial_events = events_raw[:receipt["eventBytes"]]
assert sha(initial_events) == receipt["eventSha256"]
events = [json.loads(line) for line in initial_events.splitlines() if line.strip()]
ends = {e["data"]["toolCallId"]: e for e in events if e["type"] == "tool.execution_complete"}
projection_starts = [e for e in events if e["type"] == "tool.execution_start"
                     and e["timestamp"].startswith("2026-12-06T14:00:35")]
assert len(projection_starts) == 2
for number, start in enumerate(projection_starts, 1):
    data = start["data"]
    assert Path(data["arguments"]["path"]).name == "b205reach.txt"
    finish = ends[data["toolCallId"]]
    assert finish["data"]["success"]
    raw = finish["data"]["result"]["content"].encode("utf-8")
    assert len(raw) <= 17000
    alias = f"serial-projection-{number:02d}.txt"
    (packet / alias).write_bytes(raw)
    serial_reads.append({
        "packetFile": alias, "toolCallId": data["toolCallId"],
        "originalRange": data["arguments"]["view_range"],
        "deliveredResultSha256": sha(raw),
        "kind": "Exact historical delivered tool text. Original temporary file is gone.",
        "limits": "Reinspection of retained output, not a fresh read of the deleted file or a rerun of the Python projection.",
    })
json_document("serial-process-correction", {
    "initialException": reconciliation["initialReviews"][1]["processException"],
    "boundedReinspection": serial_reads,
    "limits": "A serial follow-up cannot make the original overlapping calls compliant. Preserve the original report and explicitly correct its strict-serial claim.",
})
json_document("proof-bindings", {
    "snapshot": snapshot, "initialSnapshot": initial, "baseCommit": ledger["baseCommit"],
    "contentVersion": version, "sourceBlobs": source_blobs, "inputs": bindings,
    "limits": "Hashes establish custody and byte identity, not reading, understanding, independent review or publication.",
})
put("snapshot.txt", f"""B205 bounded original-reviewer confirmation.
Signed snapshot: {snapshot}
Initial snapshot: {initial}
Accepted base: {ledger['baseCommit']}
Content version: {version}
Seven complete corrected articles are in common-kanji-* and common-words-*; review-diff-* is the exact initial-to-corrected learner diff. The other ten shared articles are byte-identical to the initial snapshot, not freshly reviewed here.
The source addendum includes the existing issue60 body clause permitting qualified source-only explanations for every on/kun reading. It is not a new waiver and does not prove a written lexical example. The selected complete dictionary families retain all spelling/reading/sense restrictions.
Previously reviewed counts stay six new kanji, seven new words, four retained cards,18 raw readings, seven selected raw readings/six native prompt keys,12 reciprocal pairs. Only one header change in these corrections: append 杏 to 喬木's exclusions.
喬木/杏 has an actual source-bound finite RED/GREEN witness:838 initial violations (768 partial and70 full-pool), then0. The original small-tree dismissal is not supported by the named botanical sources. This is a conservative category/member guard, not synonymy or Type acceptance.
The source-family index and mechanical summaries are bounded. Native input/compiler hashes and unchanged runtime bindings remain available through proof-bindings, rather than recopying all original130 families,125 comparisons or corpus maps.
The first worktree package run checked the old commit; committed-packages now explicitly checks this corrected commit. Its11310 files include manifest; committed-runtime verifies11309 runtime hashes. No GitHub publication receipt yet.
The consistency process correction preserves three original overlapping pairs. Four source excerpts remain bound to the immutable packet. The two projection excerpts retain the exact delivered tool results because the temporary file no longer exists; they are not fresh reads of that file. Later serial calls do not retroactively repair the original process.
The render map identifies14 full desktop/mobile images and four right-edge tables actually inspected by the author. Reviewer image exposure is separately recorded. Browser images do not verify Android, phone fonts, importer, Type grading or accessibility.
All initial reports and their limitations remain. Original-reviewer confirmation and publication are pending. Accepted delivery remains1049/1228,179 absent; the overall mission and historical reconciliation remain open.
""")
inventory = {
    path.name: {"sha256": sha(path.read_bytes()), "bytes": path.stat().st_size,
                "lines": len(path.read_text("utf-8").splitlines())}
    for path in sorted(packet.iterdir()) if path.is_file()
}
assert all(row["bytes"] <= 17000 for row in inventory.values())
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
                                      "utf-8", newline="\n")
packet.rename(destination)
print(json.dumps({
    "snapshot": snapshot, "files": len(inventory), "completeCorrectedArticles": len(changed),
    "completeFamilies": len(ids), "inventorySha256": sha((destination / "inventory.json").read_bytes()),
    "packet": str(destination),
}, ensure_ascii=False))
