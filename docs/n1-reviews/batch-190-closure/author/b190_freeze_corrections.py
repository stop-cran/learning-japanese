"""Verify and sign the exact B190 correction checkpoint without publication."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_freeze_corrections.py").read_text("utf-8")
source = source.replace("b185", "b190").replace("B185", "B190").replace("batch-185", "batch-190")
assert source.count("len(expected) == 24") == 1
source = source.replace("len(expected) == 24", "len(expected) == 12")
source = source.replace("Correct N1 batch 185 review findings", "Correct N1 batch 190 review findings")
before = (
    "Defer the optional standalone dragon word without rejecting its attested native reading. "
    "Preserve all ten kanji and curated keys; fix direct meaning pairs, examples, links and source accounting. "
    "Independent confirmations are still required before publication."
)
assert source.count(before) == 1
source = source.replace(before, (
    "Protect two demonstrated meaning-quiz overlaps, clarify source-only reading guidance "
    "and precise dictionary attribution, and preserve the complete source evidence. Keep "
    "membership, readings, titles and all prior exclusion edges. Original-reviewer confirmation "
    "and complete serial correctness replay remain required before publication."
))
before = '"-c", "core.autocrlf=false", *args])'
assert source.count(before) == 1
source = source.replace(before, '"-c", "core.autocrlf=false", "-c", "core.whitespace=cr-at-eol", *args])')
effective = files / "b190-freeze-corrections-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
