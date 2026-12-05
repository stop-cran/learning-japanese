"""Require both orthographic cues in actual EN/RU-UI prompt results."""
import argparse
import json
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("report", type=Path)
p.add_argument("commit")
p.add_argument("--stage", default="published")
a = p.parse_args()
report = json.loads(a.report.read_bytes())
actual_commit = report["inputs"][a.stage]["commit"] if "inputs" in report else report["commit"]
assert actual_commit == a.commit
stage = report["stages"][a.stage]
print(f"Actual {a.stage} prompt cues: {stage['correctHints']}/4 at {a.commit}", flush=True)
assert stage["correctHints"] == 4 and len(stage["hints"]) == 4, "Both spelling cues are required in both UI locales"
assert all(row["correctCue"] for row in stage["hints"])
expected = {"搾る": "扌", "絞る": "糸"}
assert {(row["locale"], row["word"]) for row in stage["hints"]} == {
    (locale, word) for locale in ("en", "ru") for word in expected}
for row in stage["hints"]:
    labels = row["hint"].split(" · ")
    assert labels.count(expected[row["word"]]) == 1
    assert not (set(labels) & (set(expected.values()) - {expected[row["word"]]}))
if "inputs" in report:
    before, after = report["stages"]["before"], report["stages"]["after"]
    assert len(before["grades"]) == 6 and before["grades"] == after["grades"]
    assert before["directedScoresChecked"] == after["directedScoresChecked"] == 4 * report["wordArticles"] - 6
    assert before["optionDigest144"] == after["optionDigest144"]
