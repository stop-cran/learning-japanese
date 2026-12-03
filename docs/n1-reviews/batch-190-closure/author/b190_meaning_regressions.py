"""Keep identical-label blocking distinct from the explicit exclusion guard."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_meaning_regressions.py").read_text("utf-8")
source = source.replace("b176", "b190").replace("B176", "B190").replace("batch-176", "batch-190")
source = source.replace("eleven new words", "eighteen new words")
before = '''        assert forbidden in summary(old_pool, target)
        assert namespace["excluded"](new_pool[target], new_pool[forbidden])
        for seed in range(100):
            assert forbidden not in sampled(new_pool, target, seed, expected_count=2)
        partial.append({"target": target, "forbidden": forbidden,
                        "pool": sorted(names), "beforeDrawable": True, "afterDrawable": False,
                        "afterWrongChoices": 2, "excludedChoiceNotRestoredToFillSlots": True})'''
after = '''        same_label = old_pool[target]["title"] == old_pool[forbidden]["title"]
        if not same_label:
            assert forbidden in summary(old_pool, target)
        assert namespace["excluded"](new_pool[target], new_pool[forbidden])
        for seed in range(100):
            old_draw = sampled(old_pool, target, seed, expected_count=2 if same_label else 3)
            assert (forbidden in old_draw) == (not same_label)
            assert forbidden not in sampled(new_pool, target, seed, expected_count=2)
        partial.append({"target": target, "forbidden": forbidden,
                        "pool": sorted(names), "beforeDrawable": not same_label,
                        "beforeBlockedByIdenticalTitle": same_label,
                        "beforeWrongChoices": 2 if same_label else 3,
                        "afterDrawable": False, "afterWrongChoices": 2,
                        "excludedChoiceNotRestoredToFillSlots": True})
assert {tuple(sorted((row["target"], row["forbidden"]))) for row in partial
        if row["beforeBlockedByIdenticalTitle"]} == {("バランス", "均衡")}
'''
assert source.count(before) == 1
source = source.replace(before, after)
source = source.replace(
    '"sampledPartialPoolDraws": 200 * len(pairs)',
    '"sampledBeforeAndAfterPartialPoolDraws": 400 * len(pairs)')
exec(compile(source, str(files / "b190-meaning-regressions-adapter.py"), "exec"))
