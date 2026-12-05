"""Prepare exact-base B200 reuse, component and displayed-label candidates for full reads."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b198_baseline.py").read_text("utf-8")
source = source.replace("b198", "b200").replace("B198", "B200")
source = source.replace("3011533ca283f8ee0205272ed98da8b37610b61b",
                        "07b940e6fa74080a213b242ed3933f0698a1aae4")
start, end = source.index("MEMBERS = set("), source.index("assert subprocess.check_output")
source = source[:start] + '''
MEMBERS = set("韻須頑頒頻顧餓駆駒騎")
kanji_candidates = set("""
音 員 頁 彡 元 分 歩 雇 我 区 句 奇 馬 食
頭 題 頃 賠 順 項 顔 額 顕 預 貧 粉 渉 義 議 欧 殴 拘 駐 崎 椅
響 声 調 趣 雅 風 必 要 需 用 求 待 毛 髪
固 堅 硬 強 丈 丸 鈍 愚 迷
配 賦 布 散 斑 割 裂 別
度 回 再 復 続 繰 数
省 見 観 思 慮 念 察 望
飢 渇 欲 養
走 奔 疾 追 逐 促 催 進 励 使 操 動
子 片 橋 乗 兵 軍 士 手 余 繁 客
""".split())
word_candidates = set("""
しばらく 陶器 分ける しきりに しくしく 飢える 追い掛ける
響き 響く 反響 残響 音 音色 余情 後味 名残 詩 詩歌 調子 声 風情 趣
必要 不可欠 欠かせない 要る 大事 重要 肝心 大切
固い 堅い 硬い 強情 意地 頑張る 粘り強い しつこい 強い 丈夫 手堅い
配布 配る 分配 配分 販売 普及 提供 分かつ
度々 たびたび しばしば しょっちゅう よく 盛ん 絶えず 度重なる 多い
客 客人 お客さん 依頼人 得意先 利用者
省みる 振り返る 回想 反省 考える 見直す 思い返す 慮る 思いやる 気にする 構う 気を配る 心配
飢え 空腹 飢饉 餓死 ひもじい 腹ぺこ
使う 使いこなす 活用 利用 行使 役立てる 扱う 働かせる
走る 走り回る 駈ける 馳せる 急ぐ 駆け出す 走り去る 奔る 疾走 運転 操る 動かす 促す 励ます 急かす 追う 追い立てる
馬 子馬 小馬 将棋 棋士 独楽 齣 コマ
乗り手 乗馬 騎乗 兵士 武士 侍 ナイト
""".split())
''' + source[end:]
old = '''focus = json.loads((E / "focused-families" / "inventory.json").read_bytes())
known = {eid for row in focus["files"].values() for eid in row["entryIds"]}'''
assert source.count(old) == 1
source = source.replace(old, '''selection = json.loads((E / "candidate-selection.json").read_bytes())
known = set(selection["entryIds"])''')
source = source.replace('"knownFocusedFamilies":', '"previouslyInspectedCandidateFamilies":')
exec(compile(source, "B200 exact-base comparison capture", "exec"))
