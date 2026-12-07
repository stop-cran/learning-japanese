"""Freeze an unposted B208 checkpoint after both public deliveries verify."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
REPO = "stop-cran/learning-japanese"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda path: json.loads(path.read_bytes())


def read(*args):
    return subprocess.check_output(args, cwd=ROOT).decode("utf-8").strip()


def git(*args):
    return read("git", "-c", "core.longpaths=true", "-c", "credential.helper=",
                "-c", "credential.helper=!gh auth git-credential", *args)


os.environ["GH_TOKEN"] = read("gh", "auth", "token", "--user", "stop-cran")
assert read("gh", "api", "user", "--jq", ".login") == "stop-cran"
assert not git("status", "--porcelain")
head = git("rev-parse", "HEAD")
assert git("ls-remote", "origin", "refs/heads/main").split()[0] == head
ledger = load(ROOT / "docs" / "n1-sources" / "batch-208-progress.json")
assert ledger["runtimePublished"] and ledger["published"] == ledger["reviewClosed"] == ledger["members"]
content = ledger["publication"]["commit"]
assert head != content and git("rev-parse", content + "^") == ledger["integratedSnapshot"]
acceptance = load(F / "b208-acceptance.json")
assert acceptance["snapshot"] == "905d3f665706fcb7c2172ce1d04af9e6022f32f0"
assert not acceptance["actionableOpenFindings"] and not acceptance["pendingReportClarifications"]
assert len(acceptance["articleVerdicts"]) == 21 and len(acceptance["findings"]) == 11
provenance = load(ROOT / "docs" / "n1-reviews" / "batch-208-publication" / "provenance.json")
deliveries, pushed = [], []
for kind, commit in (("content", content), ("receipt", head)):
    verified_path = F / ("b208-verified-" + commit[:12] + ".json")
    verified = load(verified_path)
    receipt, local = load(Path(verified["receipt"])), load(Path(verified["localZipReceipt"]))
    discovery = load(F / ("b208-ci-discovery-" + commit[:12] + ".json"))
    identities = load(F / ("b208-github-identities-" + commit[:12] + ".json"))
    assert verified["commit"] == receipt["commit"] == local["commit"] == discovery["commit"] == commit
    assert receipt["manifestSha256"] == local["manifestSha256"] == acceptance["manifestSha256"]
    assert receipt["contentVersion"] == local["contentVersion"] == acceptance["contentVersion"]
    assert receipt["verifiedRuntimeHashes"] == local["verifiedRuntimeHashes"] == 11357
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
    "delivered": 1071, "n1Additions": 1065, "n2Placements": 6,
    "remaining": 157, "overallN1TaskComplete": False,
}
assert ledger["accounting"]["publishedPendingRecordsWithCards"] == 1071
assert ledger["accounting"]["undelivered"] == 157
rows = load(ROOT / "docs" / "n1-sources" / "source-index.json")
remaining = [row for row in rows if row["statusAtFreeze"] == "pending"
             and not (ROOT / row["article"]).exists()]
assert len(remaining) == 157 and all(str(row["metadata"]["grade"]) == "9" for row in remaining)
responses = sum(sum(stages.values()) for stages in acceptance["responseCounts"].values())
usages = sum(sum(stages.values()) for stages in acceptance["usageCounts"].values())
assert (responses, usages) == (257, 255)
assert len(acceptance["execution"]["reviewIntervals"]) == 8
base_url = "https://github.com/" + REPO
body = f"""### B208 published: 巴・巽・庄・弘・彦・彬

**Added:** six kanji cards with stroke files, plus six word articles: 巴, 巽位, 庄屋, 広報, 俊彦 and 文質彬彬. Eight retained kanji articles and 俊足 have bounded changes. All 18 frozen reading rows are accounted for: six selected practice keys and 12 explicitly source-only rows. Thirteen reciprocal support pairs are recorded.

**Progress: 1,071/1,228 frozen additions delivered; 157 name-use rows remain.** Delivered additions comprise 1,065 N1 placements and six preserved N2 placements. The four pre-existing source members and 妖 exception are separate. The overall N1 task is not finished.

**Delivery:** content/closure [`{content[:12]}`]({base_url}/commit/{content}) and durable receipt [`{head[:12]}`]({base_url}/commit/{head}). All five newly pushed commits are GitHub-verified as `stop-cran`. Both exact-SHA CI runs passed: [content]({deliveries[0]["ciUrl"]}) and [receipt]({deliveries[1]["ciUrl"]}). Each downloaded commit archive matches all 11,357 runtime hashes at contentVersion `{acceptance["contentVersion"]}`. Both runs also verified four indexed packages after upload and public download. These are point-in-time checks, not guarantees of permanent ZIP-container bytes or release-asset immutability.

**Review:** the three original reviewers confirmed correctness, consistency/quiz safety and comprehensibility in their assigned scopes. Verified response/usage labels were Claude Opus 5.5, GPT-6.2 Sol and Gemini 4 Neon. All 21 article scopes are CLEAN in those facets and scoped coverage, not exhaustively certified. Eight unchanged bodies carry earlier verdicts; thirteen changed bodies have the documented confirmations. The archive keeps eight serial review stages: 257 response records and 255 usage records, counted separately.

**Corrections:** titles now distinguish 巽位's traditional on-reading compound and 庄屋's especially-Kansai usage. 彬 and 文質彬彬 also explain the documented simplicity interpretation. Direct choice guards cover 彬/粋, 庄/館, 弘/布 and 広報/掲示. 広報's prompt targets public-relations work while its article retains the bulletin sense. For 俊彦, exact 俊足 now earns one-way alternative credit; しゅんそく earns kana-only credit. The runner prompt does not accept 俊彦, and 駿足 is not the gifted-person spelling.

**Glyph correction:** the writer's first revision wrongly described 包's interior as a closed 巳 shape. The official 2010 Joyo glyph and same-font preview support a 己-like interior in the usual modern Japanese form. 巴's comparison was restored and the coupled retained 包 mnemonic corrected. The original criticism was withdrawn; its report and the mistaken intermediate revision remain preserved.

**Evidence and limits:** targeted JVM witnesses cover the corrected source bytes, not the whole app. Kanji selectors and Type use the real core; word selectors replay extracted native source with a compile stand-in. Of 31 supplied Type cases, only the two 俊彦 alternatives change grades; the other 29 do not. Actual alternative-feedback wording and phone presentation remain unverified. Legacy N1 lint still exits 1 with 13 errors and 33 warnings, including four pre-existing missing reading rows. Other passing diagnostics do not erase those findings. Browser captures do not certify Android fonts or device behavior; [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) remains open.

The [review closure]({base_url}/blob/{content}/docs/n1-reviews/batch-208-closure/reconciliation.md) preserves reports, reconciliation and source limits. Its 1,065-delivered/163-absent figures describe the accepted pre-push base. Current delivery is recorded in the [publication receipt]({base_url}/blob/{head}/docs/n1-reviews/batch-208-publication/provenance.json) and [ledger]({base_url}/blob/{head}/docs/n1-sources/batch-208-progress.json).

Next: remaining name-use batches and final reconciliation. Font additions follow N1 content completion; no next kanji batch has started.
"""
native = {}
for kind, mode in (("kanji", "reading"), ("kanji", "meaning"), ("words", "reading"), ("words", "meaning")):
    path = F / f"b208-native-{kind}-final" / (mode + "-glyph-v1") / "report.json"
    record = load(path)
    assert record["manifestSha256"] == acceptance["manifestSha256"] and record["exitCode"] == 0
    native[kind + "-" + mode] = {
        "source": path.relative_to(F).as_posix(), "sha256": sha(path.read_bytes()),
        **{key: record[key] for key in ("head", "androidRevision", "contentVersion",
                                      "manifestSha256", "exitCode", "resultLines", "limits")},
    }
typed_path = F / "b208-native-type-final-final-v2" / "report.json"
typed = load(typed_path)
assert typed["manifestSha256"] == acceptance["manifestSha256"]
assert typed["casesPerStage"] == 31 and len(typed["changesFromInitial"]) == 2
packet = F / ("b208-checkpoint-review-" + head[:12])
assert not packet.exists() and not (F / "b208-issue-comment.md").exists()
contents = {
    "01-draft.md": body.encode(),
    "02-delivery.json": encode({
        "receiptSnapshot": head, "contentSnapshot": content, "verifiedDeliveries": deliveries,
        "sourceAccounting": provenance["sourceAccounting"],
        "scope": "Exact-run receipts and signatures, not eternal container or release-asset immutability.",
    }),
    "03-reconciliation.json": encode({key: acceptance[key] for key in (
        "snapshot", "findings", "reviewCorrections", "writerDiagnostics", "optionalDispositions")}),
    "04-review-coverage.json": encode({key: acceptance[key] for key in (
        "snapshot", "verdictScopes", "responseCounts", "usageCounts",
        "actualResponseAndUsageModels", "articleVerdicts")}),
    "05-gates.json": encode({
        "finalLocalAudit": load(F / "b208-closure-audit.txt"),
        "closureGateExits": load(F / "b208-closure-gates.json"),
        "canonicalValidation": (F / "b208-closure-validate.txt").read_text("utf-8"),
        "diagnostics": load(F / "b208-confirmation-905d3f665706" / "diagnostic-results.json"),
        "native": native,
        "type": {"source": typed_path.relative_to(F).as_posix(), "sha256": sha(typed_path.read_bytes()),
                 **{key: typed[key] for key in (
                     "contentVersion", "manifestSha256", "parsedWordsPerStage", "casesPerStage",
                     "unchangedByFourHints", "changesFromInitial", "limits")}},
        "legacyLint": {"exitCode": 1, "errors": 13, "warnings": 33,
                       "scope": "Four pre-existing missing rows, six old structure-prefix assumptions and three old phonetic-key errors."},
        "timing": "Fresh targeted runs used dirty1c4b43ec bytes before the final signed correction. Full-corpus/manifest hashes bind them to905d; they are not post-commit executions.",
    }),
    "06-ledger.json": encode({key: ledger[key] for key in (
        "status", "members", "published", "reviewClosed", "runtimePublished", "baseCommit",
        "selectionBase", "reviewedSnapshot", "integratedSnapshot", "publication", "accounting",
        "readingDispositions", "requiredReciprocalPairs")}),
    "07-limits.json": encode({"limits": acceptance["limits"],
                             "qualification": "The acceptance's publication-pending counts and gates are historical;02-delivery.json supplies subsequently verified delivery."}),
    "snapshot.txt": (
        f"Receipt/main: {head}\nContent/closure: {content}\nLearner review: {ledger['reviewedSnapshot']}\n"
        f"Content version: {acceptance['contentVersion']}\n"
        "Scope: public issue60 checkpoint only; no new content review or publication permission.\n"
        "Closure counts1065/163 describe the accepted base; verified published counts are1071/157.\n"
    ).encode(),
}
assert all(len(value) < 20000 for value in contents.values()), {name: len(value) for name, value in contents.items()}
packet.mkdir()
for name, payload in contents.items():
    (packet / name).write_bytes(payload)
inventory = {name: {"sha256": sha(payload), "bytes": len(payload), "lines": len(payload.splitlines())}
             for name, payload in contents.items()}
(packet / "inventory.json").write_bytes(encode(inventory))
(F / "b208-issue-comment.md").write_bytes(contents["01-draft.md"])
print(json.dumps({"packet": str(packet), "contentCommit": content, "receiptCommit": head,
                  "draftSha256": sha(contents["01-draft.md"]),
                  "inventorySha256": sha(encode(inventory)), "files": inventory}))
