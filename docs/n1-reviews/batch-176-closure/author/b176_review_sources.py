"""Extract complete families for the reviewers' bounded comparison questions."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import n1lib

root = Path.cwd()
files = Path(__file__).parent
data = n1lib.build_jmdict_cache()
forms = "箱 峰 終了 育苗 外科 私 岸 墓 核兵器".split()
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in forms
}
assert all(by_form.values())
original = json.loads((root / "docs/n1-sources/batch-176-jmdict-selection.json").read_bytes())
added = sorted({eid for ids in by_form.values() for eid in ids} - set(original["entryIds"]))
ids = sorted(set(original["entryIds"]) | {eid for ids in by_form.values() for eid in ids})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

packet = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                 pinned_hash("continuation-20261201"), ids)
out = files / "b176-evidence/review-comparisons"
out.mkdir(exist_ok=False)
selection = {**original, "entryIds": ids, "reviewComparisonForms": by_form,
             "reviewAddedEntryIds": added}
(out / "selection.json").write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
(out / "families.xml").write_bytes(packet)
records = [ET.tostring(entry, encoding="unicode") for entry in ET.fromstring(packet)
           if entry.findtext("ent_seq") in {eid for values in by_form.values() for eid in values}]
(out / "review-families.txt").write_text("\n\n".join(records) + "\n", "utf-8", newline="\n")
print(json.dumps({"forms": by_form, "added": added, "completeFamilies": len(ids),
                  "reviewBytes": (out / "review-families.txt").stat().st_size}, ensure_ascii=False))
