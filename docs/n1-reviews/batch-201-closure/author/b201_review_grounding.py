"""Freeze complete families and unchanged counterparts for B201 review findings."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import n1lib

ROOT, F = Path.cwd(), Path(__file__).parent
BASE = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
SNAPSHOT = "39c357fdff8467546d66eb18c2460b8c25e2408a"
OUT = F / "b201-review-grounding"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == SNAPSHOT
assert not OUT.exists()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
forms = ["沸騰", "発酵", "霊魂", "魂", "悪霊", "鬼", "醜", "雲"]
cache = n1lib.build_jmdict_cache()
by_form = {
    form: sorted(eid for eid, row in cache["entries"].items()
                 if form in [part[0] for part in row["k"] + row["r"]])
    for form in forms
}
assert all(by_form.values()), by_form
ids = sorted({eid for values in by_form.values() for eid in values})
sys.path.insert(0, str(ROOT / "tools"))
from extract_n1_jmdict import extract, pinned_hash

raw_source = (F / "n1-inputs" / "JMdict_e.gz").read_bytes()
families = extract(raw_source, pinned_hash("continuation-20261201"), ids)
OUT.mkdir()
(OUT / "families.xml").write_bytes(families)


def chunks(prefix, sections):
    part, current = 1, ""
    for section in sections:
        assert len(section.encode("utf-8")) <= 17000
        if current and len((current + section).encode("utf-8")) > 17000:
            (OUT / f"{prefix}-{part:02d}.txt").write_text(current, "utf-8", newline="\n")
            part, current = part + 1, ""
        current += section
    if current:
        (OUT / f"{prefix}-{part:02d}.txt").write_text(current, "utf-8", newline="\n")


chunks("families", [ET.tostring(entry, encoding="unicode") + "\n"
                    for entry in ET.fromstring(families)])
names = [
    "words/悪霊.md", "words/発酵.md", "kanji/鬼.md", "kanji/魅.md",
    "kanji/佳.md", "kanji/醜.md", "kanji/雲.md",
]
articles, sections = [], []
for name in names:
    raw = subprocess.check_output(["git", "show", BASE + ":" + name])
    assert raw.replace(b"\r\n", b"\n") == (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    articles.append({"path": name, "gitBytesSha256": sha(raw),
                     "lines": len(raw.decode("utf-8").splitlines())})
    sections.append(f"===== {name}; complete at {BASE} =====\n" + raw.decode("utf-8") + "\n")
chunks("counterparts", sections)
record = {
    "baseCommit": BASE, "initialReviewSnapshot": SNAPSHOT,
    "capturedManifestVersion": json.loads((ROOT / "manifest.json").read_bytes())["contentVersion"],
    "dictionaryPin": "continuation-20261201",
    "dictionarySha256": sha(raw_source), "forms": by_form, "entryIds": ids,
    "articles": articles,
    "files": {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                      "lines": len(p.read_text("utf-8").splitlines())}
              for p in sorted(OUT.iterdir())},
    "status": "Captured for full family inspection; this inventory is not semantic adjudication.",
}
(OUT / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"forms": by_form, "families": len(ids), "articles": len(articles),
                  "files": record["files"]}, ensure_ascii=False))
