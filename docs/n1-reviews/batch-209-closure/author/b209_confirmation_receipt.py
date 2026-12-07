"""Collect confirmation provenance without mistaking old packet reads for new ones."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b209").replace("B207", "B209")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "f58b959706e0b96ab087a58c9a4fdfcde6e56e03")
start = source.index("zones = {")
end = source.index("\ninventory =", start)
source = source[:start] + '''zones = {
    "common": F / "b209-confirmation-f58b959706e0",
    "initial-common": F / "b209-packet-b844f9b66ce9",
    "initial-mechanical": F / "b209-mechanical-b844f9b66ce9",
    "render-current": F / "b209-review-corrected-v1-render",
    "render-carried": F / "b209-author-v2-render",
}''' + source[end:]
old = 'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]'
assert old in source
source = source.replace(old, 'expected = ["snapshot.txt", *sorted(n for n in inventory if n.startswith(("common-", "reused-")))]')
exec(compile(source, str(F / "b209-confirmation-receipt-effective.py"), "exec"))
