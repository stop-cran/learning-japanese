"""Use inspected retained checks with collision-free B203 output names."""
from pathlib import Path
import re
import subprocess
import sys

F = Path(__file__).parent
kind, label = sys.argv[1:3]
assert re.fullmatch(r"[a-z0-9-]+", label)
templates = {
    "gates": "b202-gates-effective.py",
    "reverse": "b202-reverse-effective.py",
    "word-reading": "b202-word-reading-effective.py",
    "kanji-meaning": "b202-kanji-meaning-effective.py",
    "manifest": "b202-manifest-effective.py",
    "preview": "b202-preview-effective.py",
    "capture": "b202-capture-effective.py",
}
source = (F / templates[kind]).read_text("utf-8")
source = source.replace("b202", "b203").replace("B202", "B203").replace("batch-202", "batch-203")
if kind == "gates":
    source = source.replace('"202"', '"203"')
    expected = F / ("b203-gates-" + label)
    sys.argv = [str(F / "b203-gates-effective.py"), label]
elif kind == "word-reading":
    source = source.replace('("一之宮", "亨通")', '("亮察", "伊", "伶人", "伽藍")')
    expected = F / f"b203-{label}-word-reading-proof.json"
    source = source.replace("b203-word-reading-proof.json", expected.name)
elif kind == "kanji-meaning":
    source = source.replace('"batch": 202', '"batch": 203').replace("five new kanji", "five new kanji")
    expected = F / f"b203-{label}-kanji-meaning-proof.json"
    source = source.replace("b203-kanji-meaning-proof.json", expected.name)
elif kind == "reverse":
    expected = F / f"b203-{label}-reverse-kanji.json"
    source = source.replace("b203-reverse-kanji.json", expected.name)
elif kind == "preview":
    source = source.replace("b203-preview", f"b203-{label}-preview")
    expected = F / f"b203-{label}-preview" / "inventory.json"
elif kind == "capture":
    source = source.replace("b203-preview", f"b203-{label}-preview")
    old_out = 'out = files / ("b203-render-" + sys.argv[1])'
    assert source.count(old_out) == 1
    source = source.replace(old_out, f'out = files / "b203-{label}-render"')
    expected = F / f"b203-{label}-render" / "results.json"
else:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
    expected = F / f"b203-manifest-{head[:12]}.json"
    assert "b203-manifest-" in source
assert not expected.exists(), expected
effective = F / f"b203-{label}-{kind}-effective.py"
assert not effective.exists(), effective
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
