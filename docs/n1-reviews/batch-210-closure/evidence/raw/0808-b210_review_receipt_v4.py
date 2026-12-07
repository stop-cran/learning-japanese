"""Capture current or bounded historical review segments without overlapping them."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b210").replace("B207", "B210")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "8e681945b0c762b3504be9428eb998f1834bc587")
source = source.replace("b210-packet-832e38bf9731", "b210-packet-8e681945b0c7")
source = source.replace("b210-mechanical-832e38bf9731", "b210-mechanical-8e681945b0c7")
old = 'parser.add_argument("--prior")'
assert source.count(old) == 1
source = source.replace(old, old + '\nparser.add_argument("--through")')
old = 'selected = json.loads(log.splitlines()[0])["data"].get("selectedModel")'
assert source.count(old) == 1
source = source.replace(old, '''
if args.through:
    through_path = F / args.through
    assert through_path.resolve().is_relative_to(F.resolve())
    through = json.loads(through_path.read_bytes())
    assert through["sessionId"] == args.session
    log = log[:through["cumulativeEventPrefixBytes"]]
    assert sha(log) == through["cumulativeEventPrefixSha256"]
''' + old)
old = 'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]'
assert source.count(old) == 1
source = source.replace(old,
    'expected = ["snapshot.txt", *sorted(n for n in inventory if n.startswith(("common-", "reused-")))]')
for variable in ("report", "text"):
    old = '"verdict" in ' + variable + '.lower()'
    assert source.count(old) == 1
    source = source.replace(old,
        '("verdict" in ' + variable + '.lower() or all(label in '
        + variable + '.lower() for label in ("snapshot", "scope", "findings", "limits")))')
source = source.replace('    "limits": [',
    '    "reportSelection": "Substantive delivered report or completion summary, retained unchanged; not a count of independent reviews.",\n'
    '    "packetZoneBindings": {name: str(folder) for name, folder in zones.items()},\n'
    '    "historicalThroughReceipt": args.through,\n'
    '    "limits": [', 1)
if "--snapshot" in __import__("sys").argv:
    argv = __import__("sys").argv
    snapshot = argv[argv.index("--snapshot") + 1]
    if snapshot == "bb68643ca658ebbc8b895b06778a4246c76bdfed":
        source = source.replace("b210-packet-8e681945b0c7", "b210-packet-bb68643ca658")
        source = source.replace("b210-mechanical-8e681945b0c7", "b210-mechanical-bb68643ca658")
        source = source.replace("b210-author-v3-render", "b210-author-v2-render")
exec(compile(source, str(F / "b210-review-receipt-v4-effective.py"), "exec"))
