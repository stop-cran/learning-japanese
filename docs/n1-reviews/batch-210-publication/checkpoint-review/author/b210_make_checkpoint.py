"""Freeze a public checkpoint only after content and receipt deliveries verify."""
from pathlib import Path
import hashlib
import json
import os
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
REPO = "stop-cran/learning-japanese"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())
read = lambda *args: subprocess.check_output(args, cwd=ROOT).decode("utf-8").strip()
git = lambda *args: read("git", "-c", "core.longpaths=true", "-c", "credential.helper=",
                         "-c", "credential.helper=!gh auth git-credential", *args)
os.environ["GH_TOKEN"] = read("gh", "auth", "token", "--user", "stop-cran")
assert read("gh", "api", "user", "--jq", ".login") == "stop-cran"
assert not git("status", "--porcelain")
head = git("rev-parse", "HEAD")
assert git("ls-remote", "origin", "refs/heads/main").split()[0] == head
ledger = load(ROOT / "docs/n1-sources/batch-210-progress.json")
assert ledger["runtimePublished"] and ledger["published"] == ledger["reviewClosed"] == ledger["members"]
content = ledger["publication"]["commit"]
assert head != content and git("rev-parse", content + "^") == ledger["integratedSnapshot"]
acceptance = load(F / "b210-acceptance.json")
assert acceptance["snapshot"] == "6069b8c188750c489b7bec8af4f23fe496ca6add"
assert not acceptance["actionableOpenFindings"] and not acceptance["pendingReportClarifications"]
assert len(acceptance["articleVerdicts"]) == 21
provenance = load(ROOT / "docs/n1-reviews/batch-210-publication/provenance.json")
deliveries, pushed = [], []
for kind, commit in (("content", content), ("receipt", head)):
    verified_path = F / ("b210-verified-" + commit[:12] + ".json")
    verified = load(verified_path)
    receipt, local = load(Path(verified["receipt"])), load(Path(verified["localZipReceipt"]))
    discovery = load(F / ("b210-ci-discovery-" + commit[:12] + ".json"))
    identities = load(F / ("b210-github-identities-" + commit[:12] + ".json"))
    assert verified["commit"] == receipt["commit"] == local["commit"] == discovery["commit"] == commit
    assert receipt["manifestSha256"] == local["manifestSha256"] == acceptance["manifestSha256"]
    assert receipt["contentVersion"] == local["contentVersion"] == acceptance["contentVersion"]
    assert receipt["verifiedRuntimeHashes"] == local["verifiedRuntimeHashes"] == 11388
    for key in ("manifestEqual", "zipNamesEqualExportedTree", "allPublishingBudgetsPassed",
                "contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed"):
        assert receipt[key] is local[key] is True, key
    packages = receipt["packages"]
    assert packages["commit"] == commit and packages["status"] in {"published-verified", "already-published-verified"}
    assert packages["verifiedAfterUpload"] and packages["verifiedPublicDownload"]
    assert len([row for row in packages["assets"] if row["name"].endswith(".zip")]) == 4
    assert identities["head"] == commit and all(
        row["verified"] and row["reason"] == "valid"
        and row["authorLogin"] == row["committerLogin"] == "stop-cran" for row in identities["commits"])
    pushed.extend(row["commit"] for row in identities["commits"])
    deliveries.append({
        "kind": kind, "commit": commit, "ciUrl": discovery["run"]["html_url"],
        "runId": verified["runId"], "verificationRecordSha256": sha(verified_path.read_bytes()),
        "publicReceiptSha256": sha(Path(verified["receipt"]).read_bytes()),
        "localZipReceiptSha256": sha(Path(verified["localZipReceipt"]).read_bytes()),
        "signatureEvidence": identities, "receipt": receipt,
    })
assert len(pushed) == len(set(pushed)) == 7
assert set(pushed) == set(git("rev-list", ledger["baseCommit"] + ".." + head).splitlines())
assert provenance["sourceAccounting"] == {
    "delivered": 1081, "n1Additions": 1075, "n2Placements": 6, "remaining": 147, "overallN1TaskComplete": False,
}
assert ledger["accounting"]["publishedPendingRecordsWithCards"] == 1081 and ledger["accounting"]["undelivered"] == 147
rows = load(ROOT / "docs/n1-sources/source-index.json")
remaining = [row for row in rows if row["statusAtFreeze"] == "pending" and not (ROOT / row["article"]).exists()]
assert len(remaining) == 147 and all(str(row["metadata"]["grade"]) == "9" for row in remaining)
assert sum(map(sum, (row.values() for row in acceptance["responseCounts"].values()))) == 296
assert sum(map(sum, (row.values() for row in acceptance["usageCounts"].values()))) == 294
assert len(acceptance["execution"]["reviewIntervals"]) == 12
typed_path = F / "b210-native-type-integrated-v3/report.json"
typed = load(typed_path)
assert typed["parsedWordsPerStage"] == 5835 and typed["casesPerStage"] == 62
assert typed["contentVersion"] == "8a2225bdb5d1b89f"
grade_changes = [row for row in typed["changes"] if row["before"]["verdict"] != row["after"]["verdict"]]
assert len(typed["changes"]) == 25 and len(grade_changes) == 12
url = "https://github.com/" + REPO
body = f"""### B210 published: 捷・捺・敦・斐・於

**Added:** five kanji cards and stroke files, plus six word articles: 敏捷, 押捺, 斐然, 正義の名において, 押印 and 捺印. Ten retained articles have bounded updates. Twenty frozen reading rows are accounted for: five selected practice keys and 15 source-only reference readings. Eighteen reciprocal support pairs cover eight mapped articles.

**Progress: 1,081/1,228 frozen additions delivered; 147 name-use rows remain.** This comprises 1,075 N1 additions and six preserved N2 placements. The four pre-existing source members and 妖 exception are separate. The overall N1 task is not finished.

**Delivery:** content/closure [`{content[:12]}`]({url}/commit/{content}) and durable receipt [`{head[:12]}`]({url}/commit/{head}). GitHub verified all seven newly pushed commits and identifies `stop-cran` as author and committer. Both exact-commit automated runs passed: [content]({deliveries[0]["ciUrl"]}) and [receipt]({deliveries[1]["ciUrl"]}). Each downloaded commit archive matched all 11,388 runtime hashes at contentVersion `{acceptance["contentVersion"]}`. Both runs verified four indexed packages after upload and public download. These are point-in-time checks, not guarantees of permanent ZIP bytes or release assets.

**Review:** the three original reviewers confirmed correctness, consistency/quiz safety and comprehensibility; scoped coverage was assessed separately. Recorded response/usage models were Claude Opus 5.5, GPT-6.2 Sol and Gemini 4 Neon. All 21 article scopes are CLEAN within their assigned bounds, not exhaustively certified. Retained verdicts cover changes and direct interactions, not inherited teaching. Twelve disjoint serial stages are preserved; the overlapping historical policy receipt is not counted twice. Final confirmations checked the one-word 押印 correction and carried unchanged evidence for the other 20 scopes.

**Corrections:** genuine seal-action synonyms now have articles and directional typing alternatives. The general 押す “push” clue remains asymmetric. A なつ-specific 捺 cue handles the spelling 押なつ without excluding the synonymous words. A direct 敦–崇 safeguard covers their esteem/reverence overlap. A Type-only 速 cue selects 速い without denying the other spellings' documented speed sense. The retained notes now supply kana and avoid an exhaustive component claim; 押印 addresses the learner rather than an author.

**Source qualifications:** tagged 押捺 remains 捺's primary support; supplementary untagged 捺印 repairs the demonstrated shared-clue problem. The 斐/生き甲斐 allocation caveat remains documented. For 於, the adopted policy reading checks the exact whole spelling, reading and sense of 正義の名に於て; it is not an owner waiver. Shorter rare-marked forms are not promoted, the teaching model stays kana, and no frequency ranking is claimed.

**Evidence and limits:** the expanded snapshot ran 526 local tests. The final change was one English word and its manifest digest, with current canonical/archive/package checks and two fresh browser captures. Finite tests use real core logic for Kanji and typing; Word selectors use extracted code with a compile stand-in, not the whole app. Legacy lint remains nonzero (15 errors, 35 warnings); two inherited wording flags remain. Browser evidence does not certify Android or phone fonts. One review stage used the forbidden primary checkout for seven read-only Git calls; the deviation is recorded and the final follow-up used the correct worktree.

See the [review closure]({url}/blob/{content}/docs/n1-reviews/batch-210-closure/reconciliation.md), [publication receipt]({url}/blob/{head}/docs/n1-reviews/batch-210-publication/provenance.json) and [ledger]({url}/blob/{head}/docs/n1-sources/batch-210-progress.json). The closure's 1,076-delivered/152-absent accounting describes the pre-publication baseline.

**Plan:** continue the remaining name-use batches and final reconciliation, then address [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) with the needed font additions.
"""
contents = {
    "01-draft.md": body.encode(),
    "02-delivery.json": encode({"receiptSnapshot": head, "contentSnapshot": content,
                                "verifiedDeliveries": deliveries, "sourceAccounting": provenance["sourceAccounting"]}),
    "03-reconciliation.json": encode({key: acceptance[key] for key in (
        "snapshot", "findings", "reviewCorrections", "writerDiagnostics", "optionalDispositions")}),
    "04-review-coverage.json": encode({
        **{key: acceptance[key] for key in ("snapshot", "verdictScopes", "responseCounts", "usageCounts",
                                           "actualResponseAndUsageModels", "articleVerdicts")},
        "execution": acceptance["execution"],
    }),
    "05-gates.json": encode({
        "closureAudit": load(F / "b210-closure-audit.json"),
        "closureValidation": (F / "b210-closure-validate.txt").read_text("utf-8"),
        "expandedTests": load(F / "b210-review-freeze-v3.json")["tests"],
        "finalCopy": load(F / "b210-final-copy-freeze.json"),
        "nativeType": {
            **{key: typed[key] for key in ("androidRevision", "manifestSha256", "contentVersion",
                                         "parsedWordsPerStage", "casesPerStage", "limits")},
            "wholeRowsChanged": len(typed["changes"]), "gradesChanged": len(grade_changes),
            "reportSha256": sha(typed_path.read_bytes()),
        },
        "legacyLint": {"exitCode": 1, "errors": 15, "warnings": 35},
        "timing": "526 tests/native evidence are from8e; final English copy delta changes no code or front matter. Final-copy receipts and later public CI/download receipts are distinct.",
    }),
    "06-ledger.json": encode({key: ledger[key] for key in (
        "status", "members", "published", "reviewClosed", "runtimePublished", "baseCommit", "selectionBase",
        "reviewedSnapshot", "integratedSnapshot", "publication", "accounting", "readingDispositions", "requiredReciprocalPairs")}),
    "07-limits.json": encode({"limits": acceptance["limits"],
                             "qualification": "Pre-publication counts/gates are historical;02-delivery provides subsequent verified publication."}),
    "snapshot.txt": (
        f"Receipt/main: {head}\nContent/closure: {content}\nLearner final: {acceptance['snapshot']}\n"
        f"Content version: {acceptance['contentVersion']}\n"
        "Scope: public issue60 checkpoint, not a new learner review or publication permission.\n"
        "Delivered additions1081 (N1-only1075 plus N2placements6);147 absent. "
        "Closure1076/152 is the pre-B210 baseline.\n"
    ).encode(),
}
packet = F / ("b210-checkpoint-review-" + head[:12])
assert not packet.exists() and not (F / "b210-issue-comment.md").exists()
assert all(len(value) < 20000 for value in contents.values()), {name: len(value) for name, value in contents.items()}
packet.mkdir()
for name, payload in contents.items():
    (packet / name).write_bytes(payload)
inventory = {name: {"sha256": sha(payload), "bytes": len(payload), "lines": len(payload.splitlines())}
             for name, payload in contents.items()}
(packet / "inventory.json").write_bytes(encode(inventory))
(F / "b210-issue-comment.md").write_bytes(contents["01-draft.md"])
(F / "b210-checkpoint-routing.json").write_bytes(encode({
    "acceptanceSha256": sha((F / "b210-acceptance.json").read_bytes()),
    "reviewers": {
        "consistency": {"sessionId": "41f6cae2-9723-485f-81ee-b036e2e46899", "actualResponseAndUsageModel": "gpt-6.2-sol"},
        "comprehensibility": {"sessionId": "1263111c-56aa-440c-8ff0-b0b92841cb8c", "actualResponseAndUsageModel": "gemini-4-neon"},
    },
}))
print(json.dumps({"packet": str(packet), "contentCommit": content, "receiptCommit": head,
                  "draftSha256": sha(contents["01-draft.md"]), "files": inventory}))
