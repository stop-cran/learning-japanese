"""Preserve one additive B206 review segment after an immutable prior receipt."""
from pathlib import Path

F = Path(__file__).parent
adapter = (F / "b206_review_receipt.py").read_text("utf-8")
outer = 'exec(compile(source, str(F / "b206-review-receipt-adapter.py"), "exec"))'
inner = 'exec(compile(source, str(F / "b206-review-receipt-effective.py"), "exec"))'
assert adapter.count(outer) == 1
adapter = adapter.replace(
    outer,
    f"source = source.replace({inner!r}, 'globals()[\"effective_source\"] = source')\n" + outer,
)
namespace = {"__file__": str(F / "b206_review_receipt.py")}
exec(compile(adapter, str(F / "b206-review-segment-capture.py"), "exec"), namespace)
source = namespace["effective_source"]


def replace(before, after):
    global source
    assert source.count(before) == 1, before
    source = source.replace(before, after)


replace(
    "args=parser.parse_args()",
    """parser.add_argument("--after", required=True)
parser.add_argument("--stage", required=True)
args=parser.parse_args()
assert args.stage and all(c in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in args.stage)
assert args.stage not in ("review", "confirmation")
""",
)
replace(
    "events=[json.loads(line) for line in log.splitlines() if line.strip()]",
    """prior_path=Path(args.after).resolve()
assert prior_path.is_relative_to(files.resolve())
prior_raw=prior_path.read_bytes()
prior=json.loads(prior_raw)
assert prior["sessionId"] == args.session and prior["snapshot"] == snapshot and prior["facet"] == args.facet
offset=prior.get("cumulativeEventBytes", prior["eventBytes"])
prefix_digest=prior.get("cumulativeEventSha256", prior["eventSha256"])
assert digest(log[:offset]) == prefix_digest, "The prior event prefix changed"
complete_digest=digest(log)
complete_bytes=len(log)
log=log[offset:]
assert log.strip(), "No additive review events"
expected=[]
events=[json.loads(line) for line in log.splitlines() if line.strip()]""",
)
replace(
    'out=files/("b206-confirmation-runs" if args.confirmation else "b206-review-runs")',
    'out=files/("b206-"+args.stage+"-runs")',
)
replace(
    "if args.save:",
    """info.update(
    stage=args.stage,
    priorReceipt=prior_path.relative_to(files.resolve()).as_posix(),
    priorReceiptSha256=digest(prior_raw),
    priorEventPrefixBytes=offset,
    priorEventPrefixSha256=prefix_digest,
    cumulativeEventBytes=complete_bytes,
    cumulativeEventSha256=complete_digest,
    scopeLimit="This receipt covers only the additive event segment. It does not replace the original report, transfer prior reads into this segment, or establish new full-scope review.",
    eventTypes=dict(Counter(e["type"] for e in events)),
)
if args.save:""",
)
exec(compile(source, str(F / "b206-review-segment-effective.py"), "exec"))
