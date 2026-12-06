"""Audit one initial B203 review without treating image requests as exposure."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B193", "B203"), ("b193", "b203"),
    ("28c158bf2457baf879afb04a6f53503d4e0aa381", "4dceeea9541e674633d5a7419694160651a6a6b7"),
    ('"b203-packet-"', '"b203-mechanical-"'), ('"b203-sources-"', '"b203-packet-"'),
    ('files/"b203-render-integrated"', 'files/"b203-author-final-render"'),
    ('files/"b203-scroll-integrated"', 'files/"b203-author-final-right"'),
    ("args=parser.parse_args()", "args=parser.parse_args()\nassert not args.confirmation, 'Use a separately bound confirmation adapter'"),
):
    assert before in source, before
    source = source.replace(before, after)
before = '''    if t!="view": continue
'''
after = '''    if t.rsplit(".",1)[-1]=="task_complete" and finish["data"]["success"] and len(a.get("summary",""))>=500:
        reports.append((key,a["summary"].encode("utf-8")))
    if t!="view": continue
'''
assert source.count(before) == 1
source = source.replace(before, after)
before = '''        views.append(dict(source=label,toolCallId=key,sha256=digest(raw),image=True)); continue
'''
after = '''        result_text=finish["data"].get("result",{}).get("content","")
        omission=any(marker in result_text.lower() for marker in
                     ("maximum image", "image limit", "image omitted", "omitted image"))
        views.append(dict(source=label,toolCallId=key,sha256=digest(raw),imageRequest=True,
                          omissionNoticeInResult=omission,pixelExposureVerified=False)); continue
'''
assert source.count(before) == 1
source = source.replace(before, after)
source = source.replace(
    'if args.confirmation: info.update',
    '''info["toolSurfaceModels"] = dict(Counter(e["data"].get("model") for e in events if e["type"]=="session.tool_baseline"))
info["toolExecutionStartModels"] = dict(Counter(e["data"].get("model") for e in events if e["type"]=="tool.execution_start"))
info["modelProvenanceLimit"] = "Launch selection, tool-surface, tool-execution-start and actual assistant-response labels are recorded separately. No undisclosed backend dispatch identity is inferred."
info["imageProvenanceLimit"] = "A successful image-view request and matching file hash are not proof that pixels were exposed. Omission notices found in retained result text are recorded; their absence does not prove exposure or establish the timing of later history-retention omissions. Any reviewer visual observations require a separately qualified scope."
if args.confirmation: info.update''',
)
exec(compile(source, str(F / "b203-review-receipt-effective.py"), "exec"))
