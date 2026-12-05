"""Refresh four changed bodies without altering the frozen initial preview."""
import json
import shutil
import sys
from pathlib import Path

F = Path(__file__).parent
mode = sys.argv[1]
changed = {"kanji/餓.md", "words/駆使.md", "words/飢餓.md", "words/頻繁.md"}
if mode == "preview":
    output = F / "b200-preview-review-final-r2"
    output.mkdir(exist_ok=False)
    for cache in (F / "b200-preview").glob("[0-9][0-9]-*.gfm.html"):
        shutil.copyfile(cache, output / cache.name)
    source = (F / "b191_preview.py").read_text("utf-8")
    source = source.replace("b191", "b200").replace("B191", "B200").replace("batch-191", "batch-200")
    assert "batch-191" not in source
    source = source.replace('"b200-preview"', '"b200-preview-review-final-r2"')
    anchor = "paths = sorted(paths)"
    assert source.count(anchor) == 1
    source = source.replace(
        anchor, anchor + "\nassert ledger['batch'] == '200'\n"
        "assert len(paths) == 38\n"
        "assert set(paths) == {row['article'] for row in "
        "json.loads((files / 'b200-preview/inventory.json').read_bytes())['articles']}")
    exec(compile(source, str(F / "b200-review-preview-effective.py"), "exec"))
    old = json.loads((F / "b200-preview/inventory.json").read_bytes())
    new = json.loads((output / "inventory.json").read_bytes())
    old_rows = {row["article"]: row for row in old["articles"]}
    new_rows = {row["article"]: row for row in new["articles"]}
    assert old_rows.keys() == new_rows.keys()
    assert {key for key in new_rows if old_rows[key] != new_rows[key]} == changed
elif mode == "capture":
    source = (F / "b191_capture_preview.py").read_text("utf-8")
    source = source.replace("b191", "b200").replace("B191", "B200")
    source = source.replace('"b200-preview"', '"b200-preview-review-final-r2"')
    anchor = 'inventory = json.loads((folder / "inventory.json").read_bytes())'
    assert source.count(anchor) == 1
    source = source.replace(anchor, anchor + "\ninventory['articles'] = [row for row in inventory['articles'] "
                            "if row['article'] in changed]\nassert len(inventory['articles']) == 4")
    sys.argv = [sys.argv[0], "review-final"]
    exec(compile(source, str(F / "b200-review-capture-effective.py"), "exec"))
else:
    raise ValueError(mode)
