"""Render corrected bodies and retain exact evidence for unchanged word bodies."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

F, ROOT = Path(__file__).parent, Path.cwd()
mode = sys.argv[1]
body_changed = {f"kanji/{char}.md" for char in "騰髄魂麗麻"}
raw_changed = body_changed | {f"words/{word}.md" for word in ("魂", "霊魂", "沸騰")}
preview = "b201-preview-review-final"
if mode == "preview":
    output = F / preview
    output.mkdir(exist_ok=False)
    old = json.loads((F / "b201-preview-labels" / "inventory.json").read_bytes())
    for cache in (F / "b201-preview-labels").glob("[0-9][0-9]-*.gfm.html"):
        shutil.copyfile(cache, output / cache.name)
    for index, row in enumerate(old["articles"]):
        if row["article"] not in raw_changed - body_changed:
            continue
        before = subprocess.check_output([
            "git", "show", "39c357fdff8467546d66eb18c2460b8c25e2408a:" + row["article"],
        ]).decode("utf-8").replace("\r\n", "\n").split("---", 2)[2].strip()
        raw = (ROOT / row["article"]).read_bytes()
        after = raw.decode("utf-8").replace("\r\n", "\n").split("---", 2)[2].strip()
        assert before == after, row["article"]
        old_cache = output / f"{index:02d}-{row['rawSha256'][:12]}.gfm.html"
        new_cache = output / f"{index:02d}-{hashlib.sha256(raw).hexdigest()[:12]}.gfm.html"
        shutil.copyfile(old_cache, new_cache)
    source = (F / "b191_preview.py").read_text("utf-8")
    source = source.replace("b191", "b201").replace("B191", "B201").replace("batch-191", "batch-201")
    source = source.replace('"b201-preview"', f'"{preview}"')
    exec(compile(source, str(F / "b201-review-final-preview-effective.py"), "exec"))
    new = json.loads((output / "inventory.json").read_bytes())
    old_rows = {row["article"]: row for row in old["articles"]}
    new_rows = {row["article"]: row for row in new["articles"]}
    assert old_rows.keys() == new_rows.keys()
    assert {key for key in new_rows if old_rows[key]["rawSha256"] != new_rows[key]["rawSha256"]} == raw_changed
    assert {key for key in new_rows if old_rows[key]["gfmSha256"] != new_rows[key]["gfmSha256"]} == body_changed
    print(json.dumps({"rawChanged": sorted(raw_changed), "bodyChanged": sorted(body_changed),
                      "unchangedRenderedBodies": len(new_rows) - len(body_changed)}, ensure_ascii=False))
elif mode in {"capture", "scroll"}:
    template = "b191_capture_preview.py" if mode == "capture" else "b191_scroll_evidence.py"
    source = (F / template).read_text("utf-8")
    source = source.replace("b191", "b201").replace("B191", "B201")
    source = source.replace('"b201-preview"', f'"{preview}"')
    variable = "folder" if mode == "capture" else "preview"
    anchor = f'inventory = json.loads(({variable} / "inventory.json").read_bytes())'
    assert source.count(anchor) == 1
    source = source.replace(anchor, anchor +
        "\ninventory['articles'] = [row for row in inventory['articles'] "
        "if row['article'] in body_changed]\nassert len(inventory['articles']) == 5")
    if mode == "capture":
        sys.argv = [sys.argv[0], "review-final"]
    else:
        source = source.replace("b201-scroll-review-correction", "b201-scroll-review-final")
        source = source.replace("== 25", "== 5").replace('": 25', '": 5')
    exec(compile(source, str(F / f"b201-review-final-{mode}-effective.py"), "exec"))
else:
    raise ValueError(mode)
