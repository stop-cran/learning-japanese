"""Capture expanded-round deliverables with current packet and render bindings."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b210").replace("B207", "B210")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "8e681945b0c762b3504be9428eb998f1834bc587")
source = source.replace("b210-packet-832e38bf9731", "b210-packet-8e681945b0c7")
source = source.replace("b210-mechanical-832e38bf9731", "b210-mechanical-8e681945b0c7")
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
    '    "reportSelection": "Substantive delivered report with verdict wording or all Snapshot/Scope/Findings/Limits headings; original text retained unchanged.",\n'
    '    "packetZoneBindings": {name: str(folder) for name, folder in zones.items()},\n'
    '    "limits": [', 1)
exec(compile(source, str(F / "b210-review-receipt-v3-effective.py"), "exec"))
