"""Bounded reverse-choice checks for the ten new B210 kanji."""
import io
import json
import subprocess
import tarfile
from pathlib import Path

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
ledger = json.loads((root / "docs/n1-sources/batch-210-progress.json").read_bytes())
new = set(ledger["membership"])
kc, _ = n1lib.load_cards()
cards = [exposure.PCard(ch, fm) for ch, (fm, _) in kc.items()]
by_id = {card.kanji: card for card in cards}
current_baseline = [card for card in cards if card.kanji not in new]
base_data = subprocess.check_output(["git", "-c", "core.longpaths=true", "archive", ledger["baseCommit"], "kanji"])
baseline = []
with tarfile.open(fileobj=io.BytesIO(base_data)) as archive:
    for member in archive:
        if member.isfile() and member.name.endswith(".md"):
            metadata, _ = n1lib.parse(archive.extractfile(member).read().decode("utf-8").replace("\r\n", "\n"))
            baseline.append(exposure.PCard(metadata["kanji"], metadata))
baseline_by_id = {card.kanji: card for card in baseline}
assert set(baseline_by_id) == set(by_id) - new
starter = [card for card in baseline if "starter" in card.tags]
kd = n1lib.build_kanjidic_cache()["chars"]
jm = n1lib.build_jmdict_cache()


def excluded(a, b):
    return b in kc[a][0].get("quiz_exclusions", []) or a in kc[b][0].get("quiz_exclusions", [])


meaning = []
for target in current_baseline:
    chosen, used = [], {target.title}
    for candidate in target.distractors:
        if candidate not in by_id or candidate == target.kanji or len(chosen) == 3:
            continue
        if excluded(target.kanji, candidate) or any(excluded(c, candidate) for c in chosen):
            continue
        title = by_id[candidate].title
        if title not in used:
            chosen.append(candidate)
            used.add(title)
    if len(chosen) == 3:
        continue
    assert len(chosen) == 2, "This focused proof supports the observed single fallback slot only"
    candidates = []
    for candidate in cards:
        ch = candidate.kanji
        if ch == target.kanji or candidate.title in used or excluded(target.kanji, ch):
            continue
        if any(excluded(c, ch) for c in chosen):
            continue
        score = sum(tag in target.tags for tag in candidate.tags)
        candidates.append((score, ch))
    highest = max(score for score, _ in candidates)
    reachable = sorted(ch for score, ch in candidates if score == highest)
    meaning.append({"target": target.kanji, "title": target.title, "curated": chosen,
                    "fallbackScore": highest,
                    "fallbackOptions": [{"kanji": ch, "title": by_id[ch].title} for ch in reachable],
                    "newCardsReachable": sorted(new & set(reachable))})
    assert not new.intersection(reachable), "Review actual new reverse-meaning options"

offered = {kind: {key for card in cards if card.kanji in new for _, key in card.usable(kind)}
           for kind in ro.KINDS}
checks, problems, name_only = [], [], []
for target in current_baseline:
    attested = exposure.inventory(target, kd, jm, {})
    excluded_keys = ro.excluded_keys(target)
    for kind in ro.KINDS:
        relevant = set(attested) & offered[kind]
        if not relevant:
            continue
        for raw in target.quiz_readings(kind):
            answer = ro.key(raw)
            before = exposure.reach(baseline_by_id[target.kanji], kind, answer, baseline, excluded_keys)["reachable"]
            after = exposure.reach(target, kind, answer, cards, excluded_keys)["reachable"]
            for key in sorted(relevant):
                row = {"target": target.kanji, "prompt": raw, "kind": kind, "attestedKey": key,
                       "sources": attested[key], "beforeDrawable": key in before, "afterDrawable": key in after,
                       "newlyDrawable": key in after and key not in before}
                checks.append(row)
                if row["newlyDrawable"]:
                    (name_only if attested[key] == ["KANJIDIC2 name reading"] else problems).append(row)
            small = exposure.starter_pool(starter, target)
            old_target = baseline_by_id[target.kanji]
            old_small = exposure.starter_pool(starter, old_target)
            before_small = exposure.reach(old_target, kind, answer, old_small, excluded_keys)["reachable"]
            for holder in cards:
                if holder.kanji not in new:
                    continue
                keys = {key for _, key in holder.usable(kind)} & relevant
                if not keys:
                    continue
                after_small = exposure.reach(target, kind, answer, small + [holder], excluded_keys)["reachable"]
                for key in sorted(keys):
                    row = {"target": target.kanji, "prompt": raw, "kind": kind, "attestedKey": key,
                           "sources": attested[key], "pool": "Starter plus target plus one new holder",
                           "holder": holder.kanji, "beforeDrawable": key in before_small,
                           "afterDrawable": key in after_small,
                           "newlyDrawable": key in after_small and key not in before_small}
                    checks.append(row)
                    if row["newlyDrawable"]:
                        (name_only if attested[key] == ["KANJIDIC2 name reading"] else problems).append(row)
result = {"baseCommit": ledger["baseCommit"], "existingKanji": len(baseline), "newKanji": sorted(new),
          "meaningModel": "QuizBuilder.kt retained in batch-156-closure/packet/evidence/app-code; actual one-slot fallback ties.",
          "meaningFallbackPrompts": meaning, "reverseReadingChecks": checks,
          "newNonNameReadingCollisions": problems, "newNameOnlyReadingCollisions": name_only,
          "baselineMethod": "Exact accepted-base Git blobs, not corrected retained-card counterfactuals.",
          "limits": "Retained ports, not a live Android run. Reverse inventory uses available KANJIDIC2 and complete current JMdict single-kanji entries, not a fresh Kanjipedia search for every older card. Full pool plus bounded Starter borrowing; no claim about arbitrary pools or nanori correctness."}
(files / "b210-integrated-v3-bound-reverse-kanji.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"fallbackPrompts": len(meaning), "newMeaningOptions": sum(len(r["newCardsReachable"]) for r in meaning),
                  "reverseReadingChecks": len(checks), "newNonNameReadingCollisions": problems,
                  "newNameOnlyReadingCollisions": name_only}, ensure_ascii=False))
assert not problems, "New reverse reading collisions require reconciliation"
