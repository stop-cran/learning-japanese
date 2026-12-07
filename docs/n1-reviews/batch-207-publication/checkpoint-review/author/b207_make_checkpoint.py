"""Prepare a reviewable B207 checkpoint after both exact-commit deliveries verify."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_make_checkpoint.py").read_text("utf-8")
for before, after in (("B206", "B207"), ("b206", "b207"), ("batch-206", "batch-207")):
    source = source.replace(before, after)


def replace(before, after):
    global source
    assert before in source, before
    source = source.replace(before, after)


for before, after in (
    ('assert content == "cad8adf3728ef37f8e459b50d203329d1295f90f" and head != content',
     'assert head != content and git("rev-parse", content + "^") == ledger["integratedSnapshot"]'),
    ("b207-acceptance.json", "b207-acceptance-v2.json"),
    ('== 11323', '== 11339'),
    ('len(pushed) == len(set(pushed)) == 5', 'len(pushed) == len(set(pushed)) == 4'),
    ('"delivered": 1060, "n1Additions": 1054', '"delivered": 1065, "n1Additions": 1059'),
    ('"remaining": 168', '"remaining": 163'),
    ('== 1060', '== 1065'),
    ('== 168', '== 163'),
):
    replace(before, after)
start = source.index('body = f"""')
end = source.index('packet = F /', start)
source = source[:start] + '''type_record = load(ROOT / "docs/n1-reviews/zehi-type-cues/record.json")
type_delivery = load(ROOT / "docs/n1-reviews/zehi-type-cues/publication/provenance.json")
assert type_record["runtimePublished"] and type_delivery["sourceAccounting"]["newAdditions"] == 0
assert type_record["publication"]["commit"] == type_delivery["contentCommit"] == "6a6e6647b2c08814ec964887fafc7048a75f0d4a"
body = f"""### B207 published: 尭・峻・嵩・嶺・巌

**Added:** five kanji cards with stroke files, plus six support-word articles: 尭尭, 峻別, 嵩, 嵩む, 分水嶺 and 巌壁. Existing 岩 and 峰 supply further examples; retained changes preserve their identities and levels. All 17 frozen reading rows are accounted for: eight selected raw readings yield seven native practice keys, while nine rows remain explicitly source-only. Fourteen reciprocal support pairs are recorded.

**Progress: 1,065/1,228 frozen additions delivered; 163 name-use rows remain.** Delivered additions comprise 1,059 N1 placements and six preserved N2 placements. The four pre-existing source members and 妖 exception are separate. The overall N1 task is not finished.

**Delivery:** content/closure [`{content[:12]}`]({base_url}/commit/{content}) and durable receipt [`{head[:12]}`]({base_url}/commit/{head}); all four newly pushed commits are GitHub-verified as `stop-cran`. Both exact-SHA CI runs passed: [content]({deliveries[0]["ciUrl"]}) and [receipt]({deliveries[1]["ciUrl"]}). Each downloaded commit archive matches all 11,339 runtime hashes at contentVersion `{acceptance["contentVersion"]}`. Both runs also verified four indexed packages after upload and public download. These are point-in-time delivery checks, not guarantees of permanent ZIP-container bytes or release-asset immutability.

**Review:** blind correctness, consistency/quiz-safety and comprehensibility reviews used verified response/usage labels Claude Opus 5.5, GPT-6.2 Sol and Gemini 4 Neon. All three original reviewers confirmed the corrected articles serially. Two minor defects were resolved: the 巌壁 comparison now includes 岸壁's overlapping cliff/shoreline sense, and 嵩 no longer infers a grow-worse meaning from accumulating debt. Each assigned facet and scoped coverage is CLEAN within its bounded scope, not exhaustive certification. The 15 other articles carry their original verdicts under unchanged bytes, not fresh rereads; publisher-source and actual image-inspection limits remain explicit.

The [review closure]({base_url}/blob/{content}/docs/n1-reviews/batch-207-closure/reconciliation.md) preserves original reports, corrections, optional items and evidence limits. Its 1,060-delivered/168-absent figures describe the pre-push accepted base. Current delivery is recorded in the [publication receipt]({base_url}/blob/{head}/docs/n1-reviews/batch-207-publication/provenance.json) and [ledger]({base_url}/blob/{head}/docs/n1-sources/batch-207-progress.json).

**Separate retained-word repair:** [ぜひ/ぜひとも Type cues]({base_url}/blob/b9228b49c381aa1ddbd9478e49e4d9996cbe5420/docs/n1-reviews/zehi-type-cues/publication/provenance.json) already shipped before B207. Both now request hiragana without changing accepted spellings, grading or article bodies. That repair adds no source rows.

**Limits:** legacy `reading_options` and N1 lint remain nonzero diagnostics, including an unchanged 分わ.け omission; they are not relabeled clean. Fresh targeted JVM witnesses bind to the corrected bytes, but word Reading still records 136 pre-existing 峰/ね exposures. Word selectors use extracted native source plus a compile stand-in, not a full app run. The real parser/grader's 18 Type cases retain their outcomes with or without the six B207 hints; this is not exhaustive prompt-uniqueness evidence. Earlier unit/reverse evidence is carried. Browser captures do not certify Android/phone rendering or fonts; [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147) remains open.

Next: remaining name-use batches and final reconciliation. The separately requested font additions follow N1 content completion; no next kanji batch has started.
"""
''' + source[end:]
start = source.index('    "04-gates.json": encode({')
end = source.index('    "05-ledger.json":', start)
source = source[:start] + '''    "04-gates.json": encode({
        "finalLocalAudit": load(F / "b207-closure-audit.txt"),
        "closureGateExits": load(F / "b207-closure-gates.json"),
        "canonicalValidation": (F / "b207-closure-validate.txt").read_text("utf-8"),
        "native": load(F / "b207-confirmation-f25e5cbbf4d6/native-results.json"),
        "legacyLint": {
            "exitCode": 1, "errors": 10, "warnings": 29,
            "scope": "Original legacy lint, not the separate exit0 single-article Ada readability invocation.",
        },
        "limits": "Fresh targeted executions used the corrected worktree bytes before the signed correction. Their source/manifest hashes bind the runs to that commit; they are not post-commit or whole-app executions. The original515-unit suite and reverse evidence remain carried.",
    }),
    "06-type-cues.json": encode({
        "record": type_record, "publication": type_delivery,
        "scope": "Separate already-published retained-word cue repair, not B207 additions.",
    }),
''' + source[end:]
replace("The closure's1055/173 figures describe the accepted base; current published counts are1060/168.",
        "The closure's1060/168 figures describe the accepted base; current published counts are1065/163.")
target = F / "b207-checkpoint-preparation-effective.py"
compile(source, str(target), "exec")
payload = source.encode("utf-8")
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
if sys.argv[1:] == ["--prepare"]:
    print("Prepared checkpoint helper SHA256 " + hashlib.sha256(payload).hexdigest())
    print("Preparation only; no checkpoint packet or GitHub mutation.")
else:
    assert not sys.argv[1:]
    exec(compile(source, str(target), "exec"))
