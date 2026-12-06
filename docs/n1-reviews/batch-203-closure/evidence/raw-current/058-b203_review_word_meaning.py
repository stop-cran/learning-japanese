"""Re-run the retained port with precise partial-pool option-count terminology."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
original = F / "b203-author-final-word-meaning-effective.py"
source = original.read_text("utf-8")
replacements = {
    '"""Check the five corrected direct pairs and bounded fallback effects."""':
        '"""Check seven direct pairs, distinguishing three-choice questions from four-choice availability."""',
    '"pool": sorted(names), "beforeDrawable": True, "afterDrawable": False,':
        '"pool": sorted(names), "beforeFourOptionAvailable": True, "afterFourOptionAvailable": False,\n'
        '                        "beforeTotalChoices": 4, "afterTotalChoices": 3,',
    '        for seed in range(100):\n'
    '            assert forbidden not in sampled(new_pool, target, seed, expected_count=2)':
        '        for seed in range(100):\n'
        '            assert forbidden in sampled(old_pool, target, seed, expected_count=3)\n'
        '            assert forbidden not in sampled(new_pool, target, seed, expected_count=2)',
    '"B203 author draft; snapshot bound by review packet"':
        '"B203 review follow-up; exact current manifest bound below"',
    '"sampledPartialPoolDraws": 200 * len(pairs)':
        '"sampledPartialPoolDraws": 400 * len(pairs)',
}
for before, after in replacements.items():
    assert source.count(before) == 1, before
    source = source.replace(before, after)
assert source.count("b203-author-final-meaning-regressions.json") == 2
source = source.replace("b203-author-final-meaning-regressions.json", "b203-review-meaning-regressions.json")
effective = F / "b203-review-word-meaning-effective-v2.py"
output = F / "b203-review-meaning-regressions.json"
assert not effective.exists() and not output.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
record = json.loads(output.read_bytes())
assert len(record["partialPoolChecks"]) == 14
for row in record["partialPoolChecks"]:
    assert "beforeDrawable" not in row and "afterDrawable" not in row
    assert row["beforeFourOptionAvailable"] and not row["afterFourOptionAvailable"]
    assert row["beforeTotalChoices"] == 4 and row["afterTotalChoices"] == 3
    assert row["afterWrongChoices"] == 2 and row["excludedChoiceNotRestoredToFillSlots"]
manifest_raw = (Path.cwd() / "manifest.json").read_bytes()
record.update({
    "contentVersion": json.loads(manifest_raw)["contentVersion"],
    "manifestSha256": hashlib.sha256(manifest_raw).hexdigest(),
    "originalHelperSha256": hashlib.sha256(original.read_bytes()).hexdigest(),
    "effectiveHelperSha256": hashlib.sha256(effective.read_bytes()).hexdigest(),
    "originalOutputPreservedSha256": hashlib.sha256(
        (F / "b203-author-final-meaning-regressions.json").read_bytes()).hexdigest(),
    "sampledPartialBeforeAndAfterDraws": 2800,
    "execution": "Run through b171_legacy_check.py, which binds n1lib to this worktree and verifies the continuation JMdict pin. The first direct invocation failed at import before corpus evaluation; its effective script is preserved separately.",
    "terminologyCorrection": "A partial pool returns two wrong choices plus the correct choice. Four-choice availability is false, not question availability. WordQuizViewModel displays the returned list without a four-option minimum.",
})
output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"partialRows": 14, "afterTotalChoices": 3,
                  "partialBeforeAndAfterDraws": 2800, "sha256": hashlib.sha256(output.read_bytes()).hexdigest()}))
