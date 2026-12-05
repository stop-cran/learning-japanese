"""Audit only the correction turn after each preserved initial-review event prefix."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
source = source.replace("B193", "B198").replace("b193", "b198")
source = source.replace("28c158bf2457baf879afb04a6f53503d4e0aa381",
                        "181eda62b441b4be3b8df5c191a7a81acfed2cc5")
source = source.replace("8ba3a1ad64cc448acb7ff63fc13d269ecc00b712",
                        "1130763336f5cbbfbf25dd0e549e160672cb5e23")
source = source.replace('"b198-packet-"', '"b198-mechanical-"')
source = source.replace('"b198-sources-"', '"b198-packet-"')
source = source.replace("b198-render-integrated", "b198-render-author-round-1")
source = source.replace("b198-scroll-integrated", "b198-scroll-author-round-1")
source = source.replace("b198-render-confirmation", "b198-render-review-fixes")
source = source.replace("b198-scroll-confirmation", "b198-scroll-review-fixes")
source = source.replace("args=parser.parse_args()",
                        "args=parser.parse_args()\nassert args.confirmation")
needle = 'initialfile,=(files/"b198-review-runs").glob(args.facet+"-*-receipt.json")'
assert source.count(needle) == 1
source = source.replace(needle, '''initialfiles={
        "correctness":"correctness-57cd81e3492c-receipt.json",
        "consistency":"consistency-dd3206202bd6-receipt.json",
        "comprehensibility":"comprehensibility-4bfbc4618933-receipt.json",
    }
    initialfile=files/"b198-review-runs"/initialfiles[args.facet]''')
needle = 'expected=["overview.txt","learner.diff"]'
assert source.count(needle) == 1
source = source.replace(needle, '''expected=[
        "overview.txt","learner.diff","original-"+args.facet+".txt",
        "selector-binding.json","evidence-summary.txt","correction-hypotheses.txt",
        *(name for name in inventory if name.startswith("articles-")),
    ]
    if args.facet=="correctness":
        expected += ["original-correctness-erratum.txt",
                     *(name for name in inventory if name.startswith(("families-","counterparts-")))]
    elif args.facet=="consistency":
        expected += ["source-record.diff","new-kanji-choices.json","all-pair-summary.json",
                     "word-meaning-delta.json",
                     "metadata-delta.json","manifest.json","package-check.txt",
                     *(name for name in inventory if name.startswith(
                         ("source-record-","counterparts-","families-","new-word-labels-")))]
    else:
        expected += ["render-binding.json"]''')
needle = 'events=[json.loads(line) for line in log.splitlines() if line.strip()]'
assert source.count(needle) == 1
source = source.replace(needle, '''if args.facet=="consistency":
    supplement=files/"b198-confirm-supplement-1130763336f5"
    extra_inventory=json.loads((supplement/"inventory.json").read_bytes())
''' + needle)
needle = 'max_calls=max([len(e["data"].get("toolRequests",[])) for e in messages],default=0)'
assert source.count(needle) == 1
source = source.replace(needle, '''if args.facet=="consistency":
    for name,row in extra_inventory.items():
        label="supplement/"+name
        assert sources.get(label)==row["sha256"], ("Supplement not delivered",name)
        missing=sorted(set(range(1,row["lines"]+1))-seen.get(label,set()))
        if missing: missed[label]=missing
''' + needle)
exec(compile(source, str(F / "b198-confirmation-receipt-effective.py"), "exec"))
