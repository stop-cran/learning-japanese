"""Capture four hypotheses exposed by the complete actual-label inventory."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
base = "07b940e6fa74080a213b242ed3933f0698a1aae4"
out = files / "b200-additional-label-evidence"
out.mkdir()
forms = {"発揮": ["1477250"], "激励": ["1253760"],
         "催促": ["1292200"], "広める": ["1278460"]}
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

raw = extract((files / "n1-inputs" / "JMdict_e.gz").read_bytes(),
              pinned_hash("continuation-20261201"),
              sorted(eid for ids in forms.values() for eid in ids))
(out / "families.xml").write_bytes(raw)
sha = lambda value: hashlib.sha256(value).hexdigest()
known = set(json.loads((files / "b200-evidence" / "author-corrected" /
                       "selection.json").read_bytes())["inspection"]["knownCompleteFamiliesRead"])
articles = {}
for word in forms:
    name = f"words/{word}.md"
    payload = subprocess.check_output(["git", "show", base + ":" + name])
    assert payload.replace(b"\r\n", b"\n") == (root / "words" / (word + ".md")).read_bytes().replace(b"\r\n", b"\n")
    (out / (word + ".md")).write_bytes(payload)
    articles[name] = {"path": name, "gitBytesSha256": sha(payload),
                      "lines": len(payload.decode("utf-8").splitlines())}
receipt = {
    "baseCommit": base, "requestedForms": forms, "articles": articles,
    "entryIds": sorted(eid for ids in forms.values() for eid in ids),
    "additionalDistinctFamilies": sorted({eid for ids in forms.values() for eid in ids} - known),
    "packetSha256": sha(raw),
    "hypotheses": [["駆使", "発揮"], ["駆る", "激励"], ["駆る", "催促"], ["頒布", "広める"]],
    "status": "Four complete baseline articles read directly; extracted dictionary families still require full inspection.",
}
(out / "inventory.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"articles": len(articles), "additionalFamilies": receipt["additionalDistinctFamilies"],
                  "familyLines": len(raw.decode("utf-8").splitlines())}, ensure_ascii=False))
