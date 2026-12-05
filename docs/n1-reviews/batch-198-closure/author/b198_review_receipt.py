"""Audit one designated initial B198 App reviewer without inferring read coverage."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b193_review_receipt.py").read_text("utf-8")
source = source.replace("B193", "B198").replace("b193", "b198")
source = source.replace("28c158bf2457baf879afb04a6f53503d4e0aa381",
                        "181eda62b441b4be3b8df5c191a7a81acfed2cc5")
source = source.replace('"b198-packet-"', '"b198-mechanical-"')
source = source.replace('"b198-sources-"', '"b198-packet-"')
source = source.replace("b198-render-integrated", "b198-render-author-round-1")
source = source.replace("b198-scroll-integrated", "b198-scroll-author-round-1")
source = source.replace("args=parser.parse_args()",
                        "args=parser.parse_args()\nassert not args.confirmation, 'Use a separately bound confirmation adapter'")
exec(compile(source, str(files / "b198-review-receipt-effective.py"), "exec"))
