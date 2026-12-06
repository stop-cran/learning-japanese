"""Audit only the appended confirmation turn of an original B202 reviewer."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B193", "B202"), ("b193", "b202"),
    ("28c158bf2457baf879afb04a6f53503d4e0aa381", "92667b1f6e4b3459db0bc38f0417984b0c548886"),
    ("8ba3a1ad64cc448acb7ff63fc13d269ecc00b712", "02e92033219e8703616b1aa7d8e0fde3e32565da"),
    ('"b202-packet-"', '"b202-mechanical-"'), ('"b202-sources-"', '"b202-packet-"'),
    ('"b202-render-confirmation"', '"b202-confirm-render-final"'),
    ('"b202-scroll-confirmation"', '"b202-confirm-scroll-final"'),
    ("args=parser.parse_args()",
     'parser.add_argument("--after-receipt", type=Path)\nargs=parser.parse_args()\nassert args.confirmation'),
    ('expected=["overview.txt","learner.diff"]',
     'expected=["overview.txt","learner.diff",*(k for k in inventory if k.startswith("revised-"))]'),
):
    assert before in source, before
    source = source.replace(before, after)
source = source.replace(
    '("semantic",semantic),("scroll",scroll)',
    '("semantic",semantic),("scroll",scroll),'
    '("initialSources",files/"b202-packet-92667b1f6e4b"),'
    '("currentMechanical",files/"b202-confirm-mechanical-02e92033219e")',
)
before = "    log=log[offset:]"
assert source.count(before) == 1
source = source.replace(before, '''    original_review_offset = offset
    original_review_digest = prior_digest
    if args.after_receipt:
        previous_raw = args.after_receipt.read_bytes()
        previous = json.loads(previous_raw)
        assert previous["sessionId"] == args.session and previous["facet"] == args.facet
        assert previous["snapshot"] == "02e92033219e8703616b1aa7d8e0fde3e32565da"
        start = previous["initialEventPrefixBytes"]
        end = start + previous["eventBytes"]
        assert digest(log[:start]) == previous["initialEventPrefixSha256"]
        assert digest(log[start:end]) == previous["eventSha256"]
        offset = end
        prior_digest = digest(log[:offset])
    log=log[offset:]''')
source = source.replace(
    'if args.confirmation: info.update',
    '''info["toolSurfaceModels"] = dict(Counter(e["data"].get("model") for e in events if e["type"]=="session.tool_baseline"))
info["toolExecutionStartModels"] = dict(Counter(e["data"].get("model") for e in events if e["type"]=="tool.execution_start"))
info["modelProvenanceLimit"] = "Launch selection, tool-surface, tool-execution-start and actual response labels are separate; no undisclosed backend dispatch identity is inferred."
if args.after_receipt:
    info["precedingReceipt"] = {"path": str(args.after_receipt), "sha256": digest(previous_raw)}
    info["originalReviewPrefixBytes"] = original_review_offset
    info["originalReviewPrefixSha256"] = original_review_digest
    info["prefixFieldScope"] = "initialEventPrefix identifies all preceding events, including the preserved first confirmation; this receipt audits only the subsequent addendum."
if args.confirmation: info.update''',
)
before = 'out.mkdir(exist_ok=True)'
assert source.count(before) == 1
source = source.replace(before, '''out.mkdir(exist_ok=True)
    if args.after_receipt:
        out = files / "b202-confirmation-addenda" / (args.facet + "-" + digest(log)[:12])
        out.mkdir(parents=True, exist_ok=True)''')
exec(compile(source, str(F / "b202-confirmation-receipt-effective.py"), "exec"))
