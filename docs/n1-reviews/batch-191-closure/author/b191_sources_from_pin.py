"""Extract complete B191 candidate, recognition and comparison families."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b176_sources_from_pin.py").read_text("utf-8")
source = source.replace("b176", "b191").replace("B176", "B191").replace('"176"', '"191"')
start = source.index("forms.update(")
end = source.index("\nby_form =", start)
source = source[:start] + '''forms.update("""
褒 褒める ほめる 誉める 褒美 褒章 褒賞 ご褒美 賞賛 称賛 賞 賞品 報酬
襟 衿 襟元 襟巻き 胸襟 開襟 襟度 心 胸中 本心 心情 本音 気持ち
襲 襲う 襲ね かさね 襲撃 世襲 踏襲 継承 攻撃 重ね 重ねる
覇 覇気 覇権 覇者 制覇 連覇 はたがしら 旗頭 伯 支配 優勝
訂 訂す ただす 正す 糺す 質す 訂正 改訂 修正 改正
託 託す 託する 委託 信託 受託 託ける 託つける 託つ かこつける かこつ
言付ける ことづける 任せる 預ける 預かる 伝える
訟 訴訟 争訟 裁判 訴え 提訴 起訴 控訴
詐 詐る 偽る 詐欺 詐称 詐取 欺く 騙す 嘘
詔 詔書 みことのり 詔勅 勅 勅命 勅書 勅語 宣言
詠 詠む 詠う 詠歌 詠唱 吟詠 朗詠 読む 歌う 朗読 吟じる 吟ずる 詩歌 和歌 短歌 俳句
""".split())''' + source[end:]
exec(compile(source, str(files / "b191-source-extraction-effective.py"), "exec"))
