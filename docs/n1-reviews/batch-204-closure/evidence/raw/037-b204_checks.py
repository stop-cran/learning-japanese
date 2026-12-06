"""Use inspected retained checks with distinct B204 output paths."""
from pathlib import Path
import re
import sys

F = Path(__file__).parent
kind, label = sys.argv[1:3]
assert re.fullmatch(r"[a-z0-9-]+", label)
templates = {
    "gates": "b202-gates-effective.py",
    "reverse": "b202-reverse-effective.py",
    "kanji-meaning": "b202-kanji-meaning-effective.py",
    "preview": "b202-preview-effective.py",
    "capture": "b202-capture-effective.py",
    "word-reading": "b203-author-final-word-reading-effective.py",
    "readability": "b203_readability.py",
}
template = templates[kind]
old = "b203" if template.startswith("b203") else "b202"
number = old[1:]
source = (F / template).read_text("utf-8")
source = source.replace(old, "b204").replace(old.upper(), "B204").replace("batch-" + number, "batch-204")
if kind == "gates":
    source = source.replace('"202"', '"204"')
    expected = F / ("b204-gates-" + label)
    sys.argv = [str(F / "b204-gates-effective.py"), label]
elif kind == "word-reading":
    source = source.replace('("亮察", "伊", "伶人", "伽藍")',
                            '("天佑", "射倖心", "倭人", "偲ぶ", "匡正", "叡知")')
    expected = F / f"b204-{label}-word-reading-proof.json"
    source = source.replace("b204-author-final-word-reading-proof.json", expected.name)
elif kind == "kanji-meaning":
    source = source.replace('"batch": 202', '"batch": 204').replace("five new kanji", "six new kanji")
    expected = F / f"b204-{label}-kanji-meaning-proof.json"
    source = source.replace("b204-kanji-meaning-proof.json", expected.name)
elif kind == "reverse":
    expected = F / f"b204-{label}-reverse-kanji.json"
    source = source.replace("b204-reverse-kanji.json", expected.name)
elif kind == "preview":
    source = source.replace("b204-preview", f"b204-{label}-preview")
    expected = F / f"b204-{label}-preview" / "inventory.json"
elif kind == "capture":
    source = source.replace("b204-preview", f"b204-{label}-preview")
    before = 'out = files / ("b204-render-" + sys.argv[1])'
    assert source.count(before) == 1
    source = source.replace(before, f'out = files / "b204-{label}-render"')
    expected = F / f"b204-{label}-render" / "results.json"
else:
    source = source.replace("assert len(new) == 9 and len(retained) == 5",
                            "assert len(new) == 12 and len(retained) == 6")
    source = source.replace("Nine new files pass", "Twelve new files pass")
    expected = F / ("b204-readability-" + label)
    sys.argv = [str(F / "b204-readability-effective.py"), sys.argv[3], label]
assert not expected.exists(), expected
effective = F / f"b204-{label}-{kind}-effective.py"
assert not effective.exists(), effective
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
