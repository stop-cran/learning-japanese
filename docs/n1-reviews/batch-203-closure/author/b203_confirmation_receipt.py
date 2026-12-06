"""Audit an appended B203 confirmation without rewriting its initial receipt."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B193", "B203"), ("b193", "b203"),
    ("28c158bf2457baf879afb04a6f53503d4e0aa381", "4dceeea9541e674633d5a7419694160651a6a6b7"),
    ('"b203-packet-"', '"b203-mechanical-"'), ('"b203-sources-"', '"b203-packet-"'),
    ("args=parser.parse_args()",
     'parser.add_argument("--after-receipt", type=Path)\nargs=parser.parse_args()\nassert args.confirmation'),
):
    assert before in source, before
    source = source.replace(before, after)

start = source.index("if args.confirmation:\n")
end = source.index("events=[json.loads", start)
source = source[:start] + '''if args.confirmation:
    initialfile,=(files/"b203-review-runs").glob(args.facet+"-*-receipt.json")
    initial_receipt_raw=initialfile.read_bytes()
    prior=json.loads(initial_receipt_raw)
    assert prior["sessionId"]==args.session and prior["snapshot"]==snapshot
    offset=prior["eventBytes"]; prior_digest=prior["eventSha256"]
    assert digest(log[:offset])==prior_digest
    original_review_offset=offset
    original_review_digest=prior_digest
    if args.after_receipt:
        previous_raw=args.after_receipt.read_bytes()
        previous=json.loads(previous_raw)
        assert previous["sessionId"]==args.session and previous["facet"]==args.facet
        assert previous["snapshot"]=="fa83f731a870bb959707f7cd64e4b54c7b8a69bf"
        start=previous["initialEventPrefixBytes"]
        end=start+previous["eventBytes"]
        assert digest(log[:start])==previous["initialEventPrefixSha256"]
        assert digest(log[start:end])==previous["eventSha256"]
        offset=end
        prior_digest=digest(log[:offset])
    log=log[offset:]
    snapshot="fa83f731a870bb959707f7cd64e4b54c7b8a69bf"
    packet=files/("b203-packet-"+snapshot[:12])
    supplement=files/("b203-confirmation-"+snapshot[:12])
    render=files/"b203-review-v1-render"
    scroll=files/"b203-review-v1-right"
    assert digest((packet/"inventory.json").read_bytes())=="063481c2ce382cc0407db8de98d8081e120bf1a4eb0ea767a738307e70ab9882"
    assert digest((supplement/"inventory.json").read_bytes())=="c45b47725303f70a76c5c53b76b159b2111d629a8e527ae6a49188b7607fcab0"
    inventory=json.loads((packet/"inventory.json").read_bytes())
    confirmation_inventory=json.loads((supplement/"inventory.json").read_bytes())
    assert len(inventory)==63 and len(confirmation_inventory)==110
    for folder, entries in ((packet,inventory),(supplement,confirmation_inventory)):
        for name,row in entries.items():
            assert digest((folder/name).read_bytes())==row["sha256"], (folder,name)
    expected=[k for k in inventory if k.startswith(("common-","reused-"))]
    required_confirmation=["snapshot.txt",*(k for k in confirmation_inventory if k.startswith("review-diff-"))]
''' + source[end:]

before = '("semantic",semantic),("scroll",scroll)'
assert source.count(before) == 1
source = source.replace(
    before,
    '("semantic",semantic),("scroll",scroll),("otherEvidence",files)',
)
before = '    if t!="view": continue\n'
assert source.count(before) == 1
source = source.replace(before, '''    if t.rsplit(".",1)[-1]=="task_complete" and finish["data"]["success"] and len(a.get("summary",""))>=500:
        reports.append((key,a["summary"].encode("utf-8")))
    if t!="view": continue
''')
before = '        views.append(dict(source=label,toolCallId=key,sha256=digest(raw),image=True)); continue\n'
assert source.count(before) == 1
source = source.replace(before, '''        result_text=finish["data"].get("result",{}).get("content","")
        omission=any(marker in result_text.lower() for marker in
                     ("maximum image", "image limit", "image omitted", "omitted image"))
        views.append(dict(source=label,toolCallId=key,sha256=digest(raw),imageRequest=True,
                          omissionNoticeInResult=omission,pixelExposureVerified=False)); continue
''')
before = 'max_calls=max('
assert source.count(before) == 1
source = source.replace(before, '''confirmation_missing={}
for name in required_confirmation:
    missing=sorted(set(range(1,confirmation_inventory[name]["lines"]+1))-seen.get("supplement/"+name,set()))
    if missing: confirmation_missing[name]=missing
max_calls=max(''')
before = 'if args.confirmation: info.update'
assert source.count(before) == 1
source = source.replace(before, '''info["toolSurfaceModels"]=dict(Counter(e["data"].get("model") for e in events if e["type"]=="session.tool_baseline"))
info["toolExecutionStartModels"]=dict(Counter(e["data"].get("model") for e in events if e["type"]=="tool.execution_start"))
info["modelProvenanceLimit"]="Launch selection, tool-surface, tool-execution-start and actual response labels are separate; no undisclosed backend dispatch identity is inferred."
info["imageProvenanceLimit"]="A successful image-view request and matching hash are not proof that pixels were exposed. Retained omission notices are recorded; their absence does not prove exposure or establish the timing of later history-retention omissions. Reviewer visual observations retain a separately qualified scope."
info["initialReceipt"]={"path":str(initialfile.relative_to(files)),"sha256":digest(initial_receipt_raw)}
info["requiredCommonFiles"]=expected
info["requiredConfirmationFiles"]=required_confirmation
info["confirmationMissing"]=confirmation_missing
info["scopeLimit"]="Required common deliveries cover all 14 revised learner files. The confirmation snapshot and exact initial-to-revised diff are checked separately; the redundant base-to-revised changed shard and common snapshot are not mandatory confirmation deliveries. Other facet-specific evidence remains listed by actual view ranges, not inferred from inventory verification."
if args.after_receipt:
    info["precedingReceipt"]={"path":str(args.after_receipt),"sha256":digest(previous_raw)}
    info["originalReviewPrefixBytes"]=original_review_offset
    info["originalReviewPrefixSha256"]=original_review_digest
    info["prefixFieldScope"]="initialEventPrefix identifies all preceding events, including the preserved confirmation; this receipt audits only the subsequent addendum."
if args.confirmation: info.update''')
before = '"reports=len(reports)"'
assert before not in source
before = 'reports=len(reports)),ensure_ascii=False))'
assert source.count(before) == 1
source = source.replace(
    before,
    'reports=len(reports),confirmationMissing={k:len(v) for k,v in confirmation_missing.items()}),ensure_ascii=False))',
)
before = 'out.mkdir(exist_ok=True)'
assert source.count(before) == 1
source = source.replace(before, '''out.mkdir(exist_ok=True)
    if args.after_receipt:
        out=files/"b203-confirmation-addenda"/(args.facet+"-"+digest(log)[:12])
        out.mkdir(parents=True,exist_ok=True)''')
exec(compile(source, str(F / "b203-confirmation-receipt-effective.py"), "exec"))
