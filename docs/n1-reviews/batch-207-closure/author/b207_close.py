"""Adapt the established closure builder to B207's exact accepted evidence."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_close.py").read_text("utf-8")
for before, after in (("B206", "B207"), ("b206", "b207"), ("batch-206", "batch-207"),
                      ('"batch": 206', '"batch": 207')):
    source = source.replace(before, after)


def replace(before, after):
    global source
    assert before in source, before
    source = source.replace(before, after)


for before, after in (
    ("12d2748770667f2a39a975d090d441b1b11e4733", "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"),
    ("20e595c19eafc868c33585278e17019ec2756234", "b9228b49c381aa1ddbd9478e49e4d9996cbe5420"),
    ("27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e", "832e38bf973109d7bbac23b803214bafc272ffe8"),
    ("b53d172f397de43874395f39146358922d5bb5d0", "f25e5cbbf4d61761a391f33ba0ed352b0312e817"),
    ("426eef6f49fae0aafc96bca9f917b791cf03119d", "f25e5cbbf4d61761a391f33ba0ed352b0312e817"),
    ("b207-acceptance.json", "b207-acceptance-v2.json"),
    ("6f028c3c722256c3f9734bde194aea3ccd5549208691c438b6b98ae3872903fc",
     "e3ba2c00d688a4640a0d56b726c1d420446ae9347f9b8e51b49c4b06e2b386ff"),
    ('len(acceptance["articleVerdicts"]) == 12', 'len(acceptance["articleVerdicts"]) == 17'),
    ("6a780488f52bc7e8", "3a812523c47529f3"),
    ("len(runtime) == 17", "len(runtime) == 22"),
    ('statuses == {"A": 14, "M": 3}', 'statuses == {"A": 16, "M": 6}'),
    ("b1b9726b74360ed59088050795688966abb8642a8f45c5b39890b44172038bd5",
     "0cb45fd782efc10e50116b833461faef3c3db097885a8c5d95200289dee4423c"),
    ('plan["packetFiles"] == 295 and len(plan["files"]) == 581',
     'plan["packetFiles"] == 290 and len(plan["files"]) == 926'),
    ("excluded-generated-binaries.json", "excluded-payloads.json"),
    ("excludedGeneratedBinaries", "excludedGeneratedOrPublisherPayloads"),
    ('path.parent / f"{facet}-report-{number}.md"', 'path.parent / f"report-{number}.md"'),
    ("b207-author-custody.json", "b207-initial-custody.json"),
    ("len(delivered) == 1055 and len(remaining) == 173 and levels == {1: 1049, 2: 6}",
     "len(delivered) == 1060 and len(remaining) == 168 and levels == {1: 1054, 2: 6}"),
    ("batch-205-publication/provenance.json", "batch-206-publication/provenance.json"),
    ('"delivered": 1055, "n1Additions": 1049, "n2Placements": 6,',
     '"delivered": 1060, "n1Additions": 1054, "n2Placements": 6,'),
    ('"remaining": 173, "overallN1TaskComplete": False',
     '"remaining": 168, "overallN1TaskComplete": False'),
    ('"publishedPendingRecordsWithCards": 1055', '"publishedPendingRecordsWithCards": 1060'),
    ('"publishedN1Additions": 1049, "n2Placements": 6, "undelivered": 173',
     '"publishedN1Additions": 1054, "n2Placements": 6, "undelivered": 168'),
    ('"notStarted": 168', '"notStarted": 163'),
):
    replace(before, after)
replace(
    'for name in ("b207-initial-custody.json", "b207-corrected-custody.json", "b207-review-routing-final.json"):',
    '''for refs in acceptance["comparisonDeliverySupplements"]:
    add("reports/consistency-initial-comparison-delivery.json",
        F / refs["path"], refs["sha256"])
for name in ("b207-initial-custody.json", "b207-corrected-custody.json", "b207-review-routing-final.json"):''',
)
replace(
    '"Main remains the accepted base. The signed successor only fixes the ledger\'s retained Spring exact-edit record; all17 runtime paths and manifest equal the learner-reviewed snapshot. Selection remains the earlier actual selection base. Local archive/package verification is not public delivery."',
    '"Main remains the accepted selection/base commit. Reviewed and integrated snapshots are identical. The corrected candidate has22 changed runtime paths, with16 additions and six retained modifications. All runtime hashes and the manifest stay unchanged during closure. Local archive/package verification is not public delivery."',
)
start = source.index("lines = [")
end = source.index('artifacts["provenance.json"] = encode(')
source = source[:start] + '''lines = [
    "# B207 review closure", "",
    f"**Snapshot:** initial `{INITIAL}`; corrected learner/integrated `{REVIEWED}`; accepted selection/base `{BASE}`. No uncommitted learner edits are included.",
    "",
    "**Scope:** 尭・峻・嵩・嶺・巌, six new word articles, and retained deltas of 分・別・壁・水・岩・峰. All17 frozen reading rows have dispositions: eight selected raw rows and nine source-only rows, yielding seven native queued keys. Fourteen reciprocal pairs include the unchanged primary 岩/岩 and 峰/峰 pairs. Three blind facet reviewers received the same initial17-article sample and source access; scoped coverage was assessed separately.",
    "",
    "**Verdicts:** CLEAN within each assigned scope, not exhaustive certification. The two changed articles received confirmations from all three original reviewers;15 byte-identical articles carry their original scoped verdicts, not fresh rereads.",
    "",
    "| Article | Correctness | Consistency / quiz safety | Comprehensibility | Scoped coverage |",
    "|---|---|---|---|---|",
]
for row in acceptance["articleVerdicts"]:
    label = row["article"] + (" (retained delta)" if row["scope"].startswith("retained") else "")
    lines.append(f"| `{label}` | CLEAN | CLEAN | CLEAN | CLEAN |")
lines += ["", "| Facet | Actual response/usage model | Initial | Confirmation |",
          "|---|---|---|---|"]
for facet, counts in acceptance["responseCounts"].items():
    lines.append(f"| {facet} | {acceptance['actualResponseAndUsageModels'][facet]} | {counts['initial']} | {counts['confirmation']} |")
lines += [
    "",
    "Response and usage counts match:209 records across six serial active review segments, with one direct tool call per response and no overlapping calls or parallel wrappers. Requested, selected and exposed response/usage labels agree; no hidden provider identity is inferred. App idle observations establish handoffs, not physical exit of idle CLI processes.",
    "",
    "**Findings:**",
]
for finding in acceptance["findings"]:
    location = finding["article"] + ":" + str(finding.get("lines", finding.get("initialLines"))[0])
    lines.append(f"\\n- **{finding['id']} — {finding['severity']}, {finding['facet']}, {finding['disposition']}; `{location}`:** "
                 + finding["claim"] + " " + finding["change"] + " " + finding["evidence"]
                 + " " + finding["deduplication"] + " Confidence: " + finding["confidence"])
lines += ["", "**Review corrections (original reports preserved):**"]
for row in acceptance["reviewCorrections"]:
    lines.append(f"\\n- **{row['id']} — {row['disposition']}:** {row['evidence']}")
lines += ["", "**Writer diagnostics:**"]
for row in acceptance["writerDiagnostics"]:
    lines.append(f"\\n- **{row['id']} — {row['disposition']}:** {row['evidence']}")
lines += [
    "",
    "The correctness view-only receipts have separate exact-text shell-delivery supplements for both stages. Failed alias commands receive no read credit. All17 shared article texts were delivered completely. "
    + acceptance["comparisonDeliveryLimit"],
    "",
    "The initial777-file custody plan is preserved additively. Corrected drafts, fresh targeted runs, source rechecks and five fresh browser captures remain distinct from initial evidence. Ten saved report artifacts represent six review segments, not ten independent reviews.",
    "",
    "**Optional:**",
]
for row in acceptance["optionalDispositions"]:
    lines.append(f"\\n- **{row['source']}, {row['topic']} — {row['disposition']}:** {row['action']}")
lines += ["", "**Limits:**"]
for limit in acceptance["limits"]:
    lines.append("\\n- " + limit)
lines += [
    "",
    "**Accounting:**1,060/1,228 frozen additions delivered at the accepted base =1,054 N1 additions plus six preserved N2 placements;168 name-use rows absent. These five reviewed candidates are not yet delivered at closure. Publication receipts, not this document, advance those counts.",
    "",
    "Original reports, failed attempts, scoped corrections and source bindings remain inspectable. Hash equality establishes byte custody, not comprehension. Public delivery, browser rendering, native JVM witnesses and physical-device/font acceptance are distinct.",
    "",
]
artifacts["reconciliation.md"] = "\\n".join(lines).encode()
review_identity = (
    "Blind Claude correctness, GPT consistency/quiz safety and Gemini comprehensibility; "
    "verified exposed response/usage families across six serial review segments,209 matching "
    "records and all three original-reviewer confirmations. Two minor prose defects resolved. "
    "All17 shared article bodies delivered completely;15 unchanged verdicts retain initial scopes. "
    "Original lint failures,136 retained 峰/ね exposures, carried evidence and image-coverage "
    "corrections remain explicit. Bounded review, not exhaustive or device/font certification."
)
''' + source[end:]
assert "B206" not in source and "b206" not in source
assert "batch-206" in source and source.count("batch-206") == 1
assert "1055" not in source and "1049" not in source and "173" not in source
target = F / "b207-closure-effective.py"
compile(source, str(target), "exec")
payload = source.encode("utf-8")
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
exec(compile(source, str(target), "exec"))
