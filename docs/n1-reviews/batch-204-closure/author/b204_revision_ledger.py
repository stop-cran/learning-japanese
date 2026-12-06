"""Refresh derived guard declarations while retaining the original author and review records."""
import copy
import hashlib
import json
import subprocess
from pathlib import Path

import yaml

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
INITIAL = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"
name = "docs/n1-sources/batch-204-progress.json"
path = ROOT.joinpath(*name.split("/"))
original = subprocess.check_output(["git", "show", f"{INITIAL}:{name}"])
assert path.read_bytes().replace(b"\r\n", b"\n") == original
ledger = json.loads(original)
assert ledger["baseCommit"] == BASE and not ledger["reviewClosed"] and not ledger["published"]
old = copy.deepcopy(ledger)
kanji_raw = (F / "b204-kanji-cases-review-v1.json").read_bytes()
word_raw = (F / "b204-word-cases-review-v1.json").read_bytes()
kanji, words = json.loads(kanji_raw), json.loads(word_raw)
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def verify(kind, key, expected):
    for identity, guards in expected.items():
        article = ROOT / kind / f"{identity}.md"
        meta = yaml.safe_load(article.read_text("utf-8").split("---", 2)[1])
        assert meta.get("quiz_exclusions", []) == guards, identity
    return [{key: identity, "exclude": guards} for identity, guards in expected.items() if guards]


ledger["kanjiQuizAudit"]["directExclusions"] = verify("kanji", "kanji", kanji["directGuards"])
ledger["wordQuizAudit"]["directExclusions"] = sorted(verify("words", "word", words["directGuards"]), key=lambda row: row["word"])
ledger["sources"]["literalWordCasesSha256"] = sha(word_raw)
ledger["sources"]["literalKanjiCasesSha256"] = sha(kanji_raw)
ledger["reviewRevision"] = {
    "initialReviewSnapshot": INITIAL,
    "initialLedgerSha256": sha(original),
    "status": "corrected-candidate-awaiting-original-reviewer-confirmations",
    "contentVersion": json.loads((ROOT / "manifest.json").read_bytes())["contentVersion"],
    "factualCorrection": "匡's modern-shape comparison now identifies 斤, not 工, inside 匠.",
    "addedKanjiGuards": [row["pair"] for row in kanji["reviewAdditions"]],
    "removedWordGuards": [row["pair"] for row in words["removedGuards"]],
    "clarityChanges": [
        "Replace authoring-pipeline terms in learner reading rows without changing any frozen or selected reading.",
        "Add selective kana to the 匡 comparison words, 和人 spelling note and 偲ぶ conjugation examples.",
        "Unwrap only the twelve new articles' prose and bullets for responsive reflow; the six retained cards are unchanged from the initial review snapshot."
    ],
    "supportDecisionStatus": "All four untagged choices still require completed row-specific confirmations.",
    "priorityEvidence": {
        "qualifyingAdditionalTags": ["news2", "spec2"],
        "ownerComment": "https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        "hiei": "The original 114/128 blocker was absent from the initial mechanical packet. A separately compiled hypothetical replacement on the exact initial six-card review snapshot again exposed valid ひえいさん as wrong in 114/128 draws. This is not a categorical place-name exclusion or policy waiver."
    },
    "reviewProcessException": "Correctness's initial all-serial claim was contradicted by five overlapping calls (seven overlapping pairs). Original evidence is retained and explicit correction plus bounded serial completion is pending.",
    "limits": [
        "Review reports and native results remain independently hash-bound; this derived ledger update is not acceptance.",
        "Neither browser nor JVM observations certify Android import, physical-device behavior, glyph coverage or arbitrary pools.",
        "Accepted delivery remains 1043 of 1228 additions until publication and its checks succeed."
    ]
}
for key in ("supportMappings", "supplementaryMappings", "requiredReciprocalPairs", "changedReusedPassages",
            "readingDispositions", "curatedProjection", "sourceRows", "published", "reviewClosed"):
    assert ledger[key] == old[key], key
path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"kanjiGuardPairs": 70, "wordGuardPairs": 20, "readingRowsUnchanged": 19,
                  "reciprocalPairsUnchanged": 12, "published": False}))
