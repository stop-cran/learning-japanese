"""Rebind the established read/model receipt to the initial B204 packets."""
from pathlib import Path

F = Path(__file__).parent


def support_final_reports(inner):
    marker = "max_calls=max("
    addition = '''if not reports:
    candidates = [e for e in messages if e["data"].get("phase") == "final_answer"
                  and not e["data"].get("toolRequests")]
    if candidates:
        final = candidates[-1]
        text = final["data"].get("content", "")
        if isinstance(text, str) and len(text) >= 500 and "snapshot" in text.lower() and "verdict" in text.lower():
            reports.append(("assistant.message:" + final["id"], text.encode("utf-8")))
'''
    assert inner.count(marker) == 1
    inner = inner.replace(marker, addition + marker)
    before = 'reports=[dict(toolCallId=k,sha256=digest(b),bytes=len(b)) for k,b in reports]'
    after = '''reports=[{**({"assistantMessageEventId": k.split(":", 1)[1]}
                           if k.startswith("assistant.message:") else {"toolCallId": k}),
                        "sha256": digest(b), "bytes": len(b)} for k,b in reports]'''
    assert inner.count(before) == 1
    return inner.replace(before, after)


source = (F / "b203_review_receipt.py").read_text("utf-8")
for before, after in (
    ("B203", "B204"), ("b203", "b204"),
    ("4dceeea9541e674633d5a7419694160651a6a6b7", "33545cd8713e21c077d80b8c9db8cc82700bb4ff"),
    ("b204-author-final-render", "b204-six-author-v2-render"),
    ("b204-author-final-right", "b204-six-author-v2-table-edges"),
):
    assert before in source, before
    source = source.replace(before, after)
before = 'exec(compile(source, str(F / "b204-review-receipt-effective.py"), "exec"))'
assert source.count(before) == 1
source = source.replace(before, "source = support_final_reports(source)\n" + before)
exec(compile(source, str(F / "b204-review-receipt-adapter.py"), "exec"))
