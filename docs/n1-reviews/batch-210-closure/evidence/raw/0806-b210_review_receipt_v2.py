"""Also retain complete reports whose facet headings omit the word 'verdict'."""
from pathlib import Path

F = Path(__file__).parent
outer = (F / "b210_review_receipt.py").read_text("utf-8")
old = 'exec(compile(source, str(F / "b210-review-receipt-effective.py"), "exec"))'
assert outer.count(old) == 1
replacement = '''
for variable in ("report", "text"):
    old_filter = '"verdict" in ' + variable + '.lower()'
    assert source.count(old_filter) == 1
    new_filter = ('("verdict" in ' + variable + '.lower() or all(label in '
                  + variable + '.lower() for label in ("snapshot", "scope", "findings", "limits")))')
    source = source.replace(old_filter, new_filter)
source = source.replace('    "limits": [',
    '    "reportSelection": "Delivered substantive report with verdict wording or all Snapshot/Scope/Findings/Limits headings; original text retained unchanged.",\\n    "limits": [', 1)
exec(compile(source, str(F / "b210-review-receipt-v2-effective.py"), "exec"))
'''
exec(compile(outer.replace(old, replacement), str(F / "b210-review-receipt-v2-loader.py"), "exec"))
