"""Collect additive final review segments, with facet-specific delivery requirements."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "905d3f665706fcb7c2172ce1d04af9e6022f32f0")
source = source.replace("b208-packet-832e38bf9731", "b208-confirmation-905d3f665706")
source = source.replace("b208-mechanical-832e38bf9731", "b208-mechanical-v2-fa197b9370bb")
source = source.replace('"render-final": F / "b208-author-final-render",', '''"render-final": F / "b208-glyph-render",
    "render-first-correction": F / "b208-review-v5-render",
    "render-v4": F / "b208-author-v4-render",
    "glyph-source": F / "b208-glyph-adjudication",''')
old = 'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]'
assert source.count(old) == 1
source = source.replace(old, '''expected = ["snapshot.txt", "inventory.json", "article-bindings.json"]
if args.facet == "correctness":
    expected += ["glyph-diff.txt", "glyph-articles-01.txt", "glyph-correction.json",
                 "official-pdf-source.json", "glyph-probe.json", "glyph-image-index.json",
                 "prior-correctness-confirmation.txt", "prior-correctness-report1-01.txt",
                 "review-families-01.txt", "dictionary-consolidation.json",
                 "type-publisher-observations.json", "scope-and-source-delta.json"]
else:
    expected += sorted(name for name in inventory if
                       name.startswith("changed-articles-") or name.startswith("learner-diff-"))
    expected += ["scope-and-source-delta.json"]
    if args.facet == "consistency":
        expected += ["dictionary-consolidation.json", "review-families-01.txt",
                     "type-report.json", "type-cases.json", "type-grading-delta.json",
                     "archive-delta.json", "signed-audit.txt", "diagnostic-results.json",
                     "legacy-lint.txt"]
    else:
        expected += ["glyph-correction.json", "official-pdf-source.json", "glyph-probe.json",
                     "glyph-image-index.json", "render-scope.json"]
''')
source = source.replace(
    'inventory[name]["lines"] + 1',
    '(inventory[name]["lines"] if name in inventory else len((zones["common"] / name).read_text("utf-8").splitlines())) + 1')
source = source.replace('default="initial"', 'default="confirmation-final"')
exec(compile(source, str(F / "b208-glyph-confirmation-receipt-effective.py"), "exec"))
