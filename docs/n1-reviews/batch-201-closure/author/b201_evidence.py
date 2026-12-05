"""Gather final-Joyo sources off runtime paths; capture is not completed inspection."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b199_evidence.py").read_text("utf-8")
for old, new in (
    ("b199", "b201"),
    ("B199", "B201"),
    ("8be6fc0e22dc1a0eea45ad2467f9b73316adb79b", "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"),
    ("陣陪陳陵陶隆隷雅雌霊", "騰髄魂麗麻"),
):
    assert old in source, old
    source = source.replace(old, new)
source = source.replace(
    'source = source.replace("b193", "b201").replace("B193", "B201")',
    'source = source.replace("b193", "b201").replace("B193", "B201").replace("== 10", "== 5").replace("selected ten", "selected five")',
)
start = source.index('    forms.update("""')
end = source.index('    for ch in MEMBERS:', start)
source = source[:start] + '''
    forms.update("""騰 騰がる 騰げる 騰る あがる のぼる 上がる 上げる あげる
上る 登る 昇る 上昇 沸騰 高騰 急騰 暴騰 騰貴 反騰 騰勢 沸く 煮立つ
髄 髓 ずい すい なずき 脳 骨髄 真髄 神髄 心髄 精髄 脊髄 髄膜炎
本質 核心 骨 神経
魂 たましい たま こん 魄 御霊 御魂 みたま 霊 霊魂 精神 心 意識
魂胆 精魂 商魂 忠魂 入魂 鎮魂 招魂 一球入魂
麗 麗しい うるわしい 麗し 麗か 麗らか うららか うらら 麗日 麗人
華麗 壮麗 流麗 美辞麗句 綺麗 奇麗 きれい 高麗 美しい 艶やか 優雅 優美
麻 あさ お ぬさ 麻れる しびれる 痺れる 麻する 麻酔 麻薬 麻布 大麻
胡麻 ごま 麻雀 マージャン 麻痺 麻婆 亜麻 布 繊維""".split())
    family_reuses = json.loads((F / "b201-family-reuse-candidates.json").read_bytes())
    for rows in family_reuses["families"].values():
        for row in rows:
            family = data["entries"][row["entryId"]]
            forms.update(part[0] for part in family["k"] + family["r"])
''' + source[end:]
exec(compile(source, "B201 off-runtime source capture", "exec"))
