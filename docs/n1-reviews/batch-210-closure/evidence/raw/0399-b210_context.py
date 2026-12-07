"""Capture bounded existing-card context before any B210 teaching edit."""
from pathlib import Path
import json

F = Path(__file__).parent
decisions = json.loads((F / "b210-research-decisions.json").read_bytes())
rows = json.loads((F / "b210-research" / "frozen-rows.json").read_bytes())
assert {row["kanji"] for row in rows} == {row["kanji"] for row in decisions["members"]}
assert sum(len(row["metadata"][key]) for row in rows for key in ("onyomi", "kunyomi")) == 20
assert sum(len(row["quizOnyomi"]) + len(row["quizKunyomi"])
           for row in decisions["members"]) == 5
source = (F / "b209-context-effective.py").read_text("utf-8")
start, end = source.index("KANJI = "), source.index("\nsys.path.insert")
scope = '''KANJI = list(dict.fromkeys("敏押厚惇然正義名手接健建勝速早疾迅凱印判刷圧抑按搾詰奈捧捉捜享郭停敦仁慈懇篤誠忠丹衷允信真優恕恵愛温淳醇純尊貴敬尚勤文非紋柄模章彩綾絢麗華美佳彬雅飾錦方旅施旗族在中内関場所就対烏"))
WORDS = [
    "惇厚", "速い", "早い", "迅速", "急速", "敏感", "利口", "賢い", "鋭い",
    "さっさと", "すっと", "ひょいと", "きびきび", "しゃきしゃき", "てきぱき",
    "俊足", "押す", "印", "判子", "朱印", "切手", "美しい", "きれい", "優雅",
    "立派", "正義", "名",
]'''
source = source[:start] + scope + source[end:]
start = source.index("extra_queries = {")
end = source.index("\nfor word, reading in extra_queries.items():", start)
source = source[:start] + '''extra_queries = {
    "機敏": "きびん", "素早い": "すばやい", "押印": "おういん", "捺印": "なついん",
    "正義": "せいぎ", "名": "な", "然": "ぜん",
}''' + source[end:]
for before, after, count in [
    ("B209", "B210", 1),
    ("48921d4f1b586fd53e14c2e9c91a31f3487a2a3f", decisions["baseCommit"], 1),
    ('OUT = F / "b209-context"', 'OUT = F / "b210-context"', 1),
]:
    assert source.count(before) == count, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b210-context-effective.py"
assert not effective.exists()
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
