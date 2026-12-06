"""Retain publication identities, then prepare the evidence-bound B203 issue checkpoint."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
load = lambda path: json.loads(path.read_bytes())
sha = lambda raw: hashlib.sha256(raw).hexdigest()
git = lambda *args: subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8").strip()
ledger = load(ROOT / "docs" / "n1-sources" / "batch-203-progress.json")
assert ledger["runtimePublished"] and ledger["published"] == ["亮", "伊", "伍", "伶", "伽"]
content = ledger["publication"]["commit"]
content_verified = load(F / ("b203-verified-" + content[:12] + ".json"))
assert content_verified["commit"] == content
content_receipt = load(Path(content_verified["receipt"]))
assert content_receipt["contentVersion"] == "b088cf159de0befb"
assert content_receipt["verifiedRuntimeHashes"] == 11272
identities_path = F / ("b203-github-identities-" + content[:12] + ".json")
identities = load(identities_path)
assert identities["head"] == content and len(identities["commits"]) == 4
assert all(row["verified"] and row["reason"] == "valid"
           and row["authorLogin"] == row["committerLogin"] == "stop-cran"
           for row in identities["commits"])
if sys.argv[1:] == ["receipt-evidence"]:
    assert git("rev-parse", "HEAD") == content
    directory = ROOT / "docs" / "n1-reviews" / "batch-203-publication"
    for leaf, source in (
        ("signature-audit.json", identities_path),
        ("registered-key.json", F / ("b203-registered-key-" + content[:12] + ".json")),
        ("author/b203_checkpoint.py", Path(__file__)),
    ):
        target = directory / leaf
        assert not target.exists()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source.read_bytes())
    print(json.dumps({"contentCommit": content, "githubVerifiedCommits": 4,
                      "signatureAuditSha256": sha(identities_path.read_bytes())}))
elif sys.argv[1:] == ["issue"]:
    assert not git("status", "--porcelain")
    head = git("rev-parse", "HEAD")
    assert head == git("ls-remote", "origin", "refs/heads/main").split()[0]
    verified = load(F / ("b203-verified-" + head[:12] + ".json"))
    receipt = load(Path(verified["receipt"]))
    assert verified["commit"] == receipt["commit"] == head != content
    head_identity = load(F / ("b203-github-identities-" + head[:12] + ".json"))
    assert head_identity["head"] == head and len(head_identity["commits"]) == 1
    signature, = head_identity["commits"]
    assert signature == {
        "commit": head, "verified": True, "reason": "valid",
        "authorLogin": "stop-cran", "committerLogin": "stop-cran",
    }
    assert receipt["manifestSha256"] == content_receipt["manifestSha256"]
    assert receipt["contentVersion"] == content_receipt["contentVersion"]
    account = ledger["accounting"]
    assert (account["publishedPendingRecordsWithCards"], account["publishedN1Additions"],
            account["n2Placements"], account["undelivered"], account["notStarted"]) == (1043, 1037, 6, 185, 185)
    content_ci = load(ROOT / "docs" / "n1-reviews" / "batch-203-publication" / "ci-run.json")
    assert content_ci["headSha"] == content and content_ci["conclusion"] == "success"
    body = f"""### B203 published: 亮・伊・伍・伶・伽

Five name-use kanji, four support words (亮察、伊、伶人、伽藍), five stroke files and bounded updates to five retained articles are delivered. 伍 reuses the established 五 identity instead of duplicating the lexeme; 五 retains its N5 level. All 14 frozen readings remain, with five selected keys and nine source-only dispositions. Nine required link pairs are reciprocal.

- Learner-reviewed snapshot: `fa83f731a870bb959707f7cd64e4b54c7b8a69bf`; final reviewed code: `d4454ffa0fe3c8132d6715cc60cba7795e955569`.
- Content and closure: `{content}`; [CI {content_verified['runId']}]({content_ci['url']}).
- Accepted receipt/main: `{head}`; [CI {verified['runId']}](https://github.com/stop-cran/learning-japanese/actions/runs/{verified['runId']}).
- Both delivered commits preserve **11,272 runtime hashes**, content version `b088cf159de0befb`, manifest SHA-256 `{receipt['manifestSha256']}`. Their exact GitHub ZIPs and indexed packages were verified, including anonymous package downloads in CI. All four content-stack commits and the receipt commit are GitHub-verified under `stop-cran`; contributor evidence is excluded from delivery.

The [complete reports and reconciliation](https://github.com/stop-cran/learning-japanese/tree/{head}/docs/n1-reviews/batch-203-closure) retain separate **CLEAN** assigned-facet and scoped-coverage verdicts for the bounded 14-article sample. Response/usage evidence verifies Claude, GPT and Gemini families. Original reviewers confirmed the four revised learner files; the original consistency reviewer separately accepted the audit-code correction. All eleven original reports and their initial findings remain unchanged.

The revisions add 五's Type-only spelling cue without changing grading, attribute 亮察's を/する construction under the actual dictionary spelling, clarify 亮's kanji/okurigana split and 伽's name-use classification, and preserve raw spelling cues across the N1 reuse audit and ordinary metadata reader. The controlled parent-code run rejects the regression cases; the corrected targeted and full suites passed (42 and 507 tests). The fresh review-closed-tree validator and batch audit also pass.

The initial correctness reviewer made one overlapping pair of reads and misstated that pacing; the same reviewer corrected the report and reread the affected contracts serially. Original evidence and the exception remain. Receipt supplements distinguish complete substantive delivery from two trimmed terminal blank lines; hashes do not establish comprehension or image exposure.

The reading conclusion is bounded to supported complete-content routes. The reduced 伍+伊 counterexample remains real, while 16 native branch fixtures and 1,472 sampled reading draws passed. Raw `reading_options=1` and `lint=1` remain disclosed diagnostics, not clean gates. Extracted JVM witnesses and reported browser inspections are not Compose, Android-device, physical-phone, font or arbitrary-pool certification. Historical 411-article visual acceptance is not inferred from B203. Package assets were checked at delivery time; their release is not claimed immutable.

Frozen accounting is now **1,043/1,228 additions delivered = 1,037 N1 + six preserved N2; 185 name-use rows remain, zero Jōyō**. Four pre-existing source members remain separate. Next, at this accepted boundary: the already-owned 合唱/啓発/喚起/喪失/嗣子 composition maintenance, then a concrete integration path for the historical candidate without rewriting its frozen 33-patch chronology or treating missing visual exposure as acceptance. The overall N1 mission is not complete.
"""
    target = F / "b203-issue-comment.md"
    assert not target.exists()
    target.write_text(body, "utf-8", newline="\n")
    print(json.dumps({"contentCommit": content, "receiptCommit": head,
                      "delivered": 1043, "remaining": 185, "commentPath": str(target)}))
else:
    raise SystemExit("Expected receipt-evidence or issue")
