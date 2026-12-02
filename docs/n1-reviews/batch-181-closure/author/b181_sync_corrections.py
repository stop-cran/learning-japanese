"""Reconcile derived B181 source records with the bounded reviewed corrections."""
import difflib
import json
import subprocess
import sys
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
initial = "bfc689002e636a601ed0483628f7c7509c2de1d5"
sys.path.insert(0, str(root / "tools"))
from audit_n1_pilot import offered_keys


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
         "-c", "core.quotepath=false", *args]
    )


def blob(name):
    return git("show", initial + ":" + name).decode("utf-8").replace("\r\n", "\n")


def meta(name):
    return yaml.safe_load((root / name).read_text("utf-8").split("---", 2)[1])


assert git("rev-parse", "HEAD").decode().strip() == initial
assert not git("diff", "--cached", "--name-only").strip()
expected = {
    "kanji/暑.md", "kanji/爽.md", "kanji/狩.md", "kanji/猟.md", "kanji/獲.md", "kanji/珠.md",
    "words/犠牲.md", "words/狩猟.md", "words/玉.md", "words/監獄.md", "words/真珠.md",
}
assert set(git("diff", "--name-only").decode("utf-8").splitlines()) == expected
name = "docs/n1-sources/batch-181-progress.json"
assert (root / name).read_text("utf-8") == blob(name), "Do not overwrite an existing correction ledger"
ledger = json.loads(blob(name))
reused = {row["article"] for row in ledger["changedReusedPassages"]}
assert reused & expected == {"kanji/暑.md", "words/玉.md"}
for path in sorted(reused & expected):
    before, after = blob(path), (root / path).read_text("utf-8")
    old, new = before.split("\n\n"), after.split("\n\n")
    reconstructed = before
    for kind, a, b, c, d in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes():
        if kind == "equal":
            continue
        assert kind == "replace", (path, kind)
        source, replacement = "\n\n".join(old[a:b]), "\n\n".join(new[c:d])
        assert source and replacement and reconstructed.count(source) == 1
        ledger["changedReusedPassages"].append({
            "article": path, "before": source, "after": replacement,
            "reviewSnapshot": initial,
        })
        reconstructed = reconstructed.replace(source, replacement, 1)
    assert reconstructed == after

for section in ("supportMappings", "supplementaryMappings"):
    for row in ledger[section]:
        if row["article"] == "words/玉.md":
            assert row["senseNumbers"] == [10]
            row["senseNumbers"] = [8, 10]
for row in ledger["readingDispositions"]:
    if (row["kanji"], row["reading"]) == ("獲", "え.る"):
        assert row["selected"]
        row.update(
            selected=False, sourceOnly=True,
            reason="Dictionary-supported え.る remains taught through 獲る (える) and 獲物 (えもの). The quiz is withheld because exact 獲る (とる), JMdict 2854609, is drawable as a wrong kun answer. Frozen metadata is preserved; unlisted と.る is included in the explicit safety inventory.",
        )
    if (row["kanji"], row["reading"]) == ("珠", "シュ"):
        row["article"] = "words/珠算.md"
        row["reason"] = "珠算 (しゅざん) gives the exact シュ example. 真珠 (しんじゅ) is separately taught with 珠 pronounced じゅ, without asserting a historical mechanism."
ledger["curatedProjection"] = []
for ch in ledger["membership"]:
    fm = meta(f"kanji/{ch}.md")
    ledger["curatedProjection"].append({
        "kanji": ch, "quizOnyomi": fm["quizOnyomi"], "onKeys": offered_keys(fm["quizOnyomi"]),
        "quizKunyomi": fm["quizKunyomi"], "kunKeys": offered_keys(fm["quizKunyomi"]),
    })
ledger["kanjiQuizAudit"]["directExclusions"] = [
    {"kanji": ch, "exclude": meta(f"kanji/{ch}.md")["quiz_exclusions"]}
    for ch in ledger["membership"]
]
ledger["wordQuizAudit"]["evidence"] = (
    "Complete pinned families, actual articles and bounded direct-pair probes. "
    "The 狩猟 title is clarified to hunting wild animals without changing its meaning, tags or exclusions. "
    "Corrected-snapshot probes and original-reviewer confirmations remain required."
)
ledger["sources"]["readingSafetyAdditions"] = {"獲": ["と.る"]}
ledger["sources"]["readingSafetyEvidence"] = {
    "entryId": "2854609", "spelling": "獲る", "reading": "とる", "senses": [1, 2],
    "allocation": "Exact one-kanji-plus-okurigana spelling: 獲 writes と and る remains kana.",
    "inventoryGap": "The retained automatic JMdict reading inventory inspects single-kanji headwords, so this okurigana entry requires an explicit addition. It is not promoted into frozen metadata.",
}
ledger["sources"]["reviewCorrections"] = {
    "initialSnapshot": initial,
    "changes": [
        "Withhold 獲's kun prompt while retaining its useful える teaching and all frozen readings.",
        "Add direct 爽/昭 and 爽/朗 meaning exclusions; the reproduced defect is bounded to partial pools.",
        "Narrow the 珠 alias gloss and explicitly cover the shared abacus-bead sense in canonical 玉.",
        "State 真珠/珠算 reading correspondences without an unverified mechanism; anchor シュ to 珠算.",
        "Add a 犠牲 victim-construction example and its abbreviation/especially-killed qualification.",
        "Describe 暑's recognition versus quiz selection in learner language without changing its quiz arrays.",
        "Add the verified 監獄 legal-name distinction, without a universal archaism/frequency claim.",
        "Clarify the standalone 狩猟 English label; no new confusable-words ledger pair was found.",
    ],
}
ledger["status"] = "corrected draft awaiting original-reviewer confirmation"
ledger["limits"][0] = "Unpublished corrected draft; not yet accepted, native-speaker, phone or Android verified."
selected = sum(row["selected"] for row in ledger["readingDispositions"])
keys = sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in ledger["curatedProjection"])
assert selected == 14 and keys == 13
assert len(ledger["requiredReciprocalPairs"]) == 41

external_path = root / "docs" / "n1-sources" / "batch-181-external-evidence.json"
external = json.loads(external_path.read_bytes())
assert "reviewFollowup" not in external
external["reviewFollowup"] = {
    "date": "2026-12-02", "initialSnapshot": initial,
    "records": [
        {
            "url": "https://www.kanjipedia.jp/kanji/0006906300",
            "actualHeading": "予; meaning branch (A) [豫], item 3",
            "shortExcerpt": "③ためらう。「猶予」",
            "observation": "The author's fresh fetch directly confirms the hesitation meaning and the exact 猶予 example in A3. This is not an inference from the familiar beforehand sense or a new etymology claim.",
            "access": "Actual source freshly read by the author. Child reviewers' denied fetches remain denied; do not relabel this as their independent live access.",
        },
        {
            "url": "https://www.weblio.jp/content/%E7%9B%A3%E7%8D%84?edc=SGKDJ",
            "actualHeading": "Digital Daijisen: かん‐ごく【監獄】; reading かんごく",
            "observation": "The actual entry describes a confinement institution and records replacement of the legal umbrella name by 刑事施設 after reform/repeal of the earlier prison law. This supports a legal-terminology note, not a universal archaic label, frequency ranking or replacement by the narrower 刑務所.",
            "access": "Actual entry freshly read by the author; paraphrase only, no full dictionary definition copied.",
        },
    ],
    "dictionaryChecks": [
        "JMdict 1240530 senses 8/10 prefer 玉/珠 for abacus beads and jewels/pearls; especially notes are not universal spelling prohibitions.",
        "JMdict 1588760 sense 1 especially associates 獲る with catching game; sense 4 restricts the possibility auxiliary to 得る.",
        "JMdict 2854609 attests exact 獲る/とる; explicit audit inventory reproduces its incorrect fallback draw.",
        "JMdict 1363810 and 1328790 attest 真珠/しんじゅ and 珠算/しゅざん; no formation mechanism is inferred.",
        "The original complete packet includes 猟師 family 1554450 among primary entries; a reviewer's unread-family limitation is not an extraction absence.",
    ],
}
(root / name).write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
external_path.write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "selectedRows": selected, "offeredKeys": keys, "reciprocalPairs": 41,
    "changedExistingArticles": len(reused), "newKanji": 10, "newWords": 15,
    "status": ledger["status"],
}))
