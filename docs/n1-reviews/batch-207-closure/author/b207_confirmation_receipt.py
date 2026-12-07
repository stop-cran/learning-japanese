"""Use the preserved receipt collector with the narrower confirmation sample."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace('F / "b207-packet-832e38bf9731"',
                        'F / "b207-confirmation-f25e5cbbf4d6"')
source = source.replace('    "render-final": F / "b207-author-final-render",',
                        '    "render-final": F / "b207-author-final-render",\n'
                        '    "render-corrected": F / "b207-review-v1-render",')
old = 'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]'
new = 'expected = ["snapshot.txt", "corrected-articles.txt", "learner.diff"]'
assert source.count(old) == 1
source = source.replace(old, new)
exec(compile(source, str(F / "b207-confirmation-receipt-effective.py"), "exec"))
