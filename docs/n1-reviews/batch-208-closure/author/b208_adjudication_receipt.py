"""Preserve the narrow F6/F7 disposition without changing the initial collector."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "fa197b9370bb546a22e550997e9005304c63e038")
source = source.replace("b208-packet-832e38bf9731", "b208-packet-v2-fa197b9370bb")
source = source.replace("b208-mechanical-832e38bf9731", "b208-mechanical-v2-fa197b9370bb")
source = source.replace("b208-author-final-render", "b208-author-v4-render")
source = source.replace(
    'and "verdict" in report.lower():',
    'and ("verdict" in report.lower() or report.startswith("**F6") and "**F7" in report):')
source = source.replace(
    'inventory = json.loads((zones["common"]',
    'zones["dictionary-recheck"] = F / "b208-review-dictionary"\ninventory = json.loads((zones["common"]')
exec(compile(source, str(F / "b208-adjudication-receipt-effective.py"), "exec"))
