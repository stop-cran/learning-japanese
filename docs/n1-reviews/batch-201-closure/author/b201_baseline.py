"""Prepare bounded current-base comparisons, without treating candidates as coverage."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_baseline.py").read_text("utf-8")
source = source.replace("b198", "b201").replace("B198", "B201")
source = source.replace("3011533ca283f8ee0205272ed98da8b37610b61b",
                        "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3")
start, end = source.index("MEMBERS = set("), source.index("assert subprocess.check_output")
source = source[:start] + '''
MEMBERS = set("騰髄魂麗麻")
kanji_candidates = set("""
馬 勝 謄 朕 駆 駐 騎 駒 骨 随 有 隋 鬼 云 雲 魔 塊 魅
鹿 広 床 歴 摩 磨 林 森 度 昇 登 上 揚 跳 躍
芯 心 精 神 真 粋 本 霊 志 胆 美 艶 雅 華 良 秀 優 淑 芳 清
慶 薦 高 沸 酔 御
""".split())
word_candidates = set("""
上がる 上げる あげる 上昇 上る 登る 昇る 高まる 増加 沸く 沸かす 煮立つ
脳 骨 心 精神 本質 核心 趣旨 要点 内容 精髄 気力 意気 気 気合い 元気
御霊 幽霊 神 神様 化け物 生命 意識 頭 胸 腹 たま
きれい 美しい 優雅 優美 華やか すてき 立派 見事 清潔 かわいい 上品 鮮やか 美人
お 布 繊維 しびれる 眠る 睡眠 痛み 酔う 薬
""".split())
''' + source[end:]
old = '''focus = json.loads((E / "focused-families" / "inventory.json").read_bytes())
known = {eid for row in focus["files"].values() for eid in row["entryIds"]}'''
assert source.count(old) == 1
source = source.replace(old, '''selection = json.loads((E / "candidate-selection.json").read_bytes())
known = set(selection["entryIds"])''')
source = source.replace('"knownFocusedFamilies":', '"previouslyInspectedCandidateFamilies":')
exec(compile(source, "B201 exact-base comparison capture", "exec"))
