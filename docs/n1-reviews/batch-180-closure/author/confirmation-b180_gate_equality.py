"""Verify exactly the two review-stage quiz-list changes against initial gates."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent


def compare_initial():
    rows = []
    for name in ("quiz_safety", "reading_exposure", "reading_options", "lint", "meta_scan", "word_quiz"):
        old = (files / "b180-gates-review" / (name + ".txt")).read_bytes()
        new = (files / "b180-gates-review-fixes" / (name + ".txt")).read_bytes()
        expected = old.decode("utf-8").replace("\r\n", "\n")
        changes = []
        if name == "word_quiz":
            changes = [
                ('quiz_exclusions (5): 徐々に "gradually; by degrees"; だんだん "gradually"; ようやく "finally; barely; gradually"; じんわり "gradually; in a slow, spreading way"; ぼちぼち "gradually or at an unhurried pace"',
                 'quiz_exclusions (6): 徐々に "gradually; by degrees"; だんだん "gradually"; ようやく "finally; barely; gradually"; じんわり "gradually; in a slow, spreading way"; ぼちぼち "gradually or at an unhurried pace"; 着々 "steadily; step by step"'),
                ("scored slots needed: 3; last-slot score 5; 0 candidates above it, 96 tie at it",
                 "scored slots needed: 3; last-slot score 5; 0 candidates above it, 95 tie at it"),
                ('  5  着々 (ちゃくちゃく) "steadily; step by step"  shared tags=[kango, adverb]\n', ""),
                ('quiz_exclusions (3): 悩む "be troubled; worry"; 心配 "worry; concern"; 不安 "anxiety; uneasiness"',
                 'quiz_exclusions (4): 悩む "be troubled; worry"; 心配 "worry; concern"; 不安 "anxiety; uneasiness"; 憂慮 "anxiety; concern; fear"'),
                ("### meaning quizzes: 1556 (target, drawable listed word) pairs",
                 "### meaning quizzes: 1555 (target, drawable listed word) pairs"),
                ('  漸次 (ぜんじ) "gradually; incrementally"  shown for  着々 (ちゃくちゃく) "steadily; step by step"  [score 5, tie of 81]\n', ""),
            ]
        else:
            assert old == new, name
        for before, after in changes:
            assert expected.count(before) == 1, (name, before)
            expected = expected.replace(before, after)
        assert expected == new.decode("utf-8").replace("\r\n", "\n"), name
        rows.append({
            "output": name, "initialSha256": hashlib.sha256(old).hexdigest(),
            "correctedSha256": hashlib.sha256(new).hexdigest(),
            "comparison": "Only two explicit word exclusions; 漸次/着々 removed from both modeled directions."
            if name == "word_quiz" else "byte-identical",
        })
    return rows


if __name__ == "__main__":
    print(json.dumps(compare_initial(), ensure_ascii=False, indent=2))
