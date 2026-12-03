"""Replay the preserved word proof for the second signed correction."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b191_refresh_meaning.py").read_text("utf-8")
before = 'assert head == "6addb7535f4eed4299e389316620d6cf31bc8fec"'
assert source.count(before) == 1
source = source.replace(before, 'assert head == "51515e9e48ed152f025eb3b07f7d7057a01b2db1"')
assert source.count("review-correction") == 2
source = source.replace("review-correction", "semantic-correction")
exec(compile(source, str(files / "b191-semantic-proof-effective.py"), "exec"))
