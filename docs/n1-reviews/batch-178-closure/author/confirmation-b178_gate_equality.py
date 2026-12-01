"""Verify the complete diagnostic delta, including the two new exclusions."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent


def compare_initial():
    rows = []
    for name in ("quiz_safety", "reading_exposure", "reading_options", "lint", "meta_scan", "word_quiz"):
        initial = "b178-gates-word-corrected" if name == "word_quiz" else "b178-gates-corrected"
        old = (files / initial / (name + ".txt")).read_bytes()
        new = (files / "b178-gates-review-fixes" / (name + ".txt")).read_bytes()
        expected = old.decode("utf-8").replace("\r\n", "\n")
        if name == "word_quiz":
            changes = [
                ('quiz_exclusions (2): 浸る "be immersed; be absorbed in"; 漬ける "soak; pickle"',
                 'quiz_exclusions (3): 浸る "be immersed; be absorbed in"; 漬ける "soak; pickle"; 沈める "sink; submerge something"'),
                ('quiz_exclusions (2): 浸す "soak; immerse; moisten"; 漬ける "soak; pickle"',
                 'quiz_exclusions (3): 浸す "soak; immerse; moisten"; 漬ける "soak; pickle"; 凝る "become stiff; get absorbed"'),
                ('scored slots needed: 3; last-slot score 7; 0 candidates above it, 149 tie at it',
                 'scored slots needed: 3; last-slot score 7; 0 candidates above it, 148 tie at it'),
                ('scored slots needed: 3; last-slot score 7; 0 candidates above it, 116 tie at it',
                 'scored slots needed: 3; last-slot score 7; 0 candidates above it, 115 tie at it'),
                ('  7  沈める (しずめる) "sink; submerge something"  shared tags=[wago, verb, transitive]\n', ''),
                ('  7  凝る (こる) "become stiff; get absorbed"  shared tags=[wago, verb, intransitive]\n', ''),
                ('### meaning quizzes: 1691 (target, drawable listed word) pairs',
                 '### meaning quizzes: 1690 (target, drawable listed word) pairs'),
                ('  浸る (ひたる) "be immersed; be absorbed in"  shown for  凝る (こる) "become stiff; get absorbed"  [score 7, tie of 121]\n', ''),
            ]
            for before, after in changes:
                assert expected.count(before) == 1, before
                expected = expected.replace(before, after)
        else:
            assert old == new, name
        assert expected == new.decode("utf-8").replace("\r\n", "\n"), name
        rows.append({"output": name, "initialSha256": hashlib.sha256(old).hexdigest(),
                     "correctedSha256": hashlib.sha256(new).hexdigest(),
                     "comparison": "exact two-pair exclusion delta only" if name == "word_quiz" else "byte-identical"})
    return rows


if __name__ == "__main__":
    print(json.dumps(compare_initial(), ensure_ascii=False, indent=2))
