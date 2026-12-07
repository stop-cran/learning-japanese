"""Capture bounded B208 comparison articles and their complete lexical families."""
from pathlib import Path
import json

F = Path(__file__).parent
decisions = json.loads((F / "b208-research-decisions.json").read_bytes())
rows = json.loads((F / "b208-research" / "frozen-rows.json").read_bytes())
chosen = {row["kanji"] for row in decisions["members"]}
assert sum(len(row["metadata"][key]) for row in rows if row["kanji"] in chosen
           for key in ("onyomi", "kunyomi")) == 18
assert not (Path.cwd() / "kanji" / "蔚.md").exists()
source = (F / "b207_context.py").read_text("utf-8")
old_kanji = 'KANJI = list("高喬崇量増殖滋累積膨重隆峰頂岳峠山棟岩石礁崖険厳酷苛急元先売出岸古今目見耳友学別分水壁領")'
new_kanji = 'KANJI = list(dict.fromkeys("位屋広報山文質己色包異共選庁店序引弦弧顔形彩林森杉渦村郷荘邸宏大巨壮拡寛博洪展膨泰鴻普幅敷頒男子児童坊若幼稚郎紳雄優俊英秀傑淑雅品精麗美和調整穏睦明"))'
start = source.index("WORDS = [")
end = source.index("\nsys.path.insert", start)
old_words = source[start:end]
new_words = '''WORDS = [
    "広い", "広める", "宣伝", "広告", "発表", "公表", "告知", "通知",
    "報告", "報道", "情報", "周知", "渦", "模様", "紋", "図案",
    "響く", "共鳴", "バランス", "均衡", "平衡", "釣り合う", "教養",
    "上品", "優美", "品格", "美しい", "損",
]'''
before_scan = "\nfamilies, query_ids, scanned = {}, {word: [] for word in queries}, 0"
extra_queries = '''
extra_queries = {
    "南東": "なんとう", "東南": "とうなん", "北西": "ほくせい",
    "名主": "なぬし", "村長": "そんちょう", "反響": "はんきょう",
    "こだま": "こだま", "エコー": "エコー",
}
for word, reading in extra_queries.items():
    assert word not in queries or queries[word] == reading
    queries[word] = reading
families, query_ids, scanned = {}, {word: [] for word in queries}, 0'''
changes = [
    ('for B207.', 'for B208.'),
    ("b9228b49c381aa1ddbd9478e49e4d9996cbe5420", "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"),
    ('OUT = F / "b207-context"', 'OUT = F / "b208-context"'),
    (old_kanji, new_kanji),
    (old_words, new_words),
    (before_scan, "\n" + extra_queries),
    ('"queryIds": query_ids, "missingArticles": missing,',
     '"queryIds": query_ids, "extraReferenceQueries": extra_queries, "missingArticles": missing,'),
]
for before, after in changes:
    assert source.count(before) == 1, (before, source.count(before))
    source = source.replace(before, after)
effective = F / "b208-context-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
