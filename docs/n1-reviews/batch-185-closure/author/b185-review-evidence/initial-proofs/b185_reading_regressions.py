"""Reproduce B185's captured reading exposures against named current pools."""
import hashlib
import json
import random
import subprocess
import zipfile
from pathlib import Path

import n1lib
import reading_exposure as exposure
import reading_options as ro

root = Path.cwd()
files = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
dirty = bool(subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip())
manifest_bytes = (root / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
native_hashes = {
    "Words.kt": "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311",
    "QuizBuilder.kt": "c3208d21958b053becfbb90fef78877f2ad67caf87b97924ee4f633c0e4c91ee",
    "KanjiReadings.kt": "0632fcbb014d8644fcf1ab8fe0bd7b22d89df70a4b6e3c4d0838b129f76e4d74",
}
for name, digest in native_hashes.items():
    assert hashlib.sha256((files / ("b185-native-" + name)).read_bytes()).hexdigest() == digest
for name, digest in manifest["files"].items():
    if name.startswith("kanji/") and name.endswith(".md"):
        data = (root / name).read_bytes().replace(b"\r\n", b"\n")
        assert hashlib.sha256(data).hexdigest() == digest, name
kc, _ = n1lib.load_cards()
archive = files / "b185-author-draft-before-reading-corrections.zip"
cases = {
    "窮": ("ぐう", ["空", "窓", "窯"], ["安", "学", "力"]),
    "竜": ("りん", ["滝", "童", "立"], ["電", "車", "日"]),
    "簿": ("ほ", ["薄", "博", "符"], ["時", "海", "新"]),
    "粘": ("でん", ["米", "粒", "粉"], ["来", "古", "店"]),
}
rows, bindings = [], {}
with zipfile.ZipFile(archive) as z:
    for ch, (probe, old_choices, new_choices) in cases.items():
        initial_bytes = z.read("kanji/" + ch + ".md")
        initial = n1lib.parse(initial_bytes.decode("utf-8").replace("\r\n", "\n"))[0]
        final = kc[ch][0]
        assert initial["distractors"] == old_choices, (ch, initial["distractors"])
        assert final["distractors"] == new_choices, (ch, final["distractors"])
        for field in ("onyomi", "kunyomi", "quizOnyomi", "quizKunyomi"):
            assert initial[field] == final[field], (ch, field)
        bindings[ch] = {
            "capturedTargetSha256": hashlib.sha256(initial_bytes).hexdigest(),
            "currentTargetManifestSha256": manifest["files"][f"kanji/{ch}.md"],
        }
        for state, header in (("capturedTarget", initial), ("correctedTarget", final)):
            cards = [exposure.PCard(c, header if c == ch else fm)
                     for c, (fm, _) in kc.items()]
            target = next(card for card in cards if card.kanji == ch)
            starter = [card for card in cards if "starter" in card.tags]
            small = exposure.starter_pool(starter, target)
            holders = [card for card in cards if card.kanji != ch
                       and probe in {key for _, key in card.usable("on")}]
            pools = exposure.pools_of(cards) + [("Starter plus target", small)]
            pools += [("Starter plus target plus " + card.kanji, small + [card])
                      for card in holders if card not in small]
            excluded = ro.excluded_keys(target)
            assert probe not in excluded
            for raw in target.quiz_readings("on"):
                correct = ro.key(raw)
                for label, pool in pools:
                    by_kanji = {card.kanji: card for card in pool}
                    result = exposure.reach(target, "on", correct, pool, excluded)
                    _, curated, _, tiers = ro.analyse(
                        target, "on", correct, pool, by_kanji, excluded)
                    approximation = curated | {key for _, keys in tiers for key in keys}
                    seen, hits = set(), []
                    for seed in range(100):
                        drawn = ro.question(target, "on", pool, by_kanji,
                                            random.Random(seed), correct, excluded)
                        assert len(drawn) == len(set(drawn)) == 3
                        assert set(drawn) <= result["reachable"]
                        seen.update(drawn)
                        if probe in drawn:
                            hits.append({"seed": seed, "wrongOptions": drawn})
                    rows.append({
                        "kanji": ch, "state": state, "pool": label, "correctKey": correct,
                        "probeKey": probe, "distractors": target.distractors,
                        "probeReachable": probe in result["reachable"],
                        "curatedDeficits": result["deficits"],
                        "reachable": sorted(result["reachable"]),
                        "legacyApproximationContainsProbe": probe in approximation,
                        "sampledWrongKeys": sorted(seen), "sampledProbeHits": hits[:3],
                        "sampledProbeHitCount": len(hits),
                    })
for ch in cases:
    initial_rows = [r for r in rows if r["kanji"] == ch and r["state"] == "capturedTarget"]
    assert any(r["probeReachable"] and r["sampledProbeHitCount"] for r in initial_rows), ch
corrected = [r for r in rows if r["state"] == "correctedTarget"]
assert not any(r["probeReachable"] or r["sampledProbeHitCount"] for r in corrected)
assert all(set(r["curatedDeficits"]) == {0} for r in corrected), corrected
record = {
    "snapshot": head, "uncommittedChangesIncluded": dirty,
    "contentVersion": manifest["contentVersion"],
    "manifestSha256": hashlib.sha256(manifest_bytes).hexdigest(),
    "capturedArchiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
    "nativeRevision": "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5",
    "nativeSourceSha256": native_hashes, "targetBindings": bindings, "checks": rows,
    "inventoryEvidence": "竜/リン, 簿/ホ and 粘/デン are actual Kanjipedia readings. 窮/グウ is only an attributed conservative Wiktionary-panel probe, not a promoted or independently established lexical reading.",
    "legacyDiagnosticReconciliation": "reading_options.analyse always budgets three fallback slots, even when curated choices fill them. The preserved raw report is a candidate superset, not reachability. Here every corrected curated outcome fills all three slots in every named pool, so the fallback cannot contribute its flagged keys.",
    "scope": "Two target-metadata states against the same current corpus, using captured original target bytes. No claim that the complete original corpus was rerun.",
    "limits": "Source-bound Python ports, not native execution. Every curated outcome and 100 samples per named pool/state; full, Starter and single-holder extensions only, not arbitrary future or missing-comparison pools. Safety does not establish linguistic teaching quality.",
}
output = files / f"b185-reading-regressions-{head[:12]}-{manifest['contentVersion']}.json"
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "checks": len(rows), "sampledDraws": 100 * len(rows), "correctedFailures": 0,
    "correctedLegacyOverApproximations": sum(r["legacyApproximationContainsProbe"] for r in corrected),
    "snapshot": head, "uncommittedChangesIncluded": dirty, "record": str(output),
}))
