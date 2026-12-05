"""Audit one initial B202 review's actual response models and delivered ranges."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B193", "B202"), ("b193", "b202"),
    ("28c158bf2457baf879afb04a6f53503d4e0aa381", "92667b1f6e4b3459db0bc38f0417984b0c548886"),
    ('"b202-packet-"', '"b202-mechanical-"'), ('"b202-sources-"', '"b202-packet-"'),
    ("args=parser.parse_args()", "args=parser.parse_args()\nassert not args.confirmation, 'Use a separately bound confirmation adapter'"),
):
    assert before in source, before
    source = source.replace(before, after)
source = source.replace(
    '("semantic",semantic),("scroll",scroll)',
    '("semantic",semantic),("scroll",scroll),("tiles",files/"b202-render-integrated-tiles")',
)
source = source.replace(
    'if args.confirmation: info.update',
    '''info["toolSurfaceModels"] = dict(Counter(e["data"].get("model") for e in events if e["type"]=="session.tool_baseline"))
info["toolExecutionStartModels"] = dict(Counter(e["data"].get("model") for e in events if e["type"]=="tool.execution_start"))
info["modelProvenanceLimit"] = "Launch selection, tool-surface, tool-execution-start and actual assistant-response labels are recorded separately. No undisclosed backend dispatch identity is inferred."
if args.confirmation: info.update''',
)
exec(compile(source, str(F / "b202-review-receipt-effective.py"), "exec"))
