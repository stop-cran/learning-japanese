"""Bind the retained word-meaning port to B203's new and reused guard targets."""
from pathlib import Path
import re
import sys

F = Path(__file__).parent
label = sys.argv[1]
assert re.fullmatch(r"[a-z0-9-]+", label)
adapter = (F / "b176_meaning_regressions.py").read_text("utf-8")
last = 'exec(compile(source, str(files / "b176-meaning-regressions-effective.py"), "exec"))'
assert adapter.count(last) == 1
namespace = {"__file__": str(F / "b176_meaning_regressions.py")}
exec(compile(adapter.replace(last, ""), str(F / "b176_meaning_regressions.py"), "exec"), namespace)
source = namespace["source"].replace("b176", "b203").replace("B176", "B203").replace("batch-176", "batch-203")
before = 'new = {r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]}'
assert source.count(before) == 1
source = source.replace(before, 'new = {r["word"] for r in ledger["wordQuizAudit"]["directExclusions"]}')
source = source.replace("eleven new words", "B203 guard-declaration targets including the reused numeral")
source = source.replace(
    'pairs = sorted({tuple(sorted((row["word"], other))) for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]})',
    'pairs = sorted({tuple(sorted((row["word"], other))) for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]})\n'
    'assert len(pairs) == 7\n'
)
source = source.replace(
    "for word in new:\n    before[word][\"excl\"] = []",
    'for word in new:\n    before[word]["excl"] = []\n'
    'assert all(before[a]["title"] != before[b]["title"] for a, b in pairs), "This bounded packet has no identical-label pair"\n'
)
source = source.replace(
    '"limits": "Direct exclusions',
    '"counterfactualScope": "Only the three B203 guard declarations cleared, including the reused 五 whose baseline has no guard. No published tree is asserted.",\n'
    '    "limits": "Direct exclusions'
)
output = F / f"b203-{label}-meaning-regressions.json"
source = source.replace("b203-meaning-regressions.json", output.name)
assert not output.exists(), output
effective = F / f"b203-{label}-word-meaning-effective.py"
assert not effective.exists(), effective
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
