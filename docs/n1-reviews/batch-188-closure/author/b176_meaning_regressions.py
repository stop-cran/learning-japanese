"""Test every authored B176 direct word pair against a named counterfactual."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_meaning_regressions.py").read_text("utf-8").replace("b173", "b176")
old = 'initial = json.loads((files / "b176-panel-state.json").read_bytes())["snapshot"]'
assert source.count(old) == 1
source = source.replace(old, '''initial = "Counterfactual current tree with only the eleven new words' direct exclusions removed; never a published snapshot."
ledger = json.loads((root / "docs/n1-sources/batch-176-progress.json").read_bytes())
new = {r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]}''')
start = source.index("pairs = [")
end = source.index("\nsource = root", start)
source = source[:start] + '''pairs = sorted({tuple(sorted((row["word"], other))) for row in ledger["wordQuizAudit"]["directExclusions"] for other in row["exclude"]})''' + source[end:]
start = source.index("for a, _ in pairs:")
end = source.index("\n\ndef summary", start)
source = source[:start] + '''for word in new:
    before[word]["excl"] = []
''' + source[end:]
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
source = source.replace('"sampledBeforeAndAfterDraws": 2000', '"sampledBeforeAndAfterDraws": 400 * len(pairs)')
source = source.replace('"correctedTree": "uncommitted review corrections; snapshot bound by confirmation packet"',
                        '"correctedTree": "B176 author draft; snapshot bound by review packet"')
start = source.index("print(json.dumps(")
source = source[:start] + '''print(json.dumps({"pairs": len(pairs), "directionalPartialChecks": len(partial),
                  "sampledFullPoolDraws": 400 * len(pairs), "sampledPartialPoolDraws": 200 * len(pairs),
                  "output": str(files / "b176-meaning-regressions.json")}))
'''
exec(compile(source, str(files / "b176-meaning-regressions-effective.py"), "exec"))
