"""Create the shared blind B199 source and article packet."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b198_packet.py").read_text("utf-8")
for before, after in (
    ("b198", "b199"), ("B198", "B199"), ("batch-198", "batch-199"),
    ('"198"', '"199"'),
    ("== 23 and len(reused) == 14", "== 25 and len(reused) == 13"),
    ("len(entries) == 141", "len(entries) == 133"),
    ("鍛 鎌 鎮 閑 閣 閥 閲 闘 阻 陛", "陣 陪 陳 陵 陶 隆 隷 雅 雌 霊"),
    ("23 new articles", "25 new articles"), ("14 reused articles", "13 reused articles"),
    ("141 complete", "133 complete"), ("998 published additions", "1008 published additions"),
    ("230 additions", "220 additions"),
    ("20 rows, 15 selected and five recognition-only", "21 rows, 15 selected and six recognition-only"),
):
    assert before in source, before
    source = source.replace(before, after)
exec(compile(source, str(files / "b199-packet-effective.py"), "exec"))
