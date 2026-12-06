"""Audit bounded confirmations at the corrected revision without rewriting initial receipts."""
from pathlib import Path

F = Path(__file__).parent
adapter = (F / "b206_segment_receipt.py").read_text("utf-8")
marker = 'exec(compile(source, str(F / "b206-review-segment-effective.py"), "exec"))'
assert adapter.count(marker) == 1
adapter = adapter.replace(marker, 'globals()["confirmation_source"] = source')
namespace = {"__file__": str(F / "b206_segment_receipt.py")}
exec(compile(adapter, str(F / "b206-confirmation-capture.py"), "exec"), namespace)
source = namespace["confirmation_source"]


def replace(before, after):
    global source
    assert source.count(before) == 1, before
    source = source.replace(before, after)


replace('snapshot="27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"',
        'snapshot="b53d172f397de43874395f39146358922d5bb5d0"')
replace('packet=files/("b206-packet-"+snapshot[:12])',
        'packet=files/("b206-confirm-"+snapshot[:12])')
replace('supplement=files/("b206-mechanical-"+snapshot[:12])',
        'supplement=files/"b206-mechanical-27f0c05ca057"')
replace('render=files/"b206-author-v3-render"', 'render=files/"b206-review-v1-render"')
replace('scroll=files/"b206-author-v3-render"', 'scroll=files/"b206-review-v1-render"')
replace('prior["snapshot"] == snapshot',
        'prior["snapshot"] in ("27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e", snapshot)')
replace("expected=[]", """expected=["learner.diff"] if args.facet=="correctness" else [
    "snapshot.txt", "learner.diff", "articles-01.txt", "revision-bindings.json"]
""")
replace(
    "if args.save:",
    """info["observedUsageModels"]=dict(Counter(
    e["data"]["usage"].get("model") for e in events if e["type"]=="session.usage_record"))
info["requestedContextFiles"]=["snapshot.txt","learner.diff","articles-01.txt","revision-bindings.json"]
info["confirmationScopeLimit"]=(
    "The correctness reviewer explicitly used the complete actual diff plus a targeted grep, "
    "carrying the previously complete article/source reads; no fresh full packet read is credited. "
    "Other facets have the four context files as the bounded common sample. "
    "The writer adjudicates the stated scope rather than converting missing views into reads.")
if args.save:""",
)
exec(compile(source, str(F / "b206-confirmation-receipt-effective.py"), "exec"))
