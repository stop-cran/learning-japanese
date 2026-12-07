"""Prepare an unposted issue checkpoint only after both exact-commit deliveries."""
import hashlib
import json
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
REPO = "stop-cran/learning-japanese"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
git = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args], cwd=ROOT).decode().strip()
assert not git("status", "--porcelain")
head = git("rev-parse", "HEAD")
assert git("ls-remote", "origin", "refs/heads/main").split()[0] == head
ledger = load(ROOT / "docs/n1-sources/batch-207-progress.json")
assert ledger["runtimePublished"] and ledger["published"] == ledger["reviewClosed"] == ledger["members"]
content = ledger["publication"]["commit"]
assert head != content and git("rev-parse", content + "^") == ledger["integratedSnapshot"]
acceptance = load(F / "b207-acceptance-v2.json")
provenance = load(ROOT / "docs/n1-reviews/batch-207-publication/provenance.json")
deliveries, pushed = [], []
for kind, commit in (("content", content), ("receipt", head)):
    verified_path = F / ("b207-verified-" + commit[:12] + ".json")
    verified = load(verified_path)
    receipt, local = load(Path(verified["receipt"])), load(Path(verified["localZipReceipt"]))
    discovery = load(F / ("b207-ci-discovery-" + commit[:12] + ".json"))
    identities = load(F / ("b207-github-identities-" + commit[:12] + ".json"))
    assert verified["commit"] == receipt["commit"] == local["commit"] == discovery["commit"] == commit
    assert receipt["manifestSha256"] == local["manifestSha256"] == acceptance["manifestSha256"]
    assert receipt["contentVersion"] == local["contentVersion"] == acceptance["contentVersion"]
    assert receipt["verifiedRuntimeHashes"] == local["verifiedRuntimeHashes"] == 11339
    for key in ("manifestEqual", "zipNamesEqualExportedTree", "allPublishingBudgetsPassed",
                "contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed"):
        assert receipt[key] is local[key] is True, key
    packages = receipt["packages"]
    assert packages["commit"] == commit
    assert packages["status"] in {"published-verified", "already-published-verified"}
    assert packages["verifiedAfterUpload"] and packages["verifiedPublicDownload"]
    assert len([row for row in packages["assets"] if row["name"].endswith(".zip")]) == 4
    assert identities["head"] == commit
    assert all(row["verified"] and row["reason"] == "valid"
               and row["authorLogin"] == row["committerLogin"] == "stop-cran" for row in identities["commits"])
    pushed.extend(row["commit"] for row in identities["commits"])
    deliveries.append({
        "kind": kind, "commit": commit, "ciUrl": discovery["run"]["html_url"],
        "runId": verified["runId"], "verificationRecordSha256": sha(verified_path.read_bytes()),
        "publicReceiptSha256": sha(Path(verified["receipt"]).read_bytes()),
        "localZipReceiptSha256": sha(Path(verified["localZipReceipt"]).read_bytes()),
        "signatureEvidence": identities, "receipt": receipt,
    })
assert len(pushed) == len(set(pushed)) == 4
assert set(pushed) == set(git("rev-list", ledger["baseCommit"] + ".." + head).splitlines())
assert provenance["sourceAccounting"] == {
    "delivered": 1065, "n1Additions": 1059, "n2Placements": 6,
    "remaining": 163, "overallN1TaskComplete": False,
}
assert ledger["accounting"]["publishedPendingRecordsWithCards"] == 1065
assert ledger["accounting"]["undelivered"] == 163
rows = load(ROOT / "docs/n1-sources/source-index.json")
remaining = [row for row in rows if row["statusAtFreeze"] == "pending" and not (ROOT / row["article"]).exists()]
assert len(remaining) == 163 and all(str(row["metadata"]["grade"]) == "9" for row in remaining)
base_url = "https://github.com/" + REPO
type_record = load(ROOT / "docs/n1-reviews/zehi-type-cues/record.json")
type_delivery = load(ROOT / "docs/n1-reviews/zehi-type-cues/publication/provenance.json")
assert type_record["runtimePublished"] and type_delivery["sourceAccounting"]["newAdditions"] == 0
assert type_record["publication"]["commit"] == type_delivery["contentCommit"] == "6a6e6647b2c08814ec964887fafc7048a75f0d4a"
body = f"""### B207 published: 尭・峻・嵩・嶺・巌

**Added:** five kanji cards with stroke files, plus six support-word articles: 尭尭, 峻別, 嵩, 嵩む, 分水嶺 and 巌壁. Existing 岩 and 峰 supply further examples; retained changes preserve their identities and levels. All 17 frozen reading rows are accounted for: eight selected raw readings yield seven native practice keys, while nine rows remain explicitly source-only. Fourteen reciprocal support pairs are recorded.

**Progress: 1,065/1,228 frozen additions delivered; 163 name-use rows remain.** Delivered additions comprise 1,059 N1 placements and six preserved N2 placements. The four pre-existing source members and 妖 exception are separate. The overall N1 task is not finished.

**Delivery:** content/closure [`{content[:12]}`]({base_url}/commit/{content}) and durable receipt [`{head[:12]}`]({base_url}/commit/{head}); all four newly pushed commits are GitHub-verified as `stop-cran`. Both exact-SHA CI runs passed: [content]({deliveries[0]["ciUrl"]}) and [receipt]({deliveries[1]["ciUrl"]}). Each downloaded commit archive matches all 11,339 runtime hashes at contentVersion `{acceptance["contentVersion"]}`. Both runs also verified four indexed packages after upload and public download. These are point-in-time delivery checks, not guarantees of permanent ZIP-container bytes or release-asset immutability.

**Review:** blind correctness, consistency/quiz-safety and comprehensibility reviews used verified response/usage labels Claude Opus 5.5, GPT-6.2 Sol and Gemini 4 Neon. All three original reviewers confirmed the corrected articles serially. Two minor defects were resolved: the 巌壁 comparison now includes 岸壁's overlapping cliff/shoreline sense, and 嵩 no longer infers a grow-worse meaning from accumulating debt. Each assigned facet and scoped coverage is CLEAN within its bounded scope, not exhaustive certification. The 15 other articles carry their original verdicts under unchanged bytes, not fresh rereads; publisher-source and actual image-inspection limits remain explicit.

The [review closure]({base_url}/blob/{content}/docs/n1-reviews/batch-207-closure/reconciliation.md) preserves original reports, corrections, optional items and evidence limits. Its 1,060-delivered/168-absent figures describe the pre-push accepted base. Current delivery is recorded in the [publication receipt]({base_url}/blob/{head}/docs/n1-reviews/batch-207-publication/provenance.json) and [ledger]({base_url}/blob/{head}/docs/n1-sources/batch-207-progress.json).

**Separate retained-word repair:** [ぜひ/ぜひとも Type cues]({base_url}/blob/b9228b49c381aa1ddbd9478e49e4d9996cbe5420/docs/n1-reviews/zehi-type-cues/publication/provenance.json) already shipped before B207. Both now request hiragana without changing accepted spellings, grading or article bodies. That repair adds no source rows.

**Limits:** legacy `reading_options` and N1 lint remain nonzero diagnostics, including an unchanged 分わ.け omission; they are not relabeled clean. Fresh targeted JVM witnesses bind to the corrected bytes, but word Reading still records 136 pre-existing 峰/ね exposures. Word selectors use extracted native source plus a compile stand-in, not a full app run. The real parser/grader's 18 Type cases retain their outcomes with or without the six B207 hints; this is not exhaustive prompt-uniqueness evidence. Earlier unit/reverse evidence is carried. Browser captures do not certify Android/phone rendering or fonts; [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) remains open.

Next: remaining name-use batches and final reconciliation. The separately requested font additions follow N1 content completion; no next kanji batch has started.
"""
packet = F / ("b207-checkpoint-review-" + head[:12])
assert not packet.exists()
contents = {
    "01-draft.md": body.encode(),
    "02-delivery.json": encode({
        "receiptSnapshot": head, "contentSnapshot": content, "verifiedDeliveries": deliveries,
        "sourceAccounting": provenance["sourceAccounting"],
        "scope": "Exact-run receipts and signatures. Exported-tree/runtime equality is the invariant, not eternal ZIP-container or release-asset immutability.",
    }),
    "03-review.json": encode({key: acceptance[key] for key in (
        "snapshot", "findings", "reviewCorrections", "verdictScopes", "responseCounts",
        "usageCounts", "actualResponseAndUsageModels", "articleVerdicts", "optionalDispositions", "limits")}),
    "04-gates.json": encode({
        "finalLocalAudit": load(F / "b207-closure-audit.txt"),
        "closureGateExits": load(F / "b207-closure-gates.json"),
        "canonicalValidation": (F / "b207-closure-validate.txt").read_text("utf-8"),
        "native": load(F / "b207-confirmation-f25e5cbbf4d6/native-results.json"),
        "legacyLint": {
            "exitCode": 1, "errors": 10, "warnings": 29,
            "scope": "Original legacy lint, not the separate exit0 single-article Ada readability invocation.",
        },
        "limits": "Fresh targeted executions used the corrected worktree bytes before the signed correction. Their source/manifest hashes bind the runs to that commit; they are not post-commit or whole-app executions. The original515-unit suite and reverse evidence remain carried.",
    }),
    "06-type-cues.json": encode({
        "record": type_record, "publication": type_delivery,
        "scope": "Separate already-published retained-word cue repair, not B207 additions.",
    }),
    "05-ledger.json": encode({key: ledger[key] for key in (
        "status", "members", "published", "reviewClosed", "runtimePublished", "baseCommit",
        "selectionBase", "reviewedSnapshot", "integratedSnapshot", "publication", "accounting",
        "readingDispositions", "requiredReciprocalPairs")}),
    "snapshot.txt": (
        f"Receipt/main: {head}\nContent/closure: {content}\nLearner review: {ledger['reviewedSnapshot']}\n"
        f"Content version: {acceptance['contentVersion']}\n"
        "Scope: public issue60 checkpoint only; no new content review or publication permission.\n"
        "The closure's1060/168 figures describe the accepted base; current published counts are1065/163.\n"
    ).encode(),
}
assert all(len(value) < 20000 for value in contents.values()), {name: len(value) for name, value in contents.items()}
packet.mkdir()
for name, payload in contents.items():
    (packet / name).write_bytes(payload)
inventory = {name: {"sha256": sha(payload), "bytes": len(payload), "lines": len(payload.splitlines())}
             for name, payload in contents.items()}
(packet / "inventory.json").write_bytes(encode(inventory))
draft = F / "b207-issue-comment.md"
assert not draft.exists()
draft.write_bytes(contents["01-draft.md"])
print(json.dumps({"packet": str(packet), "contentCommit": content, "receiptCommit": head,
                  "draftSha256": sha(contents["01-draft.md"]), "inventorySha256": sha(encode(inventory)),
                  "files": inventory}))
