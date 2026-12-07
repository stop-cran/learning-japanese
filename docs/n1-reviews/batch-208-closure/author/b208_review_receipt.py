"""Collect only review reports and operational delivery/model evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "fa197b9370bb546a22e550997e9005304c63e038")
source = source.replace("b208-packet-832e38bf9731", "b208-packet-v2-fa197b9370bb")
source = source.replace("b208-mechanical-832e38bf9731", "b208-mechanical-v2-fa197b9370bb")
source = source.replace("b208-author-final-render", "b208-author-v4-render")
exec(compile(source, str(F / "b208-review-receipt-effective.py"), "exec"))
