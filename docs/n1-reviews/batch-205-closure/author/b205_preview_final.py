"""Reuse only byte-verified unchanged rendered bodies; fetch the two revised citations."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import zipfile

F, ROOT = Path(__file__).parent, Path.cwd()
old = F / "b205-author-v2-preview"
new = F / "b205-author-v3-preview"
new.mkdir()
inventory = json.loads((old / "inventory.json").read_bytes())
archive = F / "b205-before-meaning-guards-v1.zip"
assert inventory["contentVersion"] == "9c9e1de8e63ddc91"


def body(raw):
    return raw.decode("utf-8").replace("\r\n", "\n").split("---", 2)[2].strip()


rows = []
with zipfile.ZipFile(archive) as z:
    for i, row in enumerate(inventory["articles"]):
        name = row["article"]
        before, after = z.read(name), ROOT.joinpath(*name.split("/")).read_bytes()
        assert hashlib.sha256(before).hexdigest() == row["rawSha256"], name
        reused = body(before) == body(after)
        if reused:
            cache = old / f"{i:02d}-{row['rawSha256'][:12]}.gfm.html"
            rendered = cache.read_bytes()
            assert hashlib.sha256(rendered).hexdigest() == row["gfmSha256"]
            (new / f"{i:02d}-{hashlib.sha256(after).hexdigest()[:12]}.gfm.html").write_bytes(rendered)
        rows.append({"article": name, "unchangedRenderedBody": reused,
                     "bodySha256": hashlib.sha256(body(after).encode()).hexdigest()})
assert sum(row["unchangedRenderedBody"] for row in rows) == 15
assert {row["article"] for row in rows if not row["unchangedRenderedBody"]} == {"kanji/哉.md", "kanji/啄.md"}
record = {"earlierPreviewInventorySha256": hashlib.sha256((old / "inventory.json").read_bytes()).hexdigest(),
          "earlierCandidateArchiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
          "scope": "Only GFM body responses are reused. Every current HTML page and header is regenerated; front matter is outside this preview.",
          "articles": rows}
(new / "cache-reuse.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(F / "b205_checks.py"), "preview", "author-v3"])
raise SystemExit(result.returncode)
