"""Reconcile exact legacy diagnostics against B191 and its accepted base."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b190-local-effective.py").read_text("utf-8")
source = source.replace("b190", "b191").replace("B190", "B191").replace("batch-190", "batch-191")
before = '    "虞": ("恐れ", "虞", "おそれ"),'
assert source.count(before) == 1
source = source.replace(before, '    "褒": ("ほめる", "褒める", "ほ.める"),')
start = source.index("expected_components = {")
end = source.index("\nassert set(expected_components)", start)
source = source[:start] + '''expected_components = {
    "褒": None, "襟": "禁", "襲": None, "覇": None, "訂": "丁",
    "託": "乇", "訟": "公", "詐": "乍", "詔": "召", "詠": "永",
}''' + source[end:]
before = '''        "虐": ["compound"], "衰": ["pictograph"],
        "衷": ["compound", "phonetic-compound"],'''
assert source.count(before) == 1
source = source.replace(before, '''        "詔": ["compound", "phonetic-compound"],
        "詠": ["compound", "phonetic-compound"],''')
before = "assert len(report.errors) == len(expected_errors) == 14"
assert source.count(before) == 1
source = source.replace(before, "assert len(report.errors) == len(expected_errors) == 17")
(files / "b191-local-effective.py").write_text(source, "utf-8", newline="\n")
exec(compile(source, str(files / "b191-local-effective.py"), "exec"))
