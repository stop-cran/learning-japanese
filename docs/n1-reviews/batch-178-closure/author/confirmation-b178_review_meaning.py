"""Reproduce the two review findings against the actual initial snapshot."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_meaning_regressions.py").read_text("utf-8").replace("b173", "b178")
start = source.index("pairs = [")
end = source.index("\nsource = root", start)
source = source[:start] + 'pairs = [("浸る", "凝る"), ("浸す", "沈める")]' + source[end:]
source = source.replace("def sampled(pool, target, seed):", "def sampled(pool, target, seed, expected_count=3):")
source = source.replace("assert len(chosen) == 3", "assert len(chosen) == expected_count")
source = source.replace('native = files / "b172-native-Words.kt"', '''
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
        partial.append({"target": target, "forbidden": forbidden, "pool": sorted(names),
                        "beforeDrawable": True, "afterDrawable": False,
                        "afterWrongChoices": 2, "excludedChoiceNotRestoredToFillSlots": True})
assert all(not row["newAtPrintedCutoff"] for row in rows), rows
native = files / "b172-native-Words.kt"''')
source = source.replace('"pairs": pairs, "targets": rows,', '"pairs": pairs, "targets": rows, "partialPoolChecks": partial,')
source = source.replace('"sampledBeforeAndAfterDraws": 2000', '"sampledBeforeAndAfterDraws": 800')
source = source.replace("b178-meaning-regressions.json", "b178-review-meaning-regressions.json")
start = source.index("print(json.dumps(")
source = source[:start] + '''print(json.dumps({"pairs": pairs, "fullDraws": 800, "partialDraws": 400,
    "directions": [{"target": row["target"], "forbidden": row["forbidden"],
                    "beforeReachable": row["initialTierContainedPair"],
                    "newCutoffLabels": row["newAtPrintedCutoff"]} for row in rows]}, ensure_ascii=False))
'''
exec(compile(source, str(files / "b178-review-meaning-effective.py"), "exec"))
