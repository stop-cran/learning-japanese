"""Capture bounded comparison context for the six selected B209 characters."""
from pathlib import Path
import json

F = Path(__file__).parent
decisions = json.loads((F / "b209-research-decisions.json").read_bytes())
rows = json.loads((F / "b209-research" / "frozen-rows.json").read_bytes())
chosen = {row["kanji"] for row in decisions["members"]}
assert sum(len(row["metadata"][key]) for row in rows if row["kanji"] in chosen
           for key in ("onyomi", "kunyomi")) == 19
assert sum(len(row["quizOnyomi"]) + len(row["quizKunyomi"])
           for row in decisions["members"]) == 6
assert sum(len(row["sourceOnly"]) for row in decisions["members"]) == 13
source = (F / "b208-context-effective.py").read_text("utf-8")
start = source.index("KANJI = ")
end = source.index("\nsys.path.insert", start)
new_scope = '''KANJI = list(dict.fromkeys("忠孝厚思菜眼心如怒奴弟兄敬恭尊順仁慈宥寛許赦容憐享淳醇敦篤誠懇衷允丹優穏温唯維隹考慮想念意総全皆物賢聡叡伶冴敏知悟快怖怠惨悔忙恨急娯"))
WORDS = [
    "おかず", "孝行", "忠実", "誠実", "親切", "優しい", "正直", "仁",
    "衷心", "亮察", "敬う", "素直", "穏やか", "思考", "思索", "考慮",
    "考え", "検討", "思想", "発想", "反省", "叡知", "知識", "知能",
    "鋭い", "賢い", "利口", "全て", "全部", "皆", "みんな", "許す",
]'''
source = source[:start] + new_scope + source[end:]
start = source.index("extra_queries = {")
end = source.index("\nfor word, reading in extra_queries.items():", start)
source = source[:start] + '''extra_queries = {
    "思考": "しこう", "思索": "しさく", "洞察": "どうさつ",
    "洞察力": "どうさつりょく", "聡い": "さとい", "副食": "ふくしょく",
    "寛容": "かんよう", "容赦": "ようしゃ", "赦す": "ゆるす",
}''' + source[end:]
for before, after, count in [
    ("B208", "B209", 1),
    ("b92566a40be1f223926e4826bd22bdc2ac0b3c2a", decisions["baseCommit"], 1),
    ('OUT = F / "b208-context"', 'OUT = F / "b209-context"', 1),
]:
    assert source.count(before) == count, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b209-context-effective.py"
assert not effective.exists()
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
