"""Extract complete pinned comparison families for the five reported quiz pairs."""
import json
import sys
from pathlib import Path
import n1lib

root = Path.cwd()
files = Path(__file__).parent
out = files / "b173-review-sources"
assert not out.exists()
data = n1lib.build_jmdict_cache()
forms = ["乗車", "配達", "電話", "こらえる", "代わり"]
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [k[0] for k in row["k"]] + [r[0] for r in row["r"]])
    for form in forms
}
assert all(by_form.values())
ids = sorted({eid for values in by_form.values() for eid in values})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash
payload = extract((files / "n1-inputs/JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), ids)
assert len(payload) < 20000
out.mkdir()
(out / "families.xml").write_bytes(payload)
(out / "selection.json").write_text(json.dumps({
    "schemaVersion": 1, "batch": "173", "entryIds": ids, "requestedForms": by_form,
    "purpose": "Complete existing comparison families for review findings; no new support identities or levels."
}, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"forms": by_form, "bytes": len(payload)}, ensure_ascii=False))
