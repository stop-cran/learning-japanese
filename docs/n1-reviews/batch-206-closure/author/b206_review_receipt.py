"""Audit initial B206 read ranges, response provenance and serial execution."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B203", "B206"), ("b203", "b206"),
    ("4dceeea9541e674633d5a7419694160651a6a6b7", "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"),
    ("b206-author-final-render", "b206-author-v3-render"),
    ("b206-author-final-right", "b206-author-v3-render"),
):
    assert before in source, before
    source = source.replace(before, after)
marker = 'exec(compile(source, str(F / "b206-review-receipt-effective.py"), "exec"))'
assert source.count(marker) == 1
extra = '''
source = source.replace('if t!="view": continue', 'if t.rsplit(".",1)[-1]!="view": continue')
marker = "max_calls=max("
addition = """if not reports:
    candidates = [e for e in messages if e["data"].get("phase") == "final_answer"
                  and not e["data"].get("toolRequests")]
    if candidates:
        final = candidates[-1]
        text = final["data"].get("content", "")
        if isinstance(text, str) and len(text) >= 300 and "snapshot" in text.lower() and "verdict" in text.lower():
            reports.append(("assistant.message:" + final["id"], text.encode("utf-8")))
"""
assert source.count(marker) == 1
source = source.replace(marker, addition + marker)
before = 'reports=[dict(toolCallId=k,sha256=digest(b),bytes=len(b)) for k,b in reports]'
after = """reports=[{**({"assistantMessageEventId": k.split(":", 1)[1]}
                       if k.startswith("assistant.message:") else {"toolCallId": k}),
                    "sha256": digest(b), "bytes": len(b)} for k,b in reports]"""
assert source.count(before) == 1
source = source.replace(before, after)
source = source.replace('if args.save:', """info["batchWrapperCalls"] = [t for t in timings if t["tool"].rsplit(".",1)[-1] in ("parallel", "run_program", "task", "create_session")]
info["completeTextFiles"] = sorted(label for label, total in lines.items() if len(seen.get(label, set())) == total)
info["partialTextFiles"] = {label: {"deliveredLines": len(seen.get(label, set())), "totalLines": total}
                            for label, total in lines.items() if len(seen.get(label, set())) < total}
if args.save:""")
'''
source = source.replace(marker, extra + "\n" + marker)
exec(compile(source, str(F / "b206-review-receipt-adapter.py"), "exec"))
