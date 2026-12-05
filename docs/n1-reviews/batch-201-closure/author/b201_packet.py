"""Build the common blind sample from the signed B201 candidate."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_packet.py").read_text("utf-8")
for before, after in (
    ("b198", "b201"), ("B198", "B201"), ("batch-198", "batch-201"),
    ('"198"', '"201"'),
    ("== 23 and len(reused) == 14", "== 13 and len(reused) == 10"),
    ("len(entries) == 141", "len(entries) == 71"),
    ("鍛 鎌 鎮 閑 閣 閥 閲 闘 阻 陛", "騰 髄 魂 麗 麻"),
    ("Ten new kanji:", "Five new kanji:"),
    ("23 new articles", "13 new articles"), ("14 reused articles", "10 reused articles"),
    ("141 complete", "71 complete"), ("998 published additions", "1028 published additions"),
    ("230 additions", "200 additions"),
    ("these ten remain candidates", "these five remain candidates"),
    ("including the ten in this sample", "including the five in this sample"),
    ("20 rows, 15 selected and five recognition-only", "13 rows, eight selected and five recognition-only"),
    ("28 required reciprocal pairs", "20 batch reciprocal pairs"),
):
    assert before in source, before
    source = source.replace(before, after)
anchor = 'exec(compile(source, str(files / "b201-packet-effective.py"), "exec"))'
assert source.count(anchor) == 1
source = source.replace(anchor, '''source = source.replace(
    '"supportSelection"}',
    '"supportSelection", "labelFollowup", "additionalLabelFollowup", "scopeNotes", "curationCorrection"}')
source = source.replace('json_document("quiz-" + field, value)',
                        'json_document("quiz-" + field, neutral(value))')
''' + anchor)
exec(compile(source, str(F / "b201-packet-adapter.py"), "exec"))
