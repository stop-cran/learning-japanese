"""Freeze complete source families and counterpart cards for label hypotheses."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import n1lib

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
OUT = F / "b201-label-followup"
capture = json.loads((F / "b201-author-draft-curation.json").read_bytes())
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
for name, digest in capture["files"].items():
    assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
assert not OUT.exists()

counterparts = [
    "増大", "激増", "熱する", "加熱", "ぐつぐつ", "ことこと", "宝",
    "活力", "活気", "力", "気分", "心理", "意志", "悪霊",
]
forms = counterparts + ["高騰", "沸騰", "魂", "霊魂", "麻酔"]
data = n1lib.build_jmdict_cache()
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [part[0] for part in row["k"] + row["r"]])
    for form in forms
}
assert all(by_form.values()), by_form
ids = sorted({eid for rows in by_form.values() for eid in rows})
sys.path.insert(0, str(ROOT / "tools"))
from extract_n1_jmdict import extract, pinned_hash

raw_source = (F / "n1-inputs" / "JMdict_e.gz").read_bytes()
packet = extract(raw_source, pinned_hash("continuation-20261201"), ids)
OUT.mkdir()
(OUT / "families.xml").write_bytes(packet)


def chunks(prefix, sections):
    part, current = 1, ""
    for section in sections:
        assert len(section.encode("utf-8")) < 18000
        if current and len((current + section).encode("utf-8")) > 18000:
            (OUT / f"{prefix}-{part:02d}.txt").write_text(current, "utf-8", newline="\n")
            part, current = part + 1, ""
        current += section
    if current:
        (OUT / f"{prefix}-{part:02d}.txt").write_text(current, "utf-8", newline="\n")


chunks("families", [
    ET.tostring(entry, encoding="unicode") + "\n"
    for entry in ET.fromstring(packet)
])
articles, sections = [], []
for word in counterparts:
    path = f"words/{word}.md"
    raw = subprocess.check_output(["git", "show", BASE + ":" + path])
    assert raw.replace(b"\r\n", b"\n") == (ROOT / path).read_bytes().replace(b"\r\n", b"\n")
    articles.append({"path": path, "gitBytesSha256": hashlib.sha256(raw).hexdigest(),
                     "lines": len(raw.decode("utf-8").splitlines())})
    sections.append(f"===== {path}; complete at {BASE} =====\n" + raw.decode("utf-8") + "\n")
chunks("articles", sections)
record = {
    "baseCommit": BASE, "contentVersion": capture["contentVersion"],
    "uncommittedDraftIncluded": True, "dictionaryPin": "continuation-20261201",
    "dictionarySha256": hashlib.sha256(raw_source).hexdigest(),
    "forms": by_form, "entryIds": ids, "articles": articles,
    "files": {p.name: {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                      "bytes": p.stat().st_size,
                      "lines": len(p.read_text("utf-8").splitlines())}
              for p in sorted(OUT.iterdir())},
    "status": "Captured for full inspection; no semantic conclusion yet.",
}
(OUT / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"families": len(ids), "articles": len(articles),
                  "files": list(record["files"])}, ensure_ascii=False))
