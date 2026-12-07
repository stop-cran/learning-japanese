"""Freeze the unposted B209 checkpoint only after both deliveries verify."""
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
ledger = load(ROOT / "docs" / "n1-sources" / "batch-209-progress.json")
assert ledger["runtimePublished"] and ledger["published"] == ledger["reviewClosed"] == ledger["members"]
content = ledger["publication"]["commit"]
assert head != content and git("rev-parse", content + "^") == ledger["integratedSnapshot"]
acceptance = load(F / "b209-acceptance.json")
assert acceptance["snapshot"] == "a1aa440db479c2d22fb742971b93ef4ebd2d895d"
assert acceptance["learnerReviewedSnapshot"] == "f58b959706e0b96ab087a58c9a4fdfcde6e56e03"
assert not acceptance["actionableOpenFindings"] and not acceptance["pendingReportClarifications"]
assert len(acceptance["articleVerdicts"]) == 17 and acceptance["codeIntegrationVerdict"] == "CLEAN"
provenance = load(ROOT / "docs" / "n1-reviews" / "batch-209-publication" / "provenance.json")
deliveries, pushed = [], []
for kind, commit in (("content", content), ("receipt", head)):
    verified_path = F / ("b209-verified-" + commit[:12] + ".json")
    verified = load(verified_path)
    receipt, local = load(Path(verified["receipt"])), load(Path(verified["localZipReceipt"]))
    discovery = load(F / ("b209-ci-discovery-" + commit[:12] + ".json"))
    identities = load(F / ("b209-github-identities-" + commit[:12] + ".json"))
    assert verified["commit"] == receipt["commit"] == local["commit"] == discovery["commit"] == commit
    assert receipt["manifestSha256"] == local["manifestSha256"] == acceptance["manifestSha256"]
    assert receipt["contentVersion"] == local["contentVersion"] == acceptance["contentVersion"]
    assert receipt["verifiedRuntimeHashes"] == local["verifiedRuntimeHashes"] == 11372
    for key in ("manifestEqual", "zipNamesEqualExportedTree", "allPublishingBudgetsPassed",
                "contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed"):
        assert receipt[key] is local[key] is True, key
    packages = receipt["packages"]
    assert packages["commit"] == commit
    assert packages["status"] in {"published-verified", "already-published-verified"}
    assert packages["verifiedAfterUpload"] and packages["verifiedPublicDownload"]
    assert len([row for row in packages["assets"] if row["name"].endswith(".zip")]) == 4
    assert identities["head"] == commit and all(
        row["verified"] and row["reason"] == "valid"
        and row["authorLogin"] == row["committerLogin"] == "stop-cran"
        for row in identities["commits"])
    pushed.extend(row["commit"] for row in identities["commits"])
    deliveries.append({
        "kind": kind, "commit": commit, "ciUrl": discovery["run"]["html_url"],
        "runId": verified["runId"], "verificationRecordSha256": sha(verified_path.read_bytes()),
        "publicReceiptSha256": sha(Path(verified["receipt"]).read_bytes()),
        "localZipReceiptSha256": sha(Path(verified["localZipReceipt"]).read_bytes()),
        "signatureEvidence": identities, "receipt": receipt,
    })
assert len(pushed) == len(set(pushed)) == 5
assert set(pushed) == set(git("rev-list", ledger["baseCommit"] + ".." + head).splitlines())
assert provenance["sourceAccounting"] == {
    "delivered": 1076, "n1Additions": 1070, "n2Placements": 6,
    "remaining": 152, "overallN1TaskComplete": False,
}
assert ledger["accounting"]["publishedPendingRecordsWithCards"] == 1076
assert ledger["accounting"]["undelivered"] == 152
rows = load(ROOT / "docs" / "n1-sources" / "source-index.json")
remaining = [row for row in rows if row["statusAtFreeze"] == "pending"
             and not (ROOT / row["article"]).exists()]
assert len(remaining) == 152 and all(str(row["metadata"]["grade"]) == "9" for row in remaining)
assert sum(map(sum, (value.values() for value in acceptance["responseCounts"].values()))) == 293
assert sum(map(sum, (value.values() for value in acceptance["usageCounts"].values()))) == 293
assert len(acceptance["execution"]["reviewIntervals"]) == 8
type_dir = F / "b209-native-type-review-corrected-v1"
typed = load(type_dir / "report.json")
assert typed["manifestSha256"] == acceptance["manifestSha256"]
grade_changes = [row for row in typed["changes"]
                 if row["before"]["verdict"] != row["after"]["verdict"]]
assert len(typed["changes"]) == 22 and len(grade_changes) == 3
assert {(row["after"]["head"], row["after"]["typed"], row["after"]["verdict"])
        for row in grade_changes} == {
    ("惣菜", "おかず", "Alternative"), ("おかず", "惣菜", "Alternative"),
    ("おかず", "そうざい", "KanaOnly"),
}
strict = load(F / "b209-native-strict-list" / "report.json")
url = "https://github.com/" + REPO
body = f"""### B209 published: 恕・惇・惟・惣・慧

**Added:** five kanji cards and stroke files, plus five word articles: 忠恕, 惇厚, 思惟, 惣菜 and 慧眼. Seven retained articles have bounded updates. All 17 frozen reading rows are accounted for: five selected practice keys and 12 source-only reference readings. Eleven reciprocal support pairs are recorded.

**Progress: 1,076/1,228 frozen additions delivered; 152 name-use rows remain.** This comprises 1,070 N1 additions and six preserved N2 placements. The four pre-existing source members and 妖 exception are outside that denominator. The overall N1 task is not finished.

**Delivery:** content/closure [`{content[:12]}`]({url}/commit/{content}) and durable receipt [`{head[:12]}`]({url}/commit/{head}). GitHub reports valid signatures for all five newly pushed commits and identifies `stop-cran` as their author and committer. Automated checks passed for both exact commits: [content]({deliveries[0]["ciUrl"]}) and [receipt]({deliveries[1]["ciUrl"]}). Each downloaded commit archive matched all 11,372 runtime file hashes at contentVersion `{acceptance["contentVersion"]}`. Both runs verified four indexed packages after upload and public download. These are point-in-time checks, not guarantees about permanent ZIP-container bytes or release assets.

**Review:** three original reviewers confirmed correctness, consistency/quiz safety and comprehensibility, with scoped coverage assessed separately. Recorded response/usage models were Claude Opus 5.5, GPT-6.2 Sol and Gemini 4 Neon. All 17 article scopes are CLEAN: no actionable defect established within the assigned scope, not exhaustive certification. Retained verdicts cover changed passages and direct interactions, not inherited teaching. Learner confirmations identify `f58b959706e0`. The later code-only correction at `a1aa440db479` preserves every learner file and the manifest. The consistency reviewer's separate code confirmation is not another article reread. Eight serial review stages and their original reports are preserved.

**Corrections:** dictionary headwords for 敦厚 are distinguished from the deliberate 惇厚 teaching spelling, without a frequency ranking. 忠恕's practice clue now identifies the Confucian principle instead of cross-accepting 惇厚; its broader meaning remains explained. 惣菜's cue names both accepted written starts, 惣 and お. Four direct Kanji Meaning safeguards cover 惇/衷, 惇/允, 慧/弁 and 慧/鋭. Source-only readings are defined on 惣, and 恕's shape comparison now appears in Notes. The reuse audit and existing validator list checks now reject native-invalid unquoted alternatives while preserving valid quoted strings.

**Evidence and limits:** 151 focused and 526 full local tests passed, with canonical validation and the actual batch audit clear. Eight regression cases failed before the strict-parser correction; a 36-case comparison also ran against the app's Kotlin core. Other finite tests use that core for Kanji and typing quizzes. Word selectors use extracted source with a compile stand-in, not the whole app. Compared with the same corpus stripped of the targeted typing declarations, three of 31 inputs change grades, all for the meal alternatives. Legacy lint still exits 1 with 10 phonetic/classification errors and 15 inherited warnings; no valid metadata was removed to silence it. Current pixel review covered 21 of 45 browser captures, not native Android or physical-phone behavior.

悌 remains deferred: its てい reading becomes a genuine competing answer for retained 弟 in sparse word-reading pools. Meaning exclusions do not fix those Reading choices. The separate [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) font work remains open.

See the [review closure]({url}/blob/{content}/docs/n1-reviews/batch-209-closure/reconciliation.md), [publication receipt]({url}/blob/{head}/docs/n1-reviews/batch-209-publication/provenance.json) and [ledger]({url}/blob/{head}/docs/n1-sources/batch-209-progress.json). Closure accounting describes the pre-publication baseline; the receipt and ledger record delivered totals.

**Plan:** continue the remaining name-use batches and final reconciliation, then add the needed Android fonts.
"""
contents = {
    "01-draft.md": body.encode(),
    "02-delivery.json": encode({"receiptSnapshot": head, "contentSnapshot": content,
                                "verifiedDeliveries": deliveries,
                                "sourceAccounting": provenance["sourceAccounting"]}),
    "03-reconciliation.json": encode({key: acceptance[key] for key in (
        "snapshot", "learnerReviewedSnapshot", "findings", "reviewCorrections",
        "writerDiagnostics", "optionalDispositions", "codeIntegrationVerdict")}),
    "04-review-coverage.json": encode({key: acceptance[key] for key in (
        "snapshot", "learnerReviewedSnapshot", "verdictScopes", "codeConfirmationScope",
        "responseCounts", "usageCounts", "actualResponseAndUsageModels", "articleVerdicts")}),
    "05-gates.json": encode({
        "actualBatchAudit": load(F / "b209-strict-list-audit.json"),
        "canonicalValidation": (F / "b209-strict-list-validate.txt").read_text("utf-8"),
        "targetedTests": (F / "b209-strict-list-green-targeted.txt").read_text("utf-8"),
        "fullTests": (F / "b209-strict-list-green-full.txt").read_text("utf-8"),
        "earlierCorrectedGateExits": load(F / "b209-gates-review-corrected-v1" / "results.json"),
        "nativeType": {
            **{key: typed[key] for key in ("androidRevision", "manifestSha256", "contentVersion",
                                         "parsedWordsPerStage", "casesPerStage", "limits")},
            "wholeRowsChanged": len(typed["changes"]), "gradeChanges": grade_changes,
            "installedStdout": (type_dir / "installed-stdout.tsv").read_text("utf-8"),
            "controlStdout": (type_dir / "without-target-declarations-stdout.tsv").read_text("utf-8"),
            "reportSha256": sha((type_dir / "report.json").read_bytes()),
        },
        "strictParser": {key: strict[key]
                         for key in ("headAtExecution", "caseCount", "repositoryAccepted",
                                     "nativeAccepted", "nativeRejectedRepositoryAcceptances", "limits")},
        "legacyLint": {"exitCode": 1, "errors": 10, "warnings": 15},
        "timing": "Learner selector/Type evidence was bound to f58 by corpus/manifest hashes. "
                  "The later strict-list run used f58+dirty code subsequently signed at a1aa; "
                  "it is distinct from content/receipt CI and not a whole-app test.",
    }),
    "06-ledger.json": encode({key: ledger[key] for key in (
        "status", "members", "published", "reviewClosed", "runtimePublished", "baseCommit",
        "selectionBase", "learnerReviewedSnapshot", "reviewedSnapshot", "integratedSnapshot",
        "publication", "accounting", "readingDispositions", "requiredReciprocalPairs")}),
    "07-limits.json": encode({"limits": acceptance["limits"],
                             "qualification": "Pre-publication counts/gates are historical; "
                                              "02-delivery supplies subsequent verified delivery."}),
    "snapshot.txt": (
        f"Receipt/main: {head}\nContent/closure: {content}\n"
        f"Learner: {acceptance['learnerReviewedSnapshot']}\nCode: {acceptance['snapshot']}\n"
        f"Content version: {acceptance['contentVersion']}\n"
        "Scope: public issue60 checkpoint, not a new learner review or publication permission.\n"
        "Delivered additions1076 (N1-only1070 plus N2placements6);152 absent. "
        "Closure1071/157 is the pre-B209 baseline.\n"
    ).encode(),
}
packet = F / ("b209-checkpoint-review-" + head[:12])
assert not packet.exists() and not (F / "b209-issue-comment.md").exists()
assert all(len(value) < 20000 for value in contents.values()), {name: len(value) for name, value in contents.items()}
packet.mkdir()
for name, payload in contents.items():
    (packet / name).write_bytes(payload)
inventory = {name: {"sha256": sha(payload), "bytes": len(payload), "lines": len(payload.splitlines())}
             for name, payload in contents.items()}
(packet / "inventory.json").write_bytes(encode(inventory))
(F / "b209-issue-comment.md").write_bytes(contents["01-draft.md"])
print(json.dumps({"packet": str(packet), "contentCommit": content, "receiptCommit": head,
                  "draftSha256": sha(contents["01-draft.md"]), "files": inventory}))
