"""Use the inspected evidence assembler for B201's exact draft references."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b199_prepare_author_evidence.py").read_text("utf-8")
for before, after in (
    ("b199", "b201"), ("B199", "B201"), ('"batch": "199"', '"batch": "201"'),
    ("All 177 baseline articles completely read in 28 parts.",
     "All 100 baseline articles completely read in 16 parts."),
):
    assert before in source, before
    source = source.replace(before, after)
marker = 'needed = {f"kanji/{c}.md" for c in kanji_names}'
assert source.count(marker) == 1
source = source.replace(marker, '''
for word, row in REUSES.items():
    chars = set(re.findall("[一-鿿]", word + row["spelling"]))
    missing_alias = set(row.get("unavailableAliasConstituents", []))
    assert all(not (ROOT / "kanji" / (c + ".md")).exists() for c in missing_alias)
    if "mappedKanji" in row:
        assert chars == set(row["mappedKanji"]) | missing_alias
    else:
        assert not missing_alias
    kanji_names.update(chars - missing_alias - set(MEMBERS))
''' + marker)
exec(compile(source, str(F / "b201-prepare-author-evidence-effective.py"), "exec"))
