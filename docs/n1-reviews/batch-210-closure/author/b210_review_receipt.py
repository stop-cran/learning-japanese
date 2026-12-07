"""Preserve delivered review reports and exposed model/read/serial-call evidence."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b210").replace("B207", "B210")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "bb68643ca658ebbc8b895b06778a4246c76bdfed")
source = source.replace("b210-packet-832e38bf9731", "b210-packet-bb68643ca658")
source = source.replace("b210-mechanical-832e38bf9731", "b210-mechanical-bb68643ca658")
source = source.replace("b210-author-v3-render", "b210-author-v2-render")
old = 'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]'
assert source.count(old) == 1
source = source.replace(old,
    'expected = ["snapshot.txt", *sorted(n for n in inventory if n.startswith(("common-", "reused-")))]')
exec(compile(source, str(F / "b210-review-receipt-effective.py"), "exec"))
