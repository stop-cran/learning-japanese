"""Gather B200 sources off runtime paths; captured families still require full inspection."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b199_evidence.py").read_text("utf-8")
for old, new in (
    ("b199", "b200"),
    ("B199", "B200"),
    ("8be6fc0e22dc1a0eea45ad2467f9b73316adb79b", "07b940e6fa74080a213b242ed3933f0698a1aae4"),
    ("陣陪陳陵陶隆隷雅雌霊", "韻須頑頒頻顧餓駆駒騎"),
):
    assert old in source, old
    source = source.replace(old, new)
start = source.index('    forms.update("""')
end = source.index('    for ch in MEMBERS:', start)
source = source[:start] + '''
    forms.update("""韻 いん ひびき 響き 音韻 韻文 韻律 余韻 押韻
須 須く 須らく すべからく 須し すべし 須つ まつ 須いる 須める
鬚 髭 髯 ひげ 必須 必要 須臾 しばらく 陶器 須恵器
頑 頑な かたくな 頑固 頑強 頑張る 頑張って 頑張り 頑として
頒 頒ける 頒つ 分かつ 分ける 頒布 配布 配る 分配 配分
頻 頻りに しきりに 頻く頻く しくしく 頻繁 頻度 度々 しばしば
顧 顧みる 省みる 振り返る 顧客 客 顧問 相談 回顧
餓 餓える 飢える 飢餓 餓死 空腹 飢饉
駆 駆ける 駈ける 駆る 駈る 走る 追い掛ける 追い駆ける
駆使 駆除 駆動 駆逐 駆け足 馳せる
駒 こま く 騎 騎る のる 騎士 騎手 騎馬 騎兵 乗る 馬 子馬
小馬 棋士 将棋 チェス 駒鳥 一騎 一騎打ち""".split())
    family_reuses = json.loads((F / "b200-family-reuse-candidates.json").read_bytes())
    for rows in family_reuses["families"].values():
        for row in rows:
            family = data["entries"][row["entryId"]]
            forms.update(part[0] for part in family["k"] + family["r"])
''' + source[end:]
exec(compile(source, "B200 off-runtime source capture", "exec"))
