"""Verify and sign the exact nineteen-path B186 correction checkpoint."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_freeze_corrections.py").read_text("utf-8")
source = source.replace("b185", "b186").replace("B185", "B186").replace("batch-185", "batch-186")
assert source.count("len(expected) == 24") == 1
source = source.replace("len(expected) == 24", "len(expected) == 19")
source = source.replace("Correct N1 batch 185 review findings", "Correct N1 batch 186 review findings")
before = (
    "Defer the optional standalone dragon word without rejecting its attested native reading. "
    "Preserve all ten kanji and curated keys; fix direct meaning pairs, examples, links and source accounting. "
    "Independent confirmations are still required before publication."
)
assert source.count(before) == 1
source = source.replace(before, (
    "Add four direct word-meaning guards, clarify source-backed spelling and recognition distinctions, "
    "and repair examples, navigation and citations. Preserve all ten kanji, nineteen new words and "
    "frozen reading keys. Independent confirmations are still required before publication."
))
effective = files / "b186-freeze-corrections-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
