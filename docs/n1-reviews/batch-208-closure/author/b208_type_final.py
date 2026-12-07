"""Assert the two intended grading changes and all 29 retained Type controls."""
from pathlib import Path
import re
import sys

F = Path(__file__).parent
label = sys.argv[1]
assert re.fullmatch("[a-z0-9-]+", label)
wrapper = (F / "b208_type_review_initial.py").read_text("utf-8")
anchor = 'exec(compile(source, str(F / "b208-type-review-initial-effective.py"), "exec"))'
assert wrapper.count(anchor) == 1
setup = r'''
source = source.replace('"b208-native-type-review-initial"', '"b208-native-type-final-' + label + '"')
assert source.count(', "俊彦": "End with 彦"') == 1
source = source.replace(', "俊彦": "End with 彦"', '')
source = source.replace("only five installed hints", "only four installed hints")
source = source.replace('"unchangedGrading": True,', '"unchangedByFourHints": True, "changesFromInitial": grading_changes,')
source = source.replace(
    "RECORDED: 31 initial Type inputs with and without five hints. Grade equality is mechanical evidence, not approval of the rejected alternatives.",
    "PASS: 31 Type inputs; only 俊彦→俊足 (Alternative) and 俊彦→しゅんそく (KanaOnly) changed grading. Four hints leave grading unchanged.")
marker = 'save(OUT / "report.json", {'
assert source.count(marker) == 1
checks = """
initial_path = F / "b208-native-type-review-initial" / "installed.json"
initial = json.loads(initial_path.read_bytes())
assert initial["contentVersion"] == "8d4d521d814c8152"
assert initial["manifestSha256"] == "d0ef2bf9b9fe9a2284ddadd912adfa82bd36dae2b5ddfe07dae41211b4ce224b"
changes = {
    ("俊彦", "俊足"): ("Alternative", "俊足"),
    ("俊彦", "しゅんそく"): ("KanaOnly", "俊足"),
}
grading_changes = []
for old, new in zip(initial["cases"], observed["installed"], strict=True):
    pair = (old["head"], old["typed"])
    expected = dict(old)
    if old["head"] == "俊彦":
        expected["hint"] = None
    if pair in changes:
        expected["verdict"], expected["matched"] = changes[pair]
        assert old["verdict"] == "Wrong"
        grading_changes.append({"head": pair[0], "typed": pair[1],
                                "before": old["verdict"], "after": expected["verdict"],
                                "matched": expected["matched"]})
    assert new == expected, (old, new, expected)
assert len(grading_changes) == 2 and len(observed["installed"]) == 31
save(OUT / "grading-delta.json", {
    "initialEvidenceSha256": sha(initial_path.read_bytes()),
    "changes": grading_changes, "unchangedGrades": 29,
    "limits": "Core parser/grader behavior, not UI rendering or exhaustive semantic prompt uniqueness."
})
"""
source = source.replace(marker, checks + "\n" + marker)
exec(compile(source, str(F / "b208-type-final-effective.py"), "exec"))
'''
exec(compile(wrapper.replace(anchor, setup), str(F / "b208-type-final-adapter.py"), "exec"))
