"""Reconcile initial author checks without losing their failures or baseline."""
import json
import shutil
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
path = root / "docs/n1-sources/batch-179-progress.json"
ledger = json.loads(path.read_bytes())
assert not ledger["runtimePublished"] and "authorCorrections" not in ledger
for c, old in {"漂": ["票", "標", "際"], "漆": ["様", "桟", "泉"]}.items():
    fm = yaml.safe_load((root / "kanji" / (c + ".md")).read_text("utf-8").split("---", 2)[1])
    assert ledger["quizAudit"][c]["distractors"] == old
    ledger["quizAudit"][c]["distractors"] = fm["distractors"]
    ledger["quizAudit"][c]["labels"] = [
        yaml.safe_load((root / "kanji" / (d + ".md")).read_text("utf-8").split("---", 2)[1])["title"]
        for d in fm["distractors"]
    ]
reused = [row for row in ledger["changedReusedPassages"]
          if row["article"] == "kanji/養.md" and row["before"].startswith("and [扶]")]
assert len(reused) == 1
reused[0]["before"] = "in 養分 " + reused[0]["before"]
reused[0]["after"] = "in 養分, " + reused[0]["after"]
assert reused[0]["after"] in (root / "kanji/養.md").read_text("utf-8")
for row in ledger["wordQuizAudit"]["directExclusions"]:
    if row["word"] == "溝":
        assert row["exclude"] == ["海溝", "下水", "隙間", "こう"]
        row["exclude"] = ["海溝", "下水", "隙間"]
initial_proof = files / "b179-meaning-regressions-initial.json"
assert not initial_proof.exists()
shutil.copyfile(files / "b179-meaning-regressions.json", initial_proof)
ledger["authorCorrections"] = {
    "beforeIndependentReview": True,
    "initialManifestVersion": "0d73efbaf139d9e6",
    "changes": [
        {
            "article": "kanji/漂.md",
            "beforeDistractors": ["票", "標", "際"],
            "afterDistractors": ["票", "要", "際"],
            "evidence": "Initial quiz_safety found an existing direct 票-標 exclusion inside the curated option set. Replace 標 with distinct 要; retain all target exclusions."
        },
        {
            "article": "kanji/漆.md",
            "beforeDistractors": ["様", "桟", "泉"],
            "afterDistractors": ["本", "休", "来"],
            "evidence": "Initial exact reading_exposure found a real Starter-padding しち collision. All three replacement look-alikes exist in Starter and provide distinct non-attested on and kun choices. Keep all frozen metadata and verify the full, Starter and one-holder pools."
        },
        {
            "article": "kanji/養.md",
            "evidence": "The author diff exposed a missing separator in the updated constituent enumeration. The exact recorded replacement now includes the comma; no other old content changes."
        },
        {
            "article": "words/溝.md",
            "beforeExclusions": ["海溝", "下水", "隙間", "こう"],
            "afterExclusions": ["海溝", "下水", "隙間"],
            "evidence": "The existing こう is a demonstrative, not the numeric 溝 entry, and its displayed meaning does not overlap 溝. Native word-reading generation does not consult meaning exclusions. Remove the unjustified pair rather than claiming it protects the attested numeric reading; exact reading reachability remains a separate proof."
        }
    ],
    "initialGateLimits": [
        "Initial reading_exposure exits zero despite reporting a Starter-padding hit; do not treat exit status as absence of that learner-visible risk.",
        "Initial local-proofs expected only two removed metadata warnings but actual exact-base comparison found five. The identities were checked, and the assertion was corrected without weakening baseline equality.",
        "The first author-update attempt incorrectly searched a recorded replacement fragment as if it were the entire 養 sentence. It failed before writing anything. Extend that exact fragment to include its adjacent separator, preserving the actual base-to-draft edit.",
        "The normal git diff whitespace check reports preserved CRLF as trailing whitespace. The explicit cr-at-eol check passes; inherited line endings are not normalized away.",
        "Thirty-seven old lint errors and fifty-four retained warnings remain in the scoped baseline. The twenty-six new articles are checked separately.",
        "The original session author templates remain initial inputs. The actual draft and this reconciliation record, not rerendering those templates, define the corrected candidate."
    ]
}
path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Reconciled B179 author corrections; independent review still pending.")
