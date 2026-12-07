"""Consolidate the adjudicated B208 correction, retaining prior evidence unchanged."""
from pathlib import Path
import copy
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

import yaml

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
INITIAL = "fa197b9370bb546a22e550997e9005304c63e038"
OUT = F / "b208-draft-v5"
D = ROOT / "docs" / "n1-sources"
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def git(*args):
    return subprocess.check_output(["git", "--no-pager", "-c", "core.longpaths=true", *args])


def blob(revision, name):
    return git("show", revision + ":" + name).replace(b"\r\n", b"\n")


def installed(name):
    return ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")


assert not OUT.exists()
assert git("rev-parse", "HEAD").decode().strip() == INITIAL
changed = sorted(git("diff", "--name-only", "-z").decode().strip("\0").split("\0"))
expected = sorted(
    [f"kanji/{c}.md" for c in "巴巽庄弘彦彬"] +
    [f"words/{w}.md" for w in ("巽位", "庄屋", "俊彦", "俊足", "広報", "文質彬彬")]
)
assert changed == expected, changed
for name in expected:
    old = yaml.safe_load(blob(INITIAL, name).decode().split("---", 2)[1])
    new = yaml.safe_load(installed(name).decode().split("---", 2)[1])
    allowed = {"quiz_exclusions"} if name.startswith("kanji/") else {
        "words/巽位.md": {"title"},
        "words/庄屋.md": {"title"},
        "words/広報.md": {"title", "quiz_exclusions"},
        "words/俊彦.md": {"title", "tags", "typing_hint", "typing_alternatives"},
        "words/文質彬彬.md": set(),
        "words/俊足.md": set(),
    }[name]
    assert {k for k in old.keys() | new.keys() if old.get(k) != new.get(k)} <= allowed, name

# Verify what the narrow reviewer actually received through its completed shell read.
receipt_path = F / "b208-review-runs" / "consistency" / "adjudication" / "receipt.json"
receipt = json.loads(receipt_path.read_bytes())
events_path = Path.home() / ".copilot" / "session-state" / receipt["sessionId"] / "events.jsonl"
with events_path.open("rb") as stream:
    prefix = stream.read(receipt["cumulativeEventPrefixBytes"])
assert sha(prefix) == receipt["cumulativeEventPrefixSha256"]
events = [json.loads(line) for line in prefix[receipt["priorEventPrefixBytes"]:].splitlines()]
start, = [e for e in events if e["type"] == "tool.execution_start"
          and e["data"]["toolName"].endswith("powershell")]
finish, = [e for e in events if e["type"] == "tool.execution_complete"
           and e["data"]["toolCallId"] == start["data"]["toolCallId"]]
assert finish["data"]["success"]
output = finish["data"]["result"]["content"]
assert "<shellId: 30 completed with exit code 0>" in output
reads = []
for name in ("receipt.json", "1250620.xml", "1340940.xml", "1593040.xml", "1882280.xml"):
    raw = (F / "b208-review-dictionary" / name).read_bytes()
    lines = raw.decode().splitlines()
    full = "=== " + name + " " + sha(raw).upper() + "\n" + "\n".join(lines) + "\n"
    assert output.count(full) == 1, name
    reads.append({"file": name, "sha256": sha(raw), "linesReturnedAndMatched": len(lines)})
save(F / "b208-c2-adjudication-read-audit.json", {
    "receiptSha256": sha(receipt_path.read_bytes()),
    "eventSegmentSha256": receipt["eventSha256"],
    "toolCallId": start["data"]["toolCallId"], "outputSha256": sha(output.encode()),
    "reads": reads, "scope": "Four complete families and extraction receipt; not a reread of the initial common sample.",
    "limits": "Read extent and hash verification are execution evidence, not proof of comprehension.",
})

selection_path = D / "batch-208-lexical-selection.json"
xml_path = D / "batch-208-jmdict.xml"
selection = json.loads(selection_path.read_bytes())
old_selection = copy.deepcopy(selection)
old_xml = xml_path.read_bytes().replace(b"\r\n", b"\n")
assert sha(old_xml) == selection["xmlSha256"] == "f3a72e1cd42143845dec709b71c9d021915b628daec5e4f41683c44d629e4c99"
chunks = {}
for raw in re.findall(rb"<entry>\n.*?</entry>\n", old_xml, re.S):
    eid = ET.fromstring(raw).findtext("ent_seq")
    assert eid not in chunks and sha(raw) == selection["entrySha256"][eid]
    chunks[eid] = raw
assert len(chunks) == 144 and sorted(chunks) == selection["entryIds"]
packet = F / "b208-review-dictionary"
packet_receipt = json.loads((packet / "receipt.json").read_bytes())
assert packet_receipt["gzipSha256"] == selection["sourceGzipSha256"]
added = []
for eid, record in packet_receipt["entries"].items():
    raw = (packet / (eid + ".xml")).read_bytes()
    assert sha(raw) == record["sha256"] and len(raw) == record["bytes"]
    assert ET.fromstring(raw).findtext("ent_seq") == eid
    if eid in chunks:
        assert raw == chunks[eid]
    else:
        chunks[eid] = raw
        added.append(eid)
assert sorted(added) == ["1250620", "1372410", "1482000", "2848938"]
new_xml = b'<?xml version="1.0" encoding="utf-8"?>\n<JMdict>\n' + b"".join(
    chunks[eid] for eid in sorted(chunks)) + b"</JMdict>\n"
assert len(ET.fromstring(new_xml)) == 148
selection["entryIds"] = sorted(chunks)
selection["xmlSha256"] = sha(new_xml)
selection["entrySha256"] = {eid: sha(chunks[eid]) for eid in sorted(chunks)}
selection["membership"]["captures"]["b208-review-dictionary"] = 12
selection["membership"]["distinctUnion"] = 148
selection["inspection"] += (
    " Review correction adds four complete families (1250620 掲示, 1372410 and 2848938 粋, "
    "1482000 頒布) from the twelve-family, full-pin-verified review capture; all 144 earlier "
    "family bytes and their original capture records are preserved. New families were read "
    "in full, not inferred from spelling lists."
)

ledger_path = D / "batch-208-progress.json"
ledger = json.loads(ledger_path.read_bytes())
assert ledger["baseCommit"] == BASE and not ledger["reviewClosed"] and not ledger["published"]
assert ledger["draftOnlyAccounting"]["reusedWords"] == 0
ledger["status"] = "local-review-correction-awaiting-confirmation"
ledger["draftOnlyAccounting"]["changedRetainedWordArticles"] = 1
name = "words/俊足.md"
before, after = blob(BASE, name), installed(name)
assert before == blob(INITIAL, name)
assert not any(row["article"] == name for row in ledger["changedReusedPassages"])
ledger["changedReusedPassages"].append({
    "article": name, "before": before.decode(), "after": after.decode(),
    "reason": "Explain only the new one-way gifted-person Type acceptance for 俊彦 and add its source ID. Preserve 俊足's runner title, metadata, identity, existing senses and all quiz behavior.",
    "baseGitSha256": sha(before), "draftNormalizedSha256": sha(after),
})
for inventory, key, additions, total in (
    ("kanjiQuizAudit", "kanji", {"彬": "粋", "庄": "館", "弘": "布"}, 65),
    ("wordQuizAudit", "word", {"広報": "掲示"}, 25),
):
    for target, other in additions.items():
        row, = [r for r in ledger[inventory]["directExclusions"] if r[key] == target]
        assert other not in row["exclude"]
        row["exclude"].append(other)
    pairs = {tuple(sorted((r[key], other))) for r in ledger[inventory]["directExclusions"]
             for other in r["exclude"]}
    assert len(pairs) == total
    ledger[inventory]["scope"] = (
        f"{total} literal direct pairs, including the adjudicated initial-review additions. "
        "No transitive clique or unrestricted synonymy claim. Native post-correction witnesses are recorded separately."
    )
ledger["wordQuizAudit"]["typingAlternatives"] = [{
    "word": "俊彦", "alternatives": ["俊足"],
    "scope": "One-way acceptance of 俊足's spelling-restricted gifted-person sense for the meaning-only clue. Neither reverse acceptance for the runner clue nor 駿足 acceptance is declared. Alternative kana is partial, not a full written answer.",
}]
ledger["sources"]["dictionaryChecks"] = {
    k: copy.deepcopy(v) for k, v in selection.items() if k not in ("schemaVersion", "batch")
}
assert ledger["sources"]["readingSafetyAdditions"]["弘"] == []
ledger["sources"]["readingSafetyAdditions"]["弘"] = ["ひろめる"]
ledger["sources"]["readingSafetyQualifications"] = (
    "Supplemental dictionary recognition does not change frozen metadata or create selected keys. "
    "The v3 native reading witness explicitly protects パ, ゆずる, いなか, むらざと and ひろめる "
    "alongside the eighteen frozen readings; its finite pools and exact corpus bindings are recorded separately."
)
sources = json.loads((F / "b208-writer-source-recheck.json").read_bytes())
adjudication = json.loads((F / "b208-c2-adjudication.json").read_bytes())
fixes = [
    ("C1-F1", ["kanji/彬.md", "words/文質彬彬.md"], "Add the sourced refinement/simplicity interpretation and remove the exclusive outward/inner claim."),
    ("C2-F1", ["words/巽位.md"], "Make the traditional on-reading compound explicit in the visible title; define on readings in the body."),
    ("C2-F2", ["words/庄屋.md"], "Expose the especially-Kansai qualification in the visible title, without claiming a universal regional rule."),
    ("C2-F3", ["kanji/彬.md"], "Add only the direct 粋 meaning guard."),
    ("C2-F4", ["kanji/庄.md"], "Add only the direct 館 meaning guard."),
    ("C2-F5", ["kanji/弘.md"], "Add only the direct 布 meaning guard."),
    ("C2-F6", ["words/俊彦.md", "words/俊足.md"], "Use the meaning-only prompt and tags; remove the 彦 cue; declare and explain the one-way 俊足 Type alternative, not a reverse or 駿足 equivalence."),
    ("C2-F7", ["words/広報.md"], "Narrow the prompt to public-relations work, preserve the bulletin branch, add the linked 掲示 distinction and only its direct choice guard; retain the 弘報 spelling cue."),
    ("C3-F1", ["kanji/巴.md"], "Correct 包's closed 巳-like interior while retaining 己 beside 走 for 起."),
    ("C3-F2", ["kanji/巽.md"], "Replace quiz-author jargon with learner-facing glosses and preserve the non-interchangeability qualification."),
    ("C3-F3", ["kanji/彦.md", "words/文質彬彬.md"], "Replace undefined Nikkoku shorthand with the cited dictionary name."),
]
reports = {}
for facet in ("correctness", "consistency", "comprehensibility"):
    folder = F / "b208-review-runs" / facet / "initial"
    r = json.loads((folder / "receipt.json").read_bytes())
    assert r["singleVerifiedFamily"] and not r["overlappingCalls"] and r["maxCallsPerResponse"] == 1
    reports[facet] = {
        "receiptSha256": sha((folder / "receipt.json").read_bytes()),
        "responseModels": r["observedResponseModels"], "usageModels": r["observedUsageModels"],
        "reportSha256": {p.name: sha(p.read_bytes()) for p in sorted(folder.glob("report-*.md"))},
    }
correction = {
    "fromCommit": INITIAL, "fromContentVersion": "8d4d521d814c8152",
    "state": "Implemented; validation and original-reviewer confirmation pending. No review or publication closure.",
    "initialReports": reports,
    "adjudicationReceiptSha256": sha(receipt_path.read_bytes()),
    "sourceRecheckSha256": sha((F / "b208-writer-source-recheck.json").read_bytes()),
    "writerSourceObservations": sources["observations"],
    "adjudicationPublisherObservations": adjudication["freshPublisherObservations"],
    "findings": [{"id": key, "articles": names, "change": change,
                  "disposition": "partially resolved", "remaining": "Confirm the actual revised snapshot."}
                 for key, names, change in fixes],
    "supplementalEvidenceCorrection": {
        "character": "弘", "recognizedReading": "ひろめる",
        "scope": "Contributor evidence only; frozen metadata and selected keys stay unchanged.",
    },
    "dictionaryConsolidation": {
        "priorXmlSha256": sha(old_xml), "priorMembership": old_selection["membership"],
        "reviewReceiptSha256": sha((packet / "receipt.json").read_bytes()),
        "reviewCaptureFamilies": 12, "addedFamilies": sorted(added), "priorFamiliesPreserved": 144,
        "currentFamilies": 148, "xmlSha256": sha(new_xml),
        "sourceXmlSha256": packet_receipt["xmlSha256"],
    },
    "changedArticles": expected, "learnerArticleScope": 20,
    "supportAccounting": "Six new support words; zero reused support words. The separately changed retained comparison word 俊足 is not a new support mapping.",
    "limits": [
        "Initial reports and author scores remain unchanged, including withdrawn or unresolved language.",
        "Fresh writer publisher reads remain carried evidence for reviewers unless independently fetched.",
        "No claim of native-phone, Android-reader, exhaustive Type uniqueness, or full-app acceptance.",
    ],
}
ledger["sources"]["reviewCorrection"] = correction
ledger["limits"][0] = "Three blind initial reviews completed; corrected teaching still awaits original-reviewer confirmation and publication. Draft accounting is not delivered progress."
ledger["limits"][3] = "Native kanji witnesses protect the eighteen frozen readings and five named supplemental keys in finite recorded pools; none adds a selected key."
ledger["limits"][4] = "Initial five-hint trials left grades unchanged. The reviewed correction removes the 俊彦 cue and introduces only its one-way 俊足 Type acceptance; exact and kana grading must be checked on the corrected revision."
OUT.mkdir()
save(OUT / "review-correction.json", correction)
xml_path.write_bytes(new_xml)
save(selection_path, selection)
save(ledger_path, ledger)
commands = {}
for label, script in (("validate", "validate.py"), ("manifest", "build_manifest.py")):
    command = [sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / script)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=600)
    output = result.stdout + result.stderr
    (OUT / (label + ".txt")).write_bytes(output)
    commands[label] = {"command": command, "exitCode": result.returncode, "sha256": sha(output)}
    print(output.decode(), end="", flush=True)
    save(OUT / "canonical.json", commands)
    assert result.returncode == 0, label
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
runtime = sorted(p for p in git("diff", "--name-only", "-z", BASE).decode().strip("\0").split("\0")
                 if p.startswith(("kanji/", "words/", "strokes/")))
assert len(runtime) == 26
for name in runtime:
    raw = installed(name)
    assert sha(raw) == manifest["files"][name], name
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
(OUT / "manifest.json").write_bytes(manifest_raw)
(OUT / "review-correction.diff").write_bytes(git("diff", INITIAL, "--", "kanji", "words"))
save(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                                  "lines": len(p.read_bytes().splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
print(json.dumps({"contentVersion": manifest["contentVersion"], "runtimePaths": len(runtime),
                  "changedArticles": len(expected), "dictionaryFamilies": len(chunks),
                  "manifestSha256": sha(manifest_raw)}, ensure_ascii=False))
