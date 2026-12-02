"""Verify and sign the exact eighteen-path B187 correction checkpoint."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_freeze_corrections.py").read_text("utf-8")
source = source.replace("b185", "b187").replace("B185", "B187").replace("batch-185", "batch-187")
assert source.count("len(expected) == 24") == 1
source = source.replace("len(expected) == 24", "len(expected) == 18")
source = source.replace("Correct N1 batch 185 review findings", "Correct N1 batch 187 review findings")
before = (
    "Defer the optional standalone dragon word without rejecting its attested native reading. "
    "Preserve all ten kanji and curated keys; fix direct meaning pairs, examples, links and source accounting. "
    "Independent confirmations are still required before publication."
)
assert source.count(before) == 1
source = source.replace(before, (
    "Add two source-backed direct word-meaning guards, distinguish grouping stems from queued "
    "answers, and correct spelling qualifications and learner-facing explanations. Preserve "
    "all ten kanji, twenty new words and selected readings. Independent confirmations are "
    "still required before publication."
))
before = '"-c", "core.autocrlf=false", *args])'
assert source.count(before) == 1
source = source.replace(before, '"-c", "core.autocrlf=false", "-c", "core.whitespace=cr-at-eol", *args])')
effective = files / "b187-freeze-corrections-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
