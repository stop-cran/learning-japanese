"""Render the bounded 騰 correction without replacing the initial blind captures."""
import json
import shutil
import sys
from pathlib import Path

F = Path(__file__).parent
mode = sys.argv[1]
changed = {"kanji/騰.md"}
preview = "b201-preview-review-fix"
if mode == "preview":
    output = F / preview
    output.mkdir(exist_ok=False)
    for cache in (F / "b201-preview-labels").glob("[0-9][0-9]-*.gfm.html"):
        shutil.copyfile(cache, output / cache.name)
    source = (F / "b191_preview.py").read_text("utf-8")
    source = source.replace("b191", "b201").replace("B191", "B201").replace("batch-191", "batch-201")
    source = source.replace('"b201-preview"', f'"{preview}"')
    anchor = "paths = sorted(paths)"
    assert source.count(anchor) == 1
    source = source.replace(
        anchor, anchor + "\nassert ledger['batch'] == '201'\n"
        "assert len(paths) == 23\n"
        "assert set(paths) == {row['article'] for row in "
        "json.loads((files / 'b201-preview-labels/inventory.json').read_bytes())['articles']}")
    exec(compile(source, str(F / "b201-review-preview-effective.py"), "exec"))
    old = json.loads((F / "b201-preview-labels/inventory.json").read_bytes())
    new = json.loads((output / "inventory.json").read_bytes())
    old_rows = {row["article"]: row for row in old["articles"]}
    new_rows = {row["article"]: row for row in new["articles"]}
    assert old_rows.keys() == new_rows.keys()
    assert {key for key in new_rows if old_rows[key] != new_rows[key]} == changed
elif mode in {"capture", "scroll"}:
    template = "b191_capture_preview.py" if mode == "capture" else "b191_scroll_evidence.py"
    source = (F / template).read_text("utf-8")
    source = source.replace("b191", "b201").replace("B191", "B201")
    source = source.replace('"b201-preview"', f'"{preview}"')
    variable = "folder" if mode == "capture" else "preview"
    anchor = f'inventory = json.loads(({variable} / "inventory.json").read_bytes())'
    assert source.count(anchor) == 1
    source = source.replace(
        anchor, anchor + "\ninventory['articles'] = [row for row in inventory['articles'] "
        "if row['article'] in changed]\nassert len(inventory['articles']) == 1")
    if mode == "capture":
        sys.argv = [sys.argv[0], "review-fix"]
    else:
        source = source.replace("b201-scroll-review-correction", "b201-scroll-review-fix")
        source = source.replace("== 25", "== 1").replace('": 25', '": 1')
    exec(compile(source, str(F / f"b201-review-{mode}-effective.py"), "exec"))
else:
    raise ValueError(mode)
