"""Audit one all-facet review using actual events and returned file extents."""
from pathlib import Path

f = Path(__file__).parent
source = (f / "b193_review_receipt.py").read_text("utf-8")
source = source.replace("b193", "issue73").replace("B193", "issue73")
source = source.replace("28c158bf2457baf879afb04a6f53503d4e0aa381", "997ddde7f05d2de8765e5b4a00e6e5f1abfb4ce2")
source = source.replace('choices=["correctness","consistency","comprehensibility"]', 'choices=["all-facets"]')
source = source.replace('"issue73-sources-"', '"issue73-review-"')
source = source.replace('"issue73-render-integrated"', '"issue73-render-997ddde7f05d"')
old = 'expected=["snapshot.txt",*(k for k in inventory if k.startswith(("common-","reused-","changed-")))]'
assert old in source
source = source.replace(old, "expected=list(inventory)")
exec(compile(source, "Issue 73 reviewer audit", "exec"))
images = {row["source"] for row in info["views"] if row.get("image")}
assert images == {f"render/{viewport}-{i:02}.png" for viewport in ("desktop", "mobile") for i in range(2)}, images
assert not info["commonMissing"] and not info["overlappingCalls"]
assert info["maxCallsPerResponse"] == 1
assert all(row["success"] for row in info["timings"])
