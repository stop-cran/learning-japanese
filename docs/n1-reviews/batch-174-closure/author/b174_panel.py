"""Use the common blind packet with B174's exact sample and exceptional support."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b173_panel.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
exec(compile(adapter, str(files / "b173-panel-adapter.py"), "exec"))
source = source.replace("b173", "b174").replace("B173", "B174").replace("batch-173", "batch-174")


def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


change("assert len(paths) == 27", "assert len(paths) == 21")
change("all 27 kanji-*.md", "all 21 kanji-*.md")
change(
    "Ten new kanji: 排 控 措 搬 搭 携 搾 摂 摘 撤. Seventeen new word articles, nine changed reused articles, 27 reciprocal pairs, 21 frozen reading dispositions, 17 selected raw readings and 15 distinct selected quiz keys. The retained native prompt projection deduplicates entries sharing a stem before the key/cap step.",
    "Ten new kanji: 撲 擁 擬 敏 敢 斗 斤 斥 旺 昆. Eleven new word articles, eleven changed reused articles, 20 reciprocal pairs, 19 frozen reading dispositions and 11 selected raw readings/keys. The existing 相撲 mapping preserves its whole-word reading; it does not allocate もう to 撲.",
)
change("748 of 1228 additions delivered, 480 absent", "758 of 1228 additions delivered, 470 absent")
change("b174-gates-corrected", "b174-gates-initial")
start = source.index("    rx = re.compile(")
end = source.index("\n    labels = []", start)
source = source[:start] + r'''    rx = re.compile(r"strik|hit|beat|blow|bump|injur|hurt|wound|protect|defen|safeguard|support|guard|imitat|simulat|mock|model|copy|copie|reproduc|resembl|sensitiv|keen|percept|sharp|react|quick|fast|brave|courage|bold|dar[ei]|deliberat|intent|purpos|trouble|dipper|ladle|volum|measur|capacity|mass|weight|weigh|counter|loaf|axe|ax;|reject|exclu|refus|repel|remov|drive|flourish|vigor|energ|abundan|prosper|insect|bug|brother|descendan", re.I)''' + source[end:]
change(
    '    external = json.loads(blob(snapshot, "docs/n1-sources/batch-174-external-evidence.json"))',
    '''    external = json.loads(blob(snapshot, "docs/n1-sources/batch-174-external-evidence.json"))
    chunks(packet, "external-exception", [json.dumps({key: external[key]}, ensure_ascii=False, indent=1)
                                          for key in ("exceptionalSupport", "additionalWordReadings", "limits")])''',
)
change(
    '    native = FILES / "b172-native-Words.kt"',
    '''    reading_proof = json.loads((FILES / "b174-word-reading-proof.json").read_bytes())
    assert reading_proof["snapshot"] == snapshot and not reading_proof["problems"]
    chunks(packet, "word-reading-proof", [json.dumps({key: value}, ensure_ascii=False, indent=1)
                                         for key, value in reading_proof.items() if key != "newTargets"])
    chunks(packet, "word-reading-targets", [json.dumps(row, ensure_ascii=False, indent=1) for row in reading_proof["newTargets"]])
    native = FILES / "b172-native-Words.kt"''',
)
exec(compile(source, str(files / "b174-panel-effective.py"), "exec"))
