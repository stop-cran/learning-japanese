"""Handle the observed split frame while preserving the original failed attempt."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_check_correctness_findings_first_attempt.py").read_text("utf-8")
before = '{"id": node.attrib["id"], "element": node.attrib["{http://kanjivg.tagaini.net}element"]}'
after = '{"id": node.attrib["id"], "element": node.attrib["{http://kanjivg.tagaini.net}element"], "part": node.attrib.get("{http://kanjivg.tagaini.net}part")}'
assert source.count(before) == 1
source = source.replace(before, after)
before = 'assert [item["element"] for item in elements] == ["匠", "匚", "斤"], elements'
after = '''assert [item["element"] for item in elements] == ["匠", "匚", "斤", "匚"], elements
assert [item["part"] for item in elements] == [None, "1", None, "2"], elements'''
assert source.count(before) == 1
source = source.replace(before, after)
before = '    "reviewStatus": {'
after = '''    "extractorCorrection": {
        "firstAttempt": "The initial strict three-group assertion failed before writing a receipt.",
        "observedCause": "KanjiVG splits the surrounding 匚 into part=1 and part=2 around the single 斤 group.",
        "upstreamBlob": "355a7237d3365deb8b660760a840dbd1f1c11e1a",
        "disposition": "The corrected observation retains both frame groups and their part attributes; no source or learner content changed."
    },
    "reviewStatus": {'''
assert source.count(before) == 1
source = source.replace(before, after)
exec(compile(source, str(F / "b204-correctness-finding-check-effective.py"), "exec"))
