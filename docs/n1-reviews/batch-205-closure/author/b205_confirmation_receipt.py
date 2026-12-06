"""Rebind the established auditor to one bounded original-reviewer follow-up."""
from pathlib import Path

F = Path(__file__).parent
helper = (F / "b204_review_receipt.py").read_text("utf-8").split(
    'source = (F / "b203_review_receipt.py")', 1
)[0]
exec(compile(helper, "B205 final-report extraction helper", "exec"))
source = (F / "b193_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B193", "B205"), ("b193", "b205"),
    ("28c158bf2457baf879afb04a6f53503d4e0aa381", "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"),
    ('"b205-packet-"', '"b205-mechanical-"'), ('"b205-sources-"', '"b205-packet-"'),
    ("args=parser.parse_args()", "args=parser.parse_args()\nassert args.confirmation"),
):
    assert before in source, before
    source = source.replace(before, after)
start = source.index("if args.confirmation:\n")
end = source.index("events=[json.loads", start)
source = source[:start] + '''if args.confirmation:
    initialfile,=(files/"b205-review-runs").glob(args.facet+"-*-receipt.json")
    initial_receipt_raw=initialfile.read_bytes()
    initial_receipt=json.loads(initial_receipt_raw)
    assert initial_receipt["sessionId"]==args.session and initial_receipt["snapshot"]==snapshot
    assert digest(log[:initial_receipt["eventBytes"]])==initial_receipt["eventSha256"]
    boundary_path=files/("b205-confirmation-launch-"+args.facet+".json")
    boundary_raw=boundary_path.read_bytes()
    boundary=json.loads(boundary_raw)
    assert boundary["sessionId"]==args.session and boundary["facet"]==args.facet
    assert boundary["snapshot"]=="87919d6d087083f727bf01fd30513ef7aa9c5110"
    assert boundary["requestedModel"]==args.model
    offset=boundary["eventPrefixBytes"]
    prior_digest=boundary["eventPrefixSha256"]
    assert offset>=initial_receipt["eventBytes"] and digest(log[:offset])==prior_digest
    log=log[offset:]
    snapshot=boundary["snapshot"]
    packet=files/("b205-confirmation-"+snapshot[:12])
    supplement=files/"b205-mechanical-1319c8e35ea3"
    render=files/"b205-review-corrections-v1-render"
    semantic=files/"b205-review-context-v1"
    scroll=render
    assert digest((packet/"inventory.json").read_bytes())=="d23c783132991e131a721b51bfadb5a0ffc7005bfa9c9f969378d7937ed199ed"
    inventory=json.loads((packet/"inventory.json").read_bytes())
    assert len(inventory)==28
    for name,row in inventory.items():
        assert digest((packet/name).read_bytes())==row["sha256"], name
    expected=["snapshot.txt",*(name for name in inventory if name.startswith(
        ("common-", "review-diff-", "original-"+args.facet+"-")))]
    if args.facet=="consistency":
        expected.extend(name for name in inventory if name.startswith("serial-"))
''' + source[end:]
before = '("semantic",semantic),("scroll",scroll)'
assert source.count(before) == 1
source = source.replace(before, before + ',("otherEvidence",files)')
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
before = 'if args.confirmation: info.update'
assert source.count(before) == 1
source = source.replace(before, '''info["toolSurfaceModels"]=dict(Counter(e["data"].get("model") for e in events if e["type"]=="session.tool_baseline"))
info["toolExecutionStartModels"]=dict(Counter(e["data"].get("model") for e in events if e["type"]=="tool.execution_start"))
info["modelProvenanceLimit"]="Launch selection, tool-surface, tool-execution-start and actual responses are separate; no undisclosed backend dispatch identity is inferred."
info["initialReceipt"]={"path":initialfile.relative_to(files).as_posix(),"sha256":digest(initial_receipt_raw)}
info["launchBoundary"]={"path":boundary_path.relative_to(files).as_posix(),"sha256":digest(boundary_raw)}
info["requiredCommonFiles"]=expected
info["batchedToolRequests"]=[row["id"] for row in timings if row["tool"].rsplit(".",1)[-1] in ("parallel","run_program")]
info["scopeLimit"]="Required current text comprises all seven corrected articles, the exact two-shard diff, snapshot and this reviewer's original report. Consistency also requires the bounded serial-process reinspection packet. Original review and idle events are excluded by the pre-send boundary."
info["imageProvenanceLimit"]="Successful image requests and matching hashes alone do not prove pixel delivery. Actual image result blocks require a separate check; retain omissions and reviewer limitations."
if args.confirmation: info.update''')
source = support_final_reports(source)
exec(compile(source, str(F / "b205-confirmation-receipt-effective.py"), "exec"))
