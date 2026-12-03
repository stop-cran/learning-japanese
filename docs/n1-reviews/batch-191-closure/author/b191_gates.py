"""Use retained gates with B191's independently recorded reading inventory."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_gates.py").read_text("utf-8")
source = source.replace("b183", "b191").replace("B183", "B191").replace("batch-183", "batch-191")
source = source.replace('"183"', '"191"')
before = (
    "B191 uses the ten actual Kanjipedia inventories plus explicit source-backed okurigana boundaries, "
    "including 盟う/ちかう and 矯/いつわる. Additional dictionary readings are safety inventory, "
    "not changes to frozen metadata."
)
assert source.count(before) == 1
source = source.replace(before, (
    "B191 uses the ten inspected Kanjipedia character inventories plus verified spelling boundaries "
    "for 襲ぐ, 襲ねる and 託ける. These are safety inventories, not changes to frozen metadata. "
    "The separate full-word alternatives 世襲/せいしゅう and classical 詠む/ながむ are checked "
    "in the word-reading proof without changing the JMdict-only runtime-cache model."
))
exec(compile(source, str(files / "b191-gates-adapter.py"), "exec"))
