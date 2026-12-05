"""Reproduce the missing exhibition-label guard using real candidate headers."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_review_pair_regression.py").read_text("utf-8")
source = source.replace("b198", "b199").replace("B198", "B199")
source = source.replace("181eda62b441b4be3b8df5c191a7a81acfed2cc5",
                        "a889f372d60b56792c7d8e768c6448e7d799aaf5")
source = source.replace('choices=["press", "dispute", "viewing"]', 'choices=["exhibition"]')
start, end = source.index("CASES = {"), source.index("\nrecords = {}")
source = source[:start] + (
    'CASES = {"exhibition": ("words", "陳列", "展覧会", ["カメラ", "ホテル"])}'
) + source[end:]
start, end = source.index("    def test_press("), source.index("\n\nsuite =")
source = source[:start] + (
    '    def test_exhibition(self):\n        self.assert_pair_safe("exhibition")\n'
) + source[end:]
source = source.replace(
    "Viewing is an additional author-proposed conservative broad-label guard, "
    "not a claim that 閲覧 and 視聴 are freely interchangeable.",
    "The exhibition-label overlap is supported by the ordinary sense in pinned "
    "JMdict 1432210 and the actual 展覧会 display title; a direct guard does not "
    "make the Japanese activity and event nouns freely interchangeable.",
)
exec(compile(source, str(F / "b199-review-pair-regression-effective.py"), "exec"))
