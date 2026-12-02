"""Bind the fully inspected constituent family and preserve pre-link proofs."""
import difflib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
base = "fbbf6bcabad7c05ac8839a430fa2cf00ac64a7a6"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == base
preserved = files / "b182-pre-link-completion"
assert not preserved.exists()
preserved.mkdir()
for name in ("b182-review-meaning-corrected.json", "b182-word-reading-proof.json",
             "b182-local-proofs.json", "b182-meaning-regressions.json",
             "b182-kanji-meaning-proof.json", "b182-reverse-kanji.json"):
    (preserved / name).write_bytes((files / name).read_bytes())
old_meaning = files / "b182-review-meaning-corrected.json"
assert old_meaning.read_bytes() == (preserved / old_meaning.name).read_bytes()
old_meaning.unlink()
folder = root / "docs/n1-sources"
selection_path = folder / "batch-182-jmdict-selection.json"
selection = json.loads(selection_path.read_bytes())
assert len(selection["entryIds"]) == 159 and "1439580" not in selection["entryIds"]
selection["entryIds"] = sorted(selection["entryIds"] + ["1439580"])
selection["requestedForms"]["天然"] = ["1439580"]
selection["inspection"].update(completeFamiliesRead=160, reviewExpansionPartsFullyRead=2)
selection["limits"] = (
    "All 160 complete pinned families inspected: six initial, three author-expansion, "
    "one four-family review-comparison part and the complete 1439580 constituent family. "
    "Exact-query no-matches do not establish nonexistence.")
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash
payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), selection["entryIds"])
assert len(ET.fromstring(payload)) == 160
(folder / "batch-182-jmdict.xml").write_bytes(payload)


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


save(selection_path, selection)
ledger_path = folder / "batch-182-progress.json"
ledger = json.loads(ledger_path.read_bytes())
name = "kanji/然.md"
before = subprocess.check_output(["git", "show", base + ":" + name]).decode().replace("\r\n", "\n")
after = (root / name).read_text("utf-8")
old, new = before.split("\n\n"), after.split("\n\n")
rebuilt = before
for kind, a, b, c, d in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes():
    if kind == "equal":
        continue
    assert kind == "replace"
    source, replacement = "\n\n".join(old[a:b]), "\n\n".join(new[c:d])
    assert rebuilt.count(source) == 1
    ledger["changedReusedPassages"].append({"article": name, "before": source, "after": replacement})
    rebuilt = rebuilt.replace(source, replacement, 1)
assert rebuilt == after
ledger["sources"]["dictionaryChecks"] = selection["limits"]
ledger["sources"]["reviewCorrections"]["naturalConstituent"] = (
    "The new 然/ネン row prompted a final navigation/source check: fully inspect existing "
    "words/天然.md and complete pinned family 1439580, then link and cite the constituent "
    "in 然 and 天然痘. No selector metadata changes; preserved the pre-link fbbf6bca proofs.")
save(ledger_path, ledger)
external_path = folder / "batch-182-external-evidence.json"
external = json.loads(external_path.read_bytes())
external["dictionaryInspection"].update(finalCompleteFamiliesRead=160, reviewExpansionPartsFullyRead=2)
external["dictionaryInspection"]["limits"] = selection["limits"]
save(external_path, external)
print("Preserved six pre-link proofs; added the fully inspected 天然 family; synchronized 160 families.")
