"""Add auditable coverage of the separate post-initial policy packet."""
from pathlib import Path

F = Path(__file__).parent
outer = (F / "b210_review_receipt_v2.py").read_text("utf-8")
old = 'exec(compile(source, str(F / "b210-review-receipt-v2-effective.py"), "exec"))'
new = '''source = source.replace("zones = {", 'zones = {\\\\n    "policy": F / "b210-policy-reconciliation-bb68643ca658",', 1)
exec(compile(source, str(F / "b210-review-policy-receipt-effective.py"), "exec"))'''
assert outer.count(old) == 1
exec(compile(outer.replace(old, new), str(F / "b210-policy-receipt-loader.py"), "exec"))
