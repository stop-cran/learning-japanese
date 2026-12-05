"""Bind the real one-edge correction and unpaired targets to the signed snapshot."""
import subprocess
import sys
from pathlib import Path

F = Path(__file__).parent
initial = "a889f372d60b56792c7d8e768c6448e7d799aaf5"
head = "f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == head
assert subprocess.check_output(["git", "rev-parse", "HEAD^"]).decode().strip() == initial
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
kind = sys.argv.pop(1)
if kind == "delta":
    output = F / "b199-review-checks/b199-word-meaning-delta.json"
    assert not output.exists()
    source = (F / "b173_meaning_regressions.py").read_text("utf-8")
    needle = 'initial = json.loads((files / "b173-panel-state.json").read_bytes())["snapshot"]'
    assert source.count(needle) == 1
    source = source.replace(needle, f'initial = "{initial}"')
    start, end = source.index("pairs = ["), source.index("\nsource = root")
    source = source[:start] + 'pairs = [("陳列", "展覧会")]' + source[end:]
    source = source.replace('(files / "b173-meaning-regressions.json")',
                            '(files / "b199-review-checks/b199-word-meaning-delta.json")')
    source = source.replace('"sampledBeforeAndAfterDraws": 2000',
                            '"sampledBeforeAndAfterDraws": 400 * len(pairs)')
    source = source.replace('"uncommitted review corrections; snapshot bound by confirmation packet"', repr(head))
    source = source.replace("7b547e97af1ed611681a2ae58f92f34ddc352f8e",
                            "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5")
elif kind == "unguarded":
    source = (F / "b196_unguarded_meaning.py").read_text("utf-8")
    for before, after in (
        ("b196", "b199"), ("batch-196", "batch-199"),
        ("e153f59b6357bb07226ff50cff7ff4c9e723d236", head),
        ('["発酵", "邦人", "酵素"]', '["奴隷", "陪審"]'),
        ('"totalDraws": 300', '"totalDraws": 200'),
        ('"draws": 300', '"draws": 200'),
        ("These three new words", "These two new words"),
        ("files = Path(__file__).parent", 'files = Path(__file__).parent / "b199-review-checks"'),
    ):
        assert before in source, before
        source = source.replace(before, after)
else:
    raise ValueError(kind)
exec(compile(source, str(F / ("b199-review-" + kind + "-effective.py")), "exec"))
