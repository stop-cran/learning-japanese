"""Use the retained real scroll-input check for all B202 reading/composition tables."""
from pathlib import Path
import sys

files = Path(__file__).parent
label = sys.argv[1]
source = (files / "b201-scroll-effective.py").read_text("utf-8")
source = source.replace("b201", "b202").replace("B201", "B202").replace("b202-scroll-curation", "b202-scroll-" + label)
before = '''        if not article["article"].startswith("kanji/"):
            continue
        page.goto'''
assert source.count(before) == 1
source = source.replace(before, "        page.goto")
source = source.replace('        assert table.count() == 1, article',
                        '        if table.count() == 0:\n            continue\n        assert table.count() == 1, article')
source = source.replace('assert len(records) == 12', '''expected = {row["article"] for row in inventory["articles"] if row["article"].startswith("kanji/")}
expected.add("words/心頭を滅却すれば火も亦涼し.md")
assert len(expected) == len(records) == 17
assert {row["article"] for row in records} == expected''')
source = source.replace('"reachedRightEdge": 12', '"reachedRightEdge": len(records)').replace('"returnedToStart": 12', '"returnedToStart": len(records)')
effective = files / "b202-scroll-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
