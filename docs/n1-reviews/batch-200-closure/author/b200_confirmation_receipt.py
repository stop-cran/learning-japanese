"""Audit only the suffix after an immutable B200 initial-review receipt."""
from pathlib import Path
import ast
import sys

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
for before, after in (
    ("b193", "b200"), ("B193", "B200"),
    ("28c158bf2457baf879afb04a6f53503d4e0aa381", "98790369cb1f6a32d6b6d3f6b303dcd237744721"),
    ("8ba3a1ad64cc448acb7ff63fc13d269ecc00b712", "d303aac85af3c4d2481f60c7b2f8ac346e4b14e9"),
    ('("b200-packet-"+snapshot[:12])', '("b200-mechanical-"+snapshot[:12])'),
    ('("b200-sources-"+snapshot[:12])', '("b200-packet-"+snapshot[:12])'),
    ('files/"b200-render-integrated"', 'files/"b200-render-author-final"'),
    ('files/("b200-semantic-"+snapshot[:12])', 'files/"b200-render-dossier"'),
    ('files/"b200-scroll-integrated"', 'files/"b200-scroll-author-final"'),
    ('files/"b200-render-confirmation"', 'files/"b200-render-review-final"'),
):
    assert before in source, before
    source = source.replace(before, after)
anchor = '    expected=["overview.txt","learner.diff"]'
assert source.count(anchor) == 1
source = source.replace(anchor, '''    expected=["overview.txt","learner.diff",
              *(name for name in inventory if name.startswith("articles-"))]
    if args.facet in ("correctness", "consistency"):
        expected += ["evidence-summary.txt",
                     *(name for name in inventory if name.startswith((
                         "families-", "counterparts-", "character-source-", "source-bindings-")))]
    if args.facet == "consistency":
        expected += [name for name in inventory if name.startswith(("labels-頒布-", "labels-頻繁-"))]
''')
anchor = '[("sources",packet),("supplement",supplement),("render",render),("semantic",semantic),("scroll",scroll)]'
assert source.count(anchor) == 1
source = source.replace(anchor, anchor[:-1] +
                        ',("supply",files/"b200-supply-confirm-d303aac85af3")]')
assert "--confirmation" in sys.argv
ast.parse(source)
exec(compile(source, str(F / "b200-confirmation-receipt-effective.py"), "exec"))
