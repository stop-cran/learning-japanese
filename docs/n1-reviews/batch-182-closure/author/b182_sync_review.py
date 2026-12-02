"""Preserve original author evidence, then synchronize reviewed B182 corrections."""
import difflib
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
initial = json.loads((files / "b182-panel-state.json").read_bytes())["snapshot"]
folder = root / "docs/n1-sources"
ledger_path = folder / "batch-182-progress.json"
ledger = json.loads(ledger_path.read_bytes())
preserved = files / "b182-before-review-corrections"


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args])


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def preserve():
    assert git("rev-parse", "HEAD").decode().strip() == initial
    assert not git("status", "--porcelain").strip() and not preserved.exists()
    captured = {}
    paths = git("diff", "--name-only", ledger["baseCommit"], initial).decode().splitlines()
    assert len(paths) == 64
    payloads = [("runtime/" + name, git("show", initial + ":" + name)) for name in paths]
    for name in ("b182-local-proofs.json", "b182-reverse-kanji.json",
                 "b182-word-reading-proof.json", "b182-meaning-regressions.json",
                 "b182-kanji-meaning-proof.json", "b182-day-regression.json",
                 "b182-native-source.json", "b182-review-meaning-initial.json"):
        payloads.append(("proofs/" + name, (files / name).read_bytes()))
    for path in sorted((files / "b182-gates-corrected").iterdir()):
        if path.is_file():
            payloads.append(("gates/" + path.name, path.read_bytes()))
    for name, payload in payloads:
        target = preserved / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        captured[name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
    save(preserved / "binding.json", {"snapshot": initial, "files": captured})
    print(json.dumps({"preservedRuntimePaths": len(paths), "capturedFiles": len(captured)}))


def sync():
    assert preserved.exists() and "reviewCorrections" not in ledger["sources"]
    assert git("rev-parse", "HEAD").decode().strip() == initial
    reused = {row["article"] for row in ledger["changedReusedPassages"]}
    changed = git("diff", "--name-only", initial, "--", "kanji", "words").decode().splitlines()
    for name in sorted(reused & set(changed)):
        before = git("show", initial + ":" + name).decode("utf-8").replace("\r\n", "\n")
        after = (root / name).read_text("utf-8")
        old, new = before.split("\n\n"), after.split("\n\n")
        rebuilt = before
        for kind, a, b, c, d in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes():
            if kind == "equal":
                continue
            assert kind == "replace", (name, kind)
            source, replacement = "\n\n".join(old[a:b]), "\n\n".join(new[c:d])
            assert rebuilt.count(source) == 1
            ledger["changedReusedPassages"].append(
                {"article": name, "before": source, "after": replacement})
            rebuilt = rebuilt.replace(source, replacement, 1)
        assert rebuilt == after, name
    for row in ledger["wordQuizAudit"]["directExclusions"]:
        header = yaml.safe_load(
            (root / "words" / (row["word"] + ".md")).read_text("utf-8").split("---", 2)[1])
        row["exclude"] = header["quiz_exclusions"]
    selection_path = folder / "batch-182-jmdict-selection.json"
    selection = json.loads(selection_path.read_bytes())
    added = ET.fromstring((files / "b182-review-families.xml").read_bytes())
    assert len(selection["entryIds"]) == 155 and len(added) == 4
    ids = {e.findtext("ent_seq") for e in added}
    assert not ids & set(selection["entryIds"])
    selection["entryIds"] = sorted(set(selection["entryIds"]) | ids)
    for entry in added:
        for form in entry.findall("k_ele/keb"):
            selection["requestedForms"][form.text] = [entry.findtext("ent_seq")]
    selection["inspection"].update(completeFamiliesRead=159, reviewExpansionPartsFullyRead=1)
    selection["limits"] = (
        "All 159 complete pinned families inspected: six initial, three author-expansion and one "
        "four-family review-comparison part. Exact-query no-matches do not establish nonexistence.")
    sys.path.insert(0, str(root / "tools"))
    from extract_n1_jmdict import extract, pinned_hash
    payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                      pinned_hash("continuation-20261201"), selection["entryIds"])
    assert len(ET.fromstring(payload)) == 159
    (folder / "batch-182-jmdict.xml").write_bytes(payload)
    save(selection_path, selection)
    ledger["sources"]["dictionaryChecks"] = (
        "All 159 complete families read: six initial and three author-expansion parts, plus the "
        "four review-comparison families 1290590/1290600/1351030/1421790. Restrictions and sense-local "
        "flags checked; identities, levels and original source pins are preserved.")
    ledger["sources"]["reviewCorrections"] = {
        "initialSnapshot": initial,
        "state": "Author corrections; original-reviewer confirmations pending.",
        "changedArticles": changed,
        "meaning": "Direct 瑠璃/紺 and 疫病/天然痘 guards; 音痴's quiz label restricted to its primary musical sense. Suffix use remains qualified in prose. Category/example and broad-shade safeguards do not assert dictionary synonymy.",
        "navigation": "Link existing こぼす and 症状 at their substantive introductions.",
        "sourceAndExamples": "Correct the 免疫 comparison ID and add already inspected comparison citations. Replace the unverified 装甲 relative-clause illustration with its dictionary-supported suru infinitive, without declaring the original construction impossible.",
        "readingAndPolish": "Add the newly useful 然/ネン example; remove the new 愚 process sentence; combine 病's repeated metadata label; keep 音痴 cross-glosses scoped to music. Simplify 疎/痴/瑠/疾 source-only rows and explain their recognition-only purpose; retain technical selection reasons in this ledger.",
        "keyCounting": "12 card-scoped offered readings, corresponding to 11 unique normalized strings across the batch because 璃 and 痢 both offer り; frozen rows remain 21.",
        "provenance": "Preserve the pre-freeze word-reading proof whose snapshot field named the base. Re-run only on the committed corrected candidate and bind the complete word corpus to its exact manifest.",
        "limits": "Supplied author rechecks are not reviewers' fresh fetches. No native/device or whole-set acceptance.",
    }
    ledger["wordQuizAudit"]["evidence"] = (
        "Initial three meaning-pair overlaps reproduced in both directions against signed snapshot "
        + initial + ". Two direct guards and one restricted label await corrected proofs and confirmation.")
    save(ledger_path, ledger)
    external_path = folder / "batch-182-external-evidence.json"
    external = json.loads(external_path.read_bytes())
    external["dictionaryInspection"].update(finalCompleteFamiliesRead=159,
                                            reviewExpansionPartsFullyRead=1)
    external["dictionaryInspection"]["limits"] = (
        "Six initial, three author-expansion and one four-family review-comparison part fully inspected. "
        "The original 222-family broad discovery is not claimed as fully read.")
    external["reviewAuthorSources"] = [{
        "url": "https://www.kanjipedia.jp/kotoba/0004259600",
        "heading": "装甲", "reading": "ソウコウ",
        "observation": "Actual heading and both numbered senses inspected: wearing armor and plating a vehicle or vessel. The example uses 装甲車; no full proprietary entry is reproduced.",
        "limit": "This author fetch is not relabeled as the correctness reviewer's independent access.",
    }]
    save(external_path, external)
    print(json.dumps({"changedArticles": len(changed), "completeFamilies": 159,
                      "reciprocalPairs": len(ledger["requiredReciprocalPairs"]),
                      "changedExistingArticles": len(reused)}))


{"preserve": preserve, "sync": sync}[sys.argv[1]]()
