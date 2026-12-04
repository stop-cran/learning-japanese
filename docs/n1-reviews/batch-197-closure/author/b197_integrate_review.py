"""Integrate the bounded review delta only after all initial reviews stop."""
import difflib
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

root, files = Path.cwd(), Path(__file__).parent
snapshot = "76d44067bd16201e0c3f82b95dd9c040790925aa"
assert subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() == snapshot
assert not subprocess.check_output(["git", "status", "--porcelain"])
out = files / "b197-review-integration.json"
assert not out.exists(), out
articles = [
    "kanji/酷.md", "kanji/醸.md", "kanji/采.md", "kanji/鋳.md", "kanji/鋼.md",
    "kanji/錠.md", "kanji/錦.md", "kanji/錬.md", "kanji/錯.md",
    "words/感銘.md", "words/精錬.md", "words/醸造.md", "words/醸し出す.md", "words/錯誤.md",
]
drafts = files / "b197-review-drafts"
assert {p.name for p in drafts.glob("*.md")} == {Path(p).name for p in articles}
sha = lambda b: hashlib.sha256(b).hexdigest()
jbytes = lambda data: (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
planned, records, diff = {}, [], []
for article in articles:
    old = subprocess.check_output(["git", "show", f"{snapshot}:{article}"])
    assert (root / article).read_bytes().replace(b"\r\n", b"\n") == old
    raw = (drafts / Path(article).name).read_bytes()
    new = raw.replace(b"\r\n", b"\n")
    old_fm, new_fm = [yaml.safe_load(b.decode().split("---", 2)[1]) for b in (old, new)]
    changes = {key for key in old_fm.keys() | new_fm.keys() if old_fm.get(key) != new_fm.get(key)}
    assert changes <= {"quiz_exclusions"}, (article, changes)
    assert old != new
    planned[article] = new
    records.append({"article": article, "beforeSha256": sha(old), "draftSha256": sha(raw),
                    "afterSha256": sha(new), "normalizedCRLFCount": raw.count(b"\r\n"),
                    "changedHeaderFields": sorted(changes)})
    diff.extend(difflib.unified_diff(old.decode().splitlines(True), new.decode().splitlines(True),
                                    fromfile="a/" + article, tofile="b/" + article))

source_dir = root / "docs" / "n1-sources"
progress = json.loads((source_dir / "batch-197-progress.json").read_bytes())
old_counts, new_counts = {}, {}
for key, field, folder in [
    ("kanjiQuizAudit", "kanji", "kanji"), ("wordQuizAudit", "word", "words"),
]:
    rows = progress[key]["directExclusions"]
    before_pairs = {tuple(sorted([row[field], other])) for row in rows for other in row["exclude"]}
    for row in rows:
        article = f"{folder}/{row[field]}.md"
        blob = planned.get(article, (root / article).read_bytes())
        row["exclude"] = yaml.safe_load(blob.decode().split("---", 2)[1]).get("quiz_exclusions", [])
    after_pairs = {tuple(sorted([row[field], other])) for row in rows for other in row["exclude"]}
    expected = ([("酷", "残"), ("醸", "致"), ("鋼", "刀"), ("鋼", "剣"), ("錯", "非")]
                if field == "kanji" else
                [("感銘", "感ずる"), ("醸造", "製造"), ("醸造", "生産"), ("醸し出す", "生じる")])
    assert after_pairs - before_pairs == {tuple(sorted(pair)) for pair in expected}
    assert not before_pairs - after_pairs
    old_counts[field], new_counts[field] = len(before_pairs), len(after_pairs)

findings = [
    {"facet": "correctness", "id": "F1", "severity": "minor",
     "articles": ["words/錯誤.md"],
     "change": "Use the Daijisen-attested 錯誤を犯す collocation in an original general-error example; narrow the legal boundary. The original sentence was not proven categorically wrong."},
    {"facet": "consistency", "id": "F1", "severity": "medium", "pairs": [["酷", "残"]],
     "evidence": "Daijisen's 残 character sense 3 and the edited body establish cruelty; old-target partial pool reproduces the alternate answer."},
    {"facet": "consistency", "id": "F2", "severity": "medium", "pairs": [["醸", "致"]],
     "evidence": "Both displayed labels explicitly include bring about; complete articles support both causative uses."},
    {"facet": "consistency", "id": "F3", "severity": "medium", "wordPairs": [["感銘", "感ずる"]],
     "evidence": "Complete 感ずる article and pinned family 1609650 sense 2 confirm being emotionally moved/impressed."},
    {"facet": "consistency", "id": "F4", "severity": "medium", "pairs": [["鋼", "刀"], ["鋼", "剣"]],
     "evidence": "Pinned 1282680 sense 2 includes sword as well as sword steel, without a sense-local spelling/reading restriction. Forward bare-鋼 ambiguity; not a claim that steel defines sword targets."},
    {"facet": "consistency", "id": "F5", "severity": "medium", "pairs": [["錯", "非"]],
     "evidence": "The two complete articles explicitly teach mistaken/wrong senses. Existing unrelated edges cannot protect this pair."},
    {"facet": "consistency", "id": "F6", "severity": "medium", "wordPairs": [["醸造", "製造"], ["醸造", "生産"]],
     "evidence": "Brewing is a production method for food/drink; the complete manufacturing and production articles and families 1380690/1378990 support broader labels. Forward ambiguity, not interchangeability or a manufacturing clique."},
    {"facet": "consistency", "id": "F7", "severity": "medium", "wordPairs": [["醸し出す", "生じる"]],
     "evidence": "生じる has the same displayed label as already-guarded 生ずる; complete family 1378650 sense 1 confirms transitive produce/cause."},
    {"facet": "comprehensibility", "id": "F1", "severity": "minor",
     "articles": ["kanji/采.md", "kanji/錦.md"], "change": "Point to the Readings table above, not below."},
    {"facet": "comprehensibility", "id": "F2", "severity": "minor",
     "articles": ["kanji/采.md", "kanji/鋳.md", "kanji/錠.md", "kanji/錦.md", "kanji/錬.md", "kanji/錯.md"],
     "change": "Replace pipeline jargon with recognition/practice explanations, without inferring rarity from absent priority tags."},
    {"facet": "comprehensibility", "id": "F3", "severity": "minor",
     "articles": ["words/精錬.md"], "change": "Supply せいれん for 製錬 and 精煉 and clarify the dictionary-grouping explanation."},
    {"facet": "comprehensibility", "id": "F4", "severity": "minor",
     "articles": ["kanji/錠.md"], "change": "Identify 字通 as Jitsū."},
]
for finding in findings:
    finding["status"] = "corrected-awaiting-original-reviewer-confirmation"
review = {
    "initialSnapshot": snapshot, "status": "corrected local draft; confirmation pending",
    "findings": findings,
    "initialReviews": {
        "correctness": {"actualModel": "claude-opus-5.5", "responses": 61,
                        "limits": "Original batched/overlapping reads remain disclosed; serial rereads recovered gaps."},
        "consistency": {"actualModel": "gpt-6.2-sol", "responses": 153,
                        "scope": "141/141 declared counterpart bodies, 119/119 original families, 22/22 dispositions; three preserved reports, serial throughout."},
        "comprehensibility": {"actualModel": "gemini-4-neon", "responses": 50,
                             "scope": "All 26 new and 15 reused articles; supplied desktop/mobile images for ten new kanji and 施, three right-scrolled tables; serial throughout."},
    },
    "directPairsBefore": old_counts, "directPairsAfter": new_counts,
    "regressions": {
        "firstFiveFindings": "18 reduced-pool cases / 576 pair co-presences before, zero after; 352 full-pool draws retain three wrong choices.",
        "lastTwoFindings": "Nine reduced-pool cases / 288 pair co-presences before, zero after; 160 full-pool draws retain three wrong choices.",
        "qualification": "unsafeDraws in raw receipts is a pair-co-presence predicate, not a linguistic claim in every direction. Reverse/wrong-choice controls test the conservative symmetric guard. The 21 reverse full-pool 製造 co-presences are not proof that brewing defines all manufacturing.",
    },
    "readingObservations": {
        "status": "current-complete-content caller reachability resolved; custom/incomplete-pool limitation retained",
        "androidCommit": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
        "evidence": "Current word callers use the full offered stack, retaining 鉄鋼 with 鋼 in All. Kanji padding is disabled for All and every JLPT stack; Starter borrowing retains 銀/白/古, filling all 錯 slots. The reduced four-card witnesses still reproduce, but are not these supported complete pools.",
        "limits": "Source trace and retained selector models, not fresh native/device execution. No guarantee for custom or incomplete imports, changed callers or future content.",
    },
    "optional": "Inline kana on 鋳造 comparison links and the ひどい link span are nonblocking polish, not included. Native Android/device rendering and touch-scroll discovery remain unverified.",
}
progress["reviewCorrections"] = review
progress["wordQuizAudit"]["evidence"] = (
    "Complete applicable dictionary families and comparison bodies; original blind reports preserved. "
    "Nine new direct review guards are modeled before/after, including five kanji and four word pairs. "
    "Guards are symmetric safety controls, not transitive cliques or universal synonyms. Final confirmation pending."
)
planned["docs/n1-sources/batch-197-progress.json"] = jbytes(progress)

selection = json.loads((source_dir / "batch-197-jmdict-selection.json").read_bytes())
xml = (source_dir / "batch-197-jmdict.xml").read_text("utf-8")
original_entries = {e.findtext("ent_seq"): ET.tostring(e) for e in ET.fromstring(xml)}
assert len(original_entries) == 119
extras = {"1378650": "生じる", "1609650": "感ずる"}
for entry_id, word in extras.items():
    extra_text = (files / f"b197-extra-family-{entry_id}.xml").read_text("utf-8")
    entry = ET.fromstring(extra_text)
    assert entry.findtext("ent_seq") == entry_id
    assert word in [e.text for e in entry.findall("k_ele/keb")]
    assert entry_id not in selection["entryIds"]
    following = next((i for i in sorted(selection["entryIds"]) if i > entry_id), None)
    marker = f"  <entry>\n    <ent_seq>{following}</ent_seq>" if following else "</JMdict>"
    assert xml.count(marker) == 1
    xml = xml.replace(marker, extra_text + marker, 1)
    selection["entryIds"].append(entry_id)
    selection["requestedForms"][word] = [entry_id]
selection["entryIds"].sort()
selection["inspection"]["completeFamiliesRead"] = len(selection["entryIds"])
selection["inspection"]["reviewFollowupCompleteFamiliesRead"] = sorted(extras)
selection["inspection"]["reviewFollowupMethod"] = (
    "Both complete entries extracted from the hash-verified 2026-12-01 pin and read in full. "
    "生じる sense 1 is transitive produce/cause; 感ずる sense 2 is emotional being moved/impressed. "
    "These two families supplement, not retroactively enlarge, the 119-family initial review."
)
selection["limits"] = "Source-backed corrected candidate; original-reviewer confirmation pending."
after_entries = {e.findtext("ent_seq"): ET.tostring(e) for e in ET.fromstring(xml)}
assert len(after_entries) == 121
assert all(after_entries[key] == value for key, value in original_entries.items())
planned["docs/n1-sources/batch-197-jmdict-selection.json"] = jbytes(selection)
planned["docs/n1-sources/batch-197-jmdict.xml"] = xml.encode()
external = json.loads((source_dir / "batch-197-external-evidence.json").read_bytes())
external["reviewCorrections"] = {
    "initialSnapshot": snapshot,
    "correctnessEvidence": json.loads((files / "b197-review-source-sakugo.json").read_bytes())["sources"],
    "qualification": "Short cited collocation and paraphrased sense boundaries only; no full copyrighted entry reproduced. The draft's surrounding example is original, not a corpus quotation.",
    "record": "batch-197-progress.json reviewCorrections",
}
external["limits"] = [s.replace("from Jitsu", "from 字通 (Jitsū)") for s in external["limits"]]
planned["docs/n1-sources/batch-197-external-evidence.json"] = jbytes(external)

for article, blob in planned.items():
    (root / article).write_bytes(blob)
out.write_bytes(jbytes({
    "initialSnapshot": snapshot, "articles": records,
    "changedSourceFiles": [p for p in planned if p.startswith("docs/")],
    "directPairsBefore": old_counts, "directPairsAfter": new_counts,
    "dictionaryFamilies": 121, "unchangedOriginalFamilies": 119,
    "status": "Integrated local corrections; validation, manifest and independent confirmation pending",
}))
(files / "b197-review-integration.diff").write_text("".join(diff), "utf-8", newline="\n")
print(json.dumps({"articles": len(records), "sourceFiles": 4, "families": 121,
                  "directPairsBefore": old_counts, "directPairsAfter": new_counts,
                  "normalizationOnly": [r["article"] for r in records if r["normalizedCRLFCount"]]},
                 ensure_ascii=False))
