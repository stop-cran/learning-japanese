"""Compare the actual initial and corrected B190 word-selector corpora."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b186_meaning_delta.py").read_text("utf-8")
source = source.replace("b186", "b190").replace("B186", "B190").replace("batch-186", "batch-190")


def replace(before, after):
    global source
    assert source.count(before) == 1, (source.count(before), before)
    source = source.replace(before, after, 1)


replace(
    'assert pairs == [["紛れる", "溶け込む"], ["紛れる", "浸る"],\n'
    '                 ["紛れる", "凝る"], ["紛糾", "対立"]]',
    'assert pairs == [["藩主", "諸侯"], ["衰える", "しぼむ"]]')
replace('== {"紛れる", "紛糾"}', '== {"藩主", "衰える"}')
replace('for word in ("紛れる", "紛糾"):', 'for word in ("藩主", "衰える"):')
replace(
    '        old_count = new_count = old_partial = new_partial = 0',
    '        old_tier, new_tier = summary(before, target), summary(current, target)\n'
    '        assert forbidden not in new_tier\n'
    '        old_sample, new_sample = set(), set()\n'
    '        old_count = new_count = old_partial = new_partial = 0')
replace(
    '            old_count += forbidden in sampled(before, target, seed)\n'
    '            new_count += forbidden in sampled(current, target, seed)',
    '            old_draw, new_draw = sampled(before, target, seed), sampled(current, target, seed)\n'
    '            old_sample.update(old_draw)\n'
    '            new_sample.update(new_draw)\n'
    '            old_count += forbidden in old_draw\n'
    '            new_count += forbidden in new_draw')
replace(
    '        rows.append({',
    '        label = lambda word: {"word": word, "title": current[word]["title"]}\n'
    '        rows.append({')
replace(
    '            "remainingWrongChoices": 2, "excludedChoiceNeverRestored": True,',
    '            "remainingWrongChoices": 2, "excludedChoiceNeverRestored": True,\n'
    '            "initialTierContainedPair": forbidden in old_tier,\n'
    '            "currentModeledTier": [label(w) for w in sorted(new_tier)],\n'
    '            "newAtPrintedCutoff": [label(w) for w in sorted(new_tier - old_tier)],\n'
    '            "newSampledLabels": [label(w) for w in sorted(new_sample - old_sample)],\n'
    '            "sampledOutsidePrintedTier": [label(w) for w in sorted(new_sample - new_tier)],')
replace('"fullPoolDraws": 1600, "partialPoolDraws": 1600',
        '"fullPoolDraws": 800, "partialPoolDraws": 800')
source = source.replace("four direct meaning pairs", "two direct meaning pairs")
effective = files / "b190-meaning-delta-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
