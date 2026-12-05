"""Compare the two real word-guard changes against the original signed candidate."""
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert subprocess.check_output(["git", "rev-parse", "HEAD^"]).decode().strip() == \
    "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
output = F / "b198-review-checks" / "b198-word-meaning-delta.json"
assert not output.exists()
source = (F / "b173_meaning_regressions.py").read_text("utf-8")
needle = 'initial = json.loads((files / "b173-panel-state.json").read_bytes())["snapshot"]'
assert source.count(needle) == 1
source = source.replace(needle, 'initial = "181eda62b441b4be3b8df5c191a7a81acfed2cc5"')
start, end = source.index("pairs = ["), source.index("\nsource = root")
source = source[:start] + 'pairs = [("闘争", "紛糾"), ("閲覧", "視聴")]' + source[end:]
source = source.replace('(files / "b173-meaning-regressions.json")',
                        '(files / "b198-review-checks" / "b198-word-meaning-delta.json")')
source = source.replace('"sampledBeforeAndAfterDraws": 2000',
                        '"sampledBeforeAndAfterDraws": 400 * len(pairs)')
source = source.replace('"uncommitted review corrections; snapshot bound by confirmation packet"', repr(head))
source = source.replace("7b547e97af1ed611681a2ae58f92f34ddc352f8e",
                        "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5")
exec(compile(source, str(F / "b198-review-word-delta-effective.py"), "exec"))
