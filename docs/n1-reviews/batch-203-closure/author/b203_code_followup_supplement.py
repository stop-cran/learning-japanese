"""Reuse the sealed-segment usage/delivery supplement for the code-only packet."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203_extra_review_receipt.py").read_text("utf-8")
before = 'exec(compile(source, str(F / "b203-extra-review-receipt-effective.py"), "exec"))'
assert source.count(before) == 1
source = source.replace(before, '''before='packet = F / ("b203-packet-" + receipt["snapshot"][:12])'
assert source.count(before)==1
source=source.replace(before,'packet = F / receipt["packet"]')
exec(compile(source, str(F / "b203-code-followup-supplement-effective.py"), "exec"))''')
exec(compile(source, str(F / "b203-code-followup-supplement-adapter.py"), "exec"))
