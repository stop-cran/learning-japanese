"""Audit only the original reviewer's bounded B204 confirmation turn."""
from pathlib import Path

F = Path(__file__).parent
helper = (F / "b204_review_receipt.py").read_text("utf-8").split(
    'source = (F / "b203_review_receipt.py")', 1
)[0]
exec(compile(helper, "B204 final-report extraction helper", "exec"))
source = (F / "b203_confirmation_receipt.py").read_text("utf-8")
for before, after in (
    ("B203", "B204"),
    ("b203", "b204"),
    ("4dceeea9541e674633d5a7419694160651a6a6b7", "33545cd8713e21c077d80b8c9db8cc82700bb4ff"),
    ("fa83f731a870bb959707f7cd64e4b54c7b8a69bf", "0633ae36089d0a86b6a6ca195966d195c9daff58"),
    ("063481c2ce382cc0407db8de98d8081e120bf1a4eb0ea767a738307e70ab9882",
     "eff001857987d16b934f4f67bf14a62355a94d5257139dd7b5b7d5b81f0afcfb"),
    ("c45b47725303f70a76c5c53b76b159b2111d629a8e527ae6a49188b7607fcab0",
     "37326e0d7aa7a630b78d21aacda4ea69918068a45d2f3858fd0aec2a43ce6b6a"),
    ("len(inventory)==63 and len(confirmation_inventory)==110",
     "len(inventory)==176 and len(confirmation_inventory)==105"),
    ("b204-review-v1-right", "b204-review-v1-table-edges"),
    ("all 14 revised learner files", "all 18 current learner files"),
):
    assert before in source, before
    source = source.replace(before, after)
marker = "    original_review_digest=prior_digest\n"
assert source.count(marker) == 1
source = source.replace(marker, marker + '''    boundary_path=files/("b204-confirmation-launch-"+args.facet+".json")
    boundary_raw=boundary_path.read_bytes()
    boundary=json.loads(boundary_raw)
    assert boundary["sessionId"]==args.session and boundary["facet"]==args.facet
    assert boundary["snapshot"]=="0633ae36089d0a86b6a6ca195966d195c9daff58"
    assert boundary["requestedModel"]==args.model
    assert boundary["eventPrefixBytes"]>=offset
    offset=boundary["eventPrefixBytes"]
    prior_digest=boundary["eventPrefixSha256"]
    assert digest(log[:offset])==prior_digest
''')
marker = 'info["requiredCommonFiles"]=expected\n'
assert source.count(marker) == 1
source = source.replace(marker, '''info["launchBoundary"]={"path":str(boundary_path.relative_to(files)),"sha256":digest(boundary_raw)}
info["boundaryScope"]="The captured pre-send prefix excludes initial review and intervening idle events. Original receipts and their process exceptions remain unchanged."
''' + marker)
marker = 'exec(compile(source, str(F / "b204-confirmation-receipt-effective.py"), "exec"))'
assert source.count(marker) == 1
source = source.replace(marker, "source = support_final_reports(source)\n" + marker)
exec(compile(source, "B204 bounded confirmation-receipt adapter", "exec"))
