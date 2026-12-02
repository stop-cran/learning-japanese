"""Compare the actual initial and corrected B188 selectors for the reported frame pair."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b186_meaning_delta.py").read_text("utf-8")
source = source.replace("b186", "b188").replace("B186", "B188").replace("batch-186", "batch-188")
source = source.replace("four direct meaning pairs", "one direct meaning pair")
before = 'assert pairs == [["紛れる", "溶け込む"], ["紛れる", "浸る"],\n                 ["紛れる", "凝る"], ["紛糾", "対立"]]'
assert source.count(before) == 1
source = source.replace(before, 'assert pairs == [["胴", "額"]]')
source = source.replace('{"紛れる", "紛糾"}', '{"胴"}')
source = source.replace('("紛れる", "紛糾")', '("胴",)')
source = source.replace('"fullPoolDraws": 1600, "partialPoolDraws": 1600',
                        '"fullPoolDraws": 400, "partialPoolDraws": 400')
effective = files / "b188-meaning-delta-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
