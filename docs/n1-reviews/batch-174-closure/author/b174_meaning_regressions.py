"""Check actual full-pool and supplementary partial-pool word exclusions."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_meaning_regressions.py").read_text("utf-8").replace("b173", "b174")
old = 'pairs = [("搭乗", "乗車"), ("搬送", "配達"), ("携帯", "電話"), ("控える", "こらえる"), ("控え", "代わり")]'
assert source.count(old) == 1
source = source.replace(old, 'pairs = [("旺盛", "健康"), ("擁護", "警備"), ("敢えて", "必ずしも"), ("敢えて", "別に"), ("敢えて", "大して")]')
needle = 'native = files / "b172-native-Words.kt"'
assert source.count(needle) == 1
source = source.replace(needle, '''
partial = []
for a, b in pairs:
    for target, forbidden in ((a, b), (b, a)):
        names = {target, forbidden, "カメラ", "ホテル", "タクシー"}
        old_pool = {w: before[w] for w in names}
        new_pool = {w: current[w] for w in names}
        old_tier = summary(old_pool, target)
        new_tier = summary(new_pool, target)
        assert forbidden in old_tier and forbidden not in new_tier
        for seed in range(100):
            assert forbidden not in sampled(new_pool, target, seed)
        partial.append({"target": target, "forbidden": forbidden,
                        "pool": sorted(names), "beforeDrawable": True, "afterDrawable": False})
''' + needle)
source = source.replace('"pairs": pairs, "targets": rows,', '"pairs": pairs, "targets": rows, "partialPoolChecks": partial,')
exec(compile(source, str(files / "b174-meaning-regressions-effective.py"), "exec"))
