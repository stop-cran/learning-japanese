"""Run inspected direct-pair and reverse-reading proofs on the B202 draft."""
from pathlib import Path
import sys

files = Path(__file__).parent
kind = sys.argv[1]
templates = {
    "kanji-meaning": "b190-kanji-meaning-effective.py",
    "word-meaning": "b190_meaning_regressions.py",
    "reverse": "b190-reverse-effective.py",
}
source = (files / templates[kind]).read_text("utf-8")
source = source.replace("b190", "b202-confirm").replace("B190", "B202").replace("batch-190", "batch-202")
if kind == "kanji-meaning":
    assert source.count('"batch": 190') == 1
    source = source.replace('"batch": 190', '"batch": 191')
    source = source.replace("b202-confirm-kanji-meaning-proof.json", "b202-confirm-kanji-meaning-proof-bound.json")
if kind == "word-meaning":
    source = source.replace("eighteen new words", "five new words")
    old = '== {("バランス", "均衡")}'
    assert source.count(old) == 1
    source = source.replace(
        old,
        '== {pair for pair in pairs if before[pair[0]]["title"] == before[pair[1]]["title"]}',
    )
    source += '''
record_path = files / "b202-confirm-meaning-regressions.json"
record = json.loads(record_path.read_bytes())
record["nativeRevision"] = "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5"
record["nativeSourceSha256"] = hashlib.sha256((files / "b192-native-Words.kt").read_bytes()).hexdigest()
record_path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\\n", "utf-8", newline="\\n")
'''
exec(compile(source, str(files / f"b202-confirm-{kind}-effective.py"), "exec"))
