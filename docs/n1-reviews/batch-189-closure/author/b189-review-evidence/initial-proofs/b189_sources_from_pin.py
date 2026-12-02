"""Extract complete B189 candidate, recognition and comparison families."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_sources_from_pin.py").read_text("utf-8")
source = source.replace("b176", "b189").replace("B176", "B189").replace('"176"', '"189"')
start = source.index("forms.update(")
end = source.index("\nby_form =", start)
source = source[:start] + '''forms.update("""
舶 船舶 舶来 舶来品 船 舟 航海 航行 航空 輸入 輸出 外国
艇 艦艇 競艇 舟艇 飛行艇 救命艇 漕艇 ボート 小舟 汽船 客船
艦 艦隊 艦船 軍艦 戦艦 潜水艦 旗艦 艦橋 艦長 航空母艦
軍 軍隊 隊 潜水 浮上 戦争 平和
芳 芳香 芳しい かんばしい かぐわしい 香しい 香ばしい
芳名 芳志 芳醇 芳年 好ましい 良い 香 香り 匂い におい 臭い
茎 くき 根茎 塊茎 球茎 葉茎 歯茎 花茎 草茎 中心 なかご
幹 枝 葉 根 草 花 植物 野菜
菌 菌類 細菌 殺菌 抗菌 雑菌 真菌 球菌 乳酸菌 病原菌
大腸菌 耐性菌 除菌 ばい菌 黴菌 きのこ 茸 カビ 黴 ウイルス 微生物
消毒 洗浄 清潔 生物 病気
薪 薪炭 薪割り 薪能 まき たきぎ 柴 木材 材木 炭 木炭
燃料 燃える 燃やす 焚く 火 代薪 臥薪 嘗胆
薫 薫る 香る 薫り 薫風 薫陶 薫香 薫製 燻製 燻る 熏る
芳香 香気 香水 風 香ばしい 教育 感化 影響
藍 藍色 藍染め 伽藍 藍綬褒章 インディゴ 青 紺 群青 瑠璃
藤 藤色 藤棚 葛藤 藤原 佐藤 加藤 植物 つる 蔓 紫
""".split())''' + source[end:]
exec(compile(source, str(files / "b189-source-extraction-effective.py"), "exec"))
