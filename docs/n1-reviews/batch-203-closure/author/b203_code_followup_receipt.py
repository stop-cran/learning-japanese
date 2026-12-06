"""Audit only the appended original-reviewer B203 code follow-up."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
start = source.index('snapshot="28c158bf')
end = source.index("events=[json.loads", start)
source = source[:start] + '''assert not args.confirmation
assert args.session=="094c176a-b8a5-4f0e-b6d4-975fad117e06"
assert args.facet=="consistency"
snapshot="d4454ffa0fe3c8132d6715cc60cba7795e955569"
packet=files/("b203-code-followup-"+snapshot[:12])
supplement=files/"b203-confirmation-fa83f731a870"
render=files/"b203-review-v1-render"
semantic=files/"b203-review-native"
scroll=files/"b203-review-v1-right"
assert digest((packet/"inventory.json").read_bytes())=="068371f22c148237e036c91bc6f3ff2ee4abcc838aafc2dd87924d00b38b939d"
inventory=json.loads((packet/"inventory.json").read_bytes())
assert len(inventory)==51
for name,row in inventory.items():
    raw=(packet/name).read_bytes()
    assert digest(raw)==row["sha256"] and len(raw)==row["bytes"],name
bindings=json.loads((packet/"bindings.json").read_bytes())
assert bindings["snapshot"]==snapshot
expected=bindings["requiredReads"]+["bindings.json"]
prefix=json.loads((packet/"review-prefix.json").read_bytes())
assert prefix["sessionId"]==args.session
log=(files.parent.parent/args.session/"events.jsonl").read_bytes()
initial_selected=json.loads(log.splitlines()[0])["data"].get("selectedModel")
offset=prefix["eventBytes"];prior_digest=prefix["eventSha256"]
assert digest(log[:offset])==prior_digest
log=log[offset:]
''' + source[end:]
before = 't=data["toolName"]; a=data["arguments"]'
assert source.count(before) == 1
source = source.replace(before, 't=data["toolName"].rsplit(".",1)[-1]; a=data["arguments"]')
before = '    if t!="view": continue\n'
assert source.count(before) == 1
source = source.replace(before, '''    if t=="task_complete" and finish["data"]["success"] and len(a.get("summary",""))>=500:
        reports.append((key,a["summary"].encode("utf-8")))
    if t!="view": continue
''')
before = 'if args.confirmation: info.update(initialEventPrefixSha256=prior_digest,initialEventPrefixBytes=offset)'
assert source.count(before) == 1
source = source.replace(before, '''info.update(initialEventPrefixSha256=prior_digest,initialEventPrefixBytes=offset)
info["requiredCommonFiles"]=expected
info["packet"]=packet.name
info["initialReceiptStage"]="Code follow-up only; original initial and learner-confirmation receipts are unchanged."
info["scopeLimit"]="Only the four-file code/documentation diff and its regression evidence. No fresh learner, native, visual or publication review is inferred."
info["toolSurfaceModels"]=dict(Counter(e["data"].get("model") for e in events if e["type"]=="session.tool_baseline"))
info["toolExecutionStartModels"]=dict(Counter(e["data"].get("model") for e in events if e["type"]=="tool.execution_start"))
''')
before = 'out=files/("b193-confirmation-runs" if args.confirmation else "b193-review-runs")'
assert source.count(before) == 1
source = source.replace(before, 'out=files/"b203-code-followup-runs"')
exec(compile(source, str(F / "b203-code-followup-receipt-effective.py"), "exec"))
