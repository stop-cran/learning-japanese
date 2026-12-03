"""Extract complete B190 candidate, recognition and comparison families."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_sources_from_pin.py").read_text("utf-8")
source = source.replace("b176", "b190").replace("B176", "B190").replace('"176"', '"190"')
start = source.index("forms.update(")
end = source.index("\nby_form =", start)
source = source[:start] + '''forms.update("""
藩 藩主 藩士 藩政 廃藩置県 封建 大名 領地 領主 国 境 垣 根垣
藻 海藻 藻類 緑藻 藍藻 褐藻 珪藻 水藻 藻屑 も 海苔 若布 昆布 茎 葉 草 植物
虐 虐待 虐げる しいたげる 残虐 暴虐 虐殺 圧迫 圧制 圧倒 迫害 いじめる 抑圧
虜 捕虜 虜囚 虜 とりこ とりく 囚人 捕らえる 捕まえる 魅了 囚われ 囚われる
虞 虞れ おそれ 恐れ 恐る 恐れる 恐ろしい 心配 不安 危険 可能性 懸念
虞美人草 虞美人 グ おもんぱかる おもんばかる はかる うれえる あざむく あやまる のぞむ たのしむ
慮る 憂える 計る 謀る 欺く 誤る 望む 楽しむ
蛮 野蛮 蛮行 南蛮 蛮族 蛮人 蛮勇 えびす 夷 戎 恵比寿
乱暴 粗暴 無礼 未開 文明 勇気 勇敢
衡 均衡 平衡 度量衡 権衡 バランス 釣り合い 均等 均一 公平 平等
衰 衰える 衰退 衰弱 老衰 衰亡 盛衰 興亡 弱まる 弱る 弱める 栄える
衷 折衷 衷心 苦衷 衷情 内心 本音 中心 忠心 折り合い 妥協 調和
褐 褐色 茶色 焦げ茶 茶 赤褐色 暗褐色 黄褐色 勝色 勝ち色 搗色 かちいろ
""".split())''' + source[end:]
exec(compile(source, str(files / "b190-source-extraction-effective.py"), "exec"))
