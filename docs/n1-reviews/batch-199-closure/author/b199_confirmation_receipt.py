"""Audit each confirmation suffix without rewriting the original review or erratum."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
source = source.replace("B193", "B199").replace("b193", "b199")
source = source.replace("28c158bf2457baf879afb04a6f53503d4e0aa381",
                        "a889f372d60b56792c7d8e768c6448e7d799aaf5")
source = source.replace("8ba3a1ad64cc448acb7ff63fc13d269ecc00b712",
                        "f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7")
source = source.replace('"b199-packet-"', '"b199-mechanical-"')
source = source.replace('"b199-sources-"', '"b199-packet-"')
source = source.replace("b199-render-integrated", "b199-render-author-final")
source = source.replace("b199-scroll-integrated", "b199-scroll-author-final")
source = source.replace("b199-render-confirmation", "b199-render-corrected")
source = source.replace("b199-scroll-confirmation", "b199-review-scroll")
source = source.replace('semantic=files/("b199-semantic-"+snapshot[:12])',
                        'semantic=files/"b199-evidence"')
source = source.replace('("semantic",semantic)', '("external",semantic)')
source = source.replace("args=parser.parse_args()",
                        "args=parser.parse_args()\nassert args.confirmation")
needle = 'initialfile,=(files/"b199-review-runs").glob(args.facet+"-*-receipt.json")'
assert source.count(needle) == 1
source = source.replace(needle, '''initialfiles={
        "correctness":"correctness-3277d8bebb69-receipt.json",
        "consistency":"consistency-2b56939ee49a-receipt.json",
        "comprehensibility":"comprehensibility-0faef71555d6-receipt.json",
    }
    initialfile=files/"b199-review-runs"/initialfiles[args.facet]''')
needle = 'expected=["overview.txt","learner.diff"]'
assert source.count(needle) == 1
source = source.replace(needle, '''expected=[
        "overview.txt","learner.diff","original-"+args.facet+".txt",
        "selector-binding.json","evidence-summary.txt","correction-hypotheses.txt",
        *(name for name in inventory if name.startswith("articles-")),
    ]
    if args.facet=="correctness":
        expected += ["original-correctness-erratum.txt","frozen-01.txt","private-source-access.json",
                     *(name for name in inventory if name.startswith(("families-","counterparts-")))]
    elif args.facet=="consistency":
        expected += ["source-record.diff","new-kanji-choices.json","new-word-label-index.json",
                     "all-pair-summary.json","pair-regression-compact.json","word-meaning-delta.json",
                     "base-census.json","metadata-delta.json","metadata-context.json",
                     "manifest.json","package-check.txt",
                     *(name for name in inventory if name.startswith(
                         ("source-record-","counterparts-","families-","new-word-labels-")))]
    else:
        expected += ["render-binding.json","readability-reconciliation.json"]''')
exec(compile(source, str(F / "b199-confirmation-receipt-effective.py"), "exec"))
