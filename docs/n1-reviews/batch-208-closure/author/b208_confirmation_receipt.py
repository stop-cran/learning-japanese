"""Audit only the confirmation segment against its newly assigned packet."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "1c4b43ec20bf4cf672aff57f9086c703fcd7511e")
source = source.replace("b208-packet-832e38bf9731", "b208-confirmation-1c4b43ec20bf")
source = source.replace("b208-mechanical-832e38bf9731", "b208-mechanical-v2-fa197b9370bb")
source = source.replace("b208-author-final-render", "b208-review-v5-render")
source = source.replace(
    'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]',
    '''expected = ["snapshot.txt", "changed-articles-01.txt", "changed-articles-02.txt",
            "changed-articles-03.txt", "learner-diff-01.txt", "learner-diff-02.txt",
            "article-bindings.json"]''',
)
source = source.replace('default="initial"', 'default="confirmation-v1"')
exec(compile(source, str(F / "b208-confirmation-receipt-effective.py"), "exec"))
