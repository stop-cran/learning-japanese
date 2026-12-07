"""Use the final-copy packet while retaining the existing receipt audit logic."""
from pathlib import Path

F = Path(__file__).parent
wrapper = (F / "b210_review_receipt_v4.py").read_text("utf-8")
marker = 'exec(compile(source, str(F / "b210-review-receipt-v4-effective.py"), "exec"))'
assert wrapper.count(marker) == 1
wrapper = wrapper.replace(marker, '''
source = source.replace('"common": F / "b210-packet-8e681945b0c7"',
                        '"common": F / "b210-final-confirmation-6069b8c18875"')
exec(compile(source, str(F / "b210-final-review-receipt-effective.py"), "exec"))
''')
exec(compile(wrapper, str(F / "b210-final-review-receipt-wrapper.py"), "exec"))
