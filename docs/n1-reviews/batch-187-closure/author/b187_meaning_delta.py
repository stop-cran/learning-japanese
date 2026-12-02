"""Compare actual initial/corrected B187 headers for the two reported pairs."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b186_meaning_delta.py").read_text("utf-8")
source = source.replace("b186", "b187").replace("B186", "B187")
source = source.replace("batch-186", "batch-187").replace("four direct meaning pairs", "two direct meaning pairs")
assert "batch-186" not in source
before = 'assert pairs == [["紛れる", "溶け込む"], ["紛れる", "浸る"],\n                 ["紛れる", "凝る"], ["紛糾", "対立"]]'
assert source.count(before) == 1
source = source.replace(before, 'assert pairs == [["肝", "臍"], ["肝心", "主要"]]')
source = source.replace('{"紛れる", "紛糾"}', '{"肝", "肝心"}')
source = source.replace('("紛れる", "紛糾")', '("肝", "肝心")')
source = source.replace('"fullPoolDraws": 1600, "partialPoolDraws": 1600',
                        '"fullPoolDraws": 800, "partialPoolDraws": 800')
effective = files / "b187-meaning-delta-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
