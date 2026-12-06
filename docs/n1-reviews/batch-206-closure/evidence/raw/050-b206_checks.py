"""Run inspected retained checks against the installed B206 draft."""
from pathlib import Path
import hashlib
import json
import re
import sys

F = Path(__file__).parent
kind, label = sys.argv[1:3]
assert re.fullmatch(r"[a-z0-9-]+", label)
templates = {
    "gates": "b202-gates-effective.py",
    "reverse": "b202-reverse-effective.py",
    "word-reading": "b204-six-freeze-v1-word-reading-effective.py",
    "preview": "b202-preview-effective.py",
    "capture": "b202-capture-effective.py",
}
template = templates[kind]
old = "b204" if template.startswith("b204") else "b202"
number = old[1:]
source = (F / template).read_text("utf-8")
source = source.replace(old, "b206").replace(old.upper(), "B206").replace("batch-" + number, "batch-206")
if kind == "gates":
    source = source.replace('"202"', '"206"')
    expected = F / ("b206-gates-" + label)
    sys.argv = [str(F / "b206-gates-effective.py"), label]
elif kind == "reverse":
    expected = F / f"b206-{label}-reverse-kanji.json"
    source = source.replace("b206-reverse-kanji.json", expected.name)
elif kind == "word-reading":
    expected = F / f"b206-{label}-word-reading-proof.json"
    source = source.replace("b206-six-freeze-v1-word-reading-proof.json", expected.name)
    old_targets = '("天佑", "射倖心", "倭人", "偲ぶ", "匡正", "叡知")'
    assert source.count(old_targets) == 1
    source = source.replace(old_targets, '("奎", "孟春", "宏壮", "宥める")')
    old_binding = (
        'native = files / "b192-native-Words.kt"\n'
        'assert hashlib.sha256(native.read_bytes()).hexdigest() == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"\n'
    )
    new_binding = (
        'native = files / "b205-native-source-preselection-v1" / "Words.kt"\n'
        'binding = json.loads((native.parent / "receipt.json").read_bytes())\n'
        'assert hashlib.sha256(native.read_bytes()).hexdigest() == binding["bindings"]["Words.kt"]["sha256"]\n'
        'addition = "    /** Exact written-word IDs accepted only for this word\\\'s Type prompt. */\\n    val typingAlternatives: List<String> = emptyList(),\\n"\n'
        'old_native = (files / "b192-native-Words.kt").read_text("utf-8")\n'
        'new_native = native.read_text("utf-8")\n'
        'assert new_native.count(addition) == 1 and new_native.replace(addition, "") == old_native\n'
    )
    assert source.count(old_binding) == 1
    source = source.replace(old_binding, new_binding)
    source = source.replace(
        'json.loads((files / "b192-native-source.json").read_bytes())["revision"]',
        '"fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20"',
    )
elif kind == "preview":
    source = source.replace("b206-preview", f"b206-{label}-preview")
    expected = F / f"b206-{label}-preview" / "inventory.json"
else:
    source = source.replace("b206-preview", f"b206-{label}-preview")
    before = 'out = files / ("b206-render-" + sys.argv[1])'
    assert source.count(before) == 1
    source = source.replace(before, f'out = files / "b206-{label}-render"')
    expected = F / f"b206-{label}-render" / "results.json"
    source = source.replace(
        '            for table in page.locator("main table").all():',
        '            for table_index, table in enumerate(page.locator("main table").all()):')
    source = source.replace(
        '                table.evaluate("(t) => {t.scrollLeft=0;}")',
        '                if label == "mobile" and reach["max"] > 0:\n'
        '                    edge = out / f"{label}-{i:02d}-table-{table_index:02d}.png"\n'
        '                    table.screenshot(path=str(edge))\n'
        '                    facts["tables"][table_index]["rightEdgeCapture"] = edge.name\n'
        '                    facts["tables"][table_index]["rightEdgeSha256"] = hashlib.sha256(edge.read_bytes()).hexdigest()\n'
        '                table.evaluate("(t) => {t.scrollLeft=0;}")')
assert not expected.exists(), expected
effective = F / f"b206-{label}-{kind}-effective.py"
assert not effective.exists(), effective
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
