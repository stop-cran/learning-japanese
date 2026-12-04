"""Adapt the retained event audit to the single, all-facet maintenance reviewer."""
from pathlib import Path

f = Path(__file__).parent
source = (f / "b193_review_receipt.py").read_text("utf-8")
source = source.replace("b193", "issue72").replace("B193", "issue72")
source = source.replace("28c158bf2457baf879afb04a6f53503d4e0aa381", "3beafeb0a4cec1329794c5465416943a75e44b9a")
source = source.replace('choices=["correctness","consistency","comprehensibility"]', 'choices=["all-facets"]')
source = source.replace('"issue72-sources-"', '"issue72-review-"')
source = source.replace('"issue72-render-integrated"', '"issue72-render-3beafeb0a4ce"')
old = 'expected=["snapshot.txt",*(k for k in inventory if k.startswith(("common-","reused-","changed-")))]'
assert old in source
source = source.replace(old, '''expected=[
    "snapshot.txt","contract.txt","learner.diff",
    *(k for k in inventory if k.startswith(("articles-","comparisons-"))),
    "dictionary-families.xml","external-sources.json","header-invariants.json",
    "native-reading.json","meaning-quartets.tsv","starter-bounds.json","final-binding.json",
    "readability.json","render-results.json"]''')
exec(compile(source, "Issue 72 reviewer audit", "exec"))
