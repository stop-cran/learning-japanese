"""Test the four review corrections against the actual signed initial snapshot."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_meaning_regressions.py").read_text("utf-8").replace("b173", "b176")
start = source.index("pairs = [")
end = source.index("\nsource = root", start)
source = source[:start] + 'pairs = [("枠", "箱"), ("棟", "峰"), ("廃棄", "終了"), ("栽培", "育苗")]' + source[end:]
source = source.replace("def sampled(pool, target, seed):", "def sampled(pool, target, seed, expected_count=3):")
source = source.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
needle = 'native = files / "b172-native-Words.kt"'
assert source.count(needle) == 1
source = source.replace(needle, '''
partial = []
for a, b in pairs:
    for target, forbidden in ((a, b), (b, a)):
        names = {target, forbidden, "カメラ", "ホテル"}
        old_pool = {w: before[w] for w in names}
        new_pool = {w: current[w] for w in names}
        assert forbidden in summary(old_pool, target)
        assert namespace["excluded"](new_pool[target], new_pool[forbidden])
        for seed in range(100):
            assert forbidden not in sampled(new_pool, target, seed, expected_count=2)
        partial.append({"target": target, "forbidden": forbidden,
                        "pool": sorted(names), "beforeDrawable": True, "afterDrawable": False,
                        "afterWrongChoices": 2, "excludedChoiceNotRestoredToFillSlots": True})
''' + needle)
source = source.replace('"pairs": pairs, "targets": rows,', '"pairs": pairs, "targets": rows, "partialPoolChecks": partial,')
source = source.replace('"sampledBeforeAndAfterDraws": 2000', '"sampledBeforeAndAfterDraws": 1600, "sampledPartialPoolDraws": 800')
source = source.replace('"b176-meaning-regressions.json"', '"b176-review-meaning-regressions.json"')
exec(compile(source, str(files / "b176-review-regressions-effective.py"), "exec"))
