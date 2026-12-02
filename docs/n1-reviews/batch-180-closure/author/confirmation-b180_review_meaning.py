"""Check both new direct pairs against actual initial metadata, not a counterfactual."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b178_review_meaning.py").read_text("utf-8")
source = source.replace("b178", "b180")
source = source.replace('pairs = [("浸る", "凝る"), ("浸す", "沈める")]',
                        'pairs = [("漸次", "着々"), ("煩う", "憂慮")]')
source = source.replace('assert all(not row["newAtPrintedCutoff"] for row in rows), rows',
                        'assert all(row["symmetricExclusionConfirmed"] for row in rows)')
exec(compile(source, str(files / "b180-review-meaning-adapter.py"), "exec"))
