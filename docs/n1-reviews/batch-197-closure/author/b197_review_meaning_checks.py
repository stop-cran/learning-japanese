"""Rebind the retained meaning checks without overwriting initial receipts."""
import sys
from pathlib import Path

files = Path(__file__).parent
kind = sys.argv.pop(1)
assert kind in ("kanji", "word-delta", "word-all")
if kind == "kanji":
    source = (files / "b190-kanji-meaning-effective.py").read_text("utf-8")
    source = source.replace("b190-native-QuizBuilder.kt", "b192-native-QuizBuilder.kt")
    source = source.replace("batch-190", "batch-197").replace('"batch": 190', '"batch": 197')
    source = source.replace("b190", "b197-review").replace("B190", "B197 corrected")
    output = files / "b197-review-kanji-meaning-proof.json"
elif kind == "word-all":
    source = (files / "b191_extra_proofs.py").read_text("utf-8")
    source = source.replace("b191-native-Words.kt", "b192-native-Words.kt")
    source = source.replace("batch-191", "batch-197")
    source = source.replace("b191", "b197-review").replace("B191", "B197 corrected")
    source = source.replace("seventeen new words", "sixteen new words")
    sys.argv.insert(1, "word-meaning")
    output = files / "b197-review-meaning-regressions.json"
else:
    source = (files / "b173_meaning_regressions.py").read_text("utf-8")
    old = 'initial = json.loads((files / "b173-panel-state.json").read_bytes())["snapshot"]'
    assert source.count(old) == 1
    source = source.replace(old, 'initial = "76d44067bd16201e0c3f82b95dd9c040790925aa"')
    start = source.index("pairs = [")
    end = source.index("\nsource = root", start)
    source = source[:start] + '''pairs = [
    ("感銘", "感ずる"), ("醸造", "製造"), ("醸造", "生産"), ("醸し出す", "生じる"),
]''' + source[end:]
    source = source.replace("b173-meaning-regressions.json", "b197-review-meaning-delta.json")
    source = source.replace('"sampledBeforeAndAfterDraws": 2000', '"sampledBeforeAndAfterDraws": 400 * len(pairs)')
    source = source.replace('"uncommitted review corrections; snapshot bound by confirmation packet"',
                            '"0b179ddb4f7031845972d83c7326d1be561b1b88"')
    source = source.replace("7b547e97af1ed611681a2ae58f92f34ddc352f8e",
                            "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5")
    output = files / "b197-review-meaning-delta.json"
assert not output.exists(), output
exec(compile(source, str(files / f"b197-review-{kind}-effective.py"), "exec"))
