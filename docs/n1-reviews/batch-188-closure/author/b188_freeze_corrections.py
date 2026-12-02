"""Verify and sign the exact B188 corrections without publishing."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_freeze_corrections.py").read_text("utf-8")
source = source.replace("b185", "b188").replace("B185", "B188").replace("batch-185", "batch-188")
assert source.count("len(expected) == 24") == 1
source = source.replace("len(expected) == 24", "len(expected) == 23")
source = source.replace("Correct N1 batch 185 review findings", "Correct N1 batch 188 review findings")
before = (
    "Defer the optional standalone dragon word without rejecting its attested native reading. "
    "Preserve all ten kanji and curated keys; fix direct meaning pairs, examples, links and source accounting. "
    "Independent confirmations are still required before publication."
)
assert source.count(before) == 1
source = source.replace(before, (
    "Guard the sampled drum-frame English ambiguity, correct an implied outcome, and clarify "
    "anatomical versus figurative coverage. Add a cited short intimidation example and missing "
    "comparison links. Preserve all ten kanji, twenty new words and selected readings. "
    "Original-reviewer confirmations and a full serial correctness replay remain required."
))
before = '"-c", "core.autocrlf=false", *args])'
assert source.count(before) == 1
source = source.replace(before, '"-c", "core.autocrlf=false", "-c", "core.whitespace=cr-at-eol", *args])')
effective = files / "b188-freeze-corrections-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
