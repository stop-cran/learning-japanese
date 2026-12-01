"""Recheck all direct pairs while preserving the original tag-scoring baseline."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b175_meaning_regressions.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
exec(compile(adapter, str(files / "b175-meaning-review-adapter.py"), "exec"))
old = '("暫定", "臨時")]'
assert source.count(old) == 1
source = source.replace(old, '("暫定", "臨時"), ("暁", "時")]')
old = '    before[a]["excl"] = fm.get("quiz_exclusions", [])'
assert source.count(old) == 1
source = source.replace(old, old + '\n    before[a]["tags"] = fm.get("tags", [])')
old = '    "pairs": pairs, "targets": rows,'
assert source.count(old) == 1
source = source.replace(old, '''    "changedTags": [
        {"word": name, "before": before[name]["tags"], "after": current[name]["tags"]}
        for name in sorted(before) if before[name]["tags"] != current[name]["tags"]],
    "pairs": pairs, "targets": rows,''')
source = source.replace('"b175-meaning-regressions.json"', '"b175-review-meaning-regressions.json"')
exec(compile(source, str(files / "b175-review-regressions-effective.py"), "exec"))
