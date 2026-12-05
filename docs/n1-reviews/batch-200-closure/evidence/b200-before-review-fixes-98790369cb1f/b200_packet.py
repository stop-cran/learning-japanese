"""Build the common blind B200 packet from its signed local candidate."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_packet.py").read_text("utf-8")
for before, after in (
    ("b198", "b200"), ("B198", "B200"), ("batch-198", "batch-200"),
    ('"198"', '"200"'),
    ("== 23 and len(reused) == 14", "== 26 and len(reused) == 12"),
    ("len(entries) == 141", "len(entries) == 165"),
    ("鍛 鎌 鎮 閑 閣 閥 閲 闘 阻 陛", "韻 須 頑 頒 頻 顧 餓 駆 駒 騎"),
    ("23 new articles", "26 new articles"),
    ("14 reused articles", "12 reused articles"),
    ("141 complete", "165 complete"),
    ("998 published additions", "1018 published additions"),
    ("230 additions", "210 additions"),
    ("20 rows, 15 selected and five recognition-only",
     "26 rows, 15 selected and eleven source-only"),
    ("28 required reciprocal pairs", "29 required reciprocal pairs"),
):
    assert before in source, before
    source = source.replace(before, after)
anchor = 'exec(compile(source, str(files / "b200-packet-effective.py"), "exec"))'
assert source.count(anchor) == 1
source = source.replace(anchor, '''source = source.replace(
    '"supportSelection"}',
    '"supportSelection", "labelFollowup", "additionalLabelFollowup", "scopeNotes"}')
source = source.replace('json_document("quiz-" + field, value)',
                        'json_document("quiz-" + field, neutral(value))')
''' + anchor)
exec(compile(source, str(F / "b200-packet-effective.py"), "exec"))
