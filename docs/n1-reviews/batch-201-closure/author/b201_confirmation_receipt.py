"""Audit B201 confirmation suffixes without changing initial reviewer receipts."""
import ast
import hashlib
import json
import sys
from pathlib import Path

F = Path(__file__).parent
packet = F / "b201-confirm-8097368be793"
assert hashlib.sha256((packet / "inventory.json").read_bytes()).hexdigest() == (
    "6e8d8e12848f6ebbd2a74cd52bbde35d337a6675003917f80858bf2d5aa151f5"
)
for name, row in json.loads((packet / "inventory.json").read_bytes()).items():
    assert hashlib.sha256((packet / name).read_bytes()).hexdigest() == row["sha256"], name
source = (F / "b193_review_receipt.py").read_text("utf-8")
for before, after in (
    ("b193", "b201"), ("B193", "B201"),
    ("28c158bf2457baf879afb04a6f53503d4e0aa381", "39c357fdff8467546d66eb18c2460b8c25e2408a"),
    ("8ba3a1ad64cc448acb7ff63fc13d269ecc00b712", "8097368be793bcc5cae0c26b7385e04311cdb265"),
    ('("b201-packet-"+snapshot[:12])', '("b201-mechanical-"+snapshot[:12])'),
    ('("b201-sources-"+snapshot[:12])', '("b201-packet-"+snapshot[:12])'),
    ('files/"b201-render-integrated"', 'files/"b201-render-labels"'),
    ('files/("b201-semantic-"+snapshot[:12])', 'files/"b201-render-dossier-labels"'),
    ('files/"b201-scroll-integrated"', 'files/"b201-scroll-labels"'),
    ('files/"b201-render-confirmation"', 'files/"b201-render-review-final"'),
    ('files/"b201-scroll-confirmation"',
     'files/"b201-scroll-review-final"\n    semantic=files/"b201-render-dossier-review-final"'),
):
    assert before in source, before
    source = source.replace(before, after)
anchor = '    expected=["overview.txt","learner.diff"]'
assert source.count(anchor) == 1
source = source.replace(anchor, '''    expected=["overview.txt","inventory.json","learner.diff",
              "original-"+args.facet+".txt",
              *(name for name in inventory if name.startswith("articles-"))]
    if args.facet in ("correctness", "consistency"):
        expected += [name for name in inventory if name.startswith((
            "families-", "counterparts-", "character-sources-", "headed-evidence-", "source-bindings-"))]
    if args.facet == "consistency":
        expected += ["evidence-summary.txt", *(name for name in inventory if name.startswith((
            "label-delta-", "label-bindings-", "new-role-labels-", "new-role-vectors-")))]
    if args.facet == "comprehensibility":
        expected += [name for name in inventory if name.startswith("render-binding-")]
''')
assert "--confirmation" in sys.argv
ast.parse(source)
exec(compile(source, str(F / "b201-confirmation-receipt-effective.py"), "exec"))
