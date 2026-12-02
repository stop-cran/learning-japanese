"""Verify and sign the exact B189 prose and source correction checkpoint."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_freeze_corrections.py").read_text("utf-8")
source = source.replace("b185", "b189").replace("B185", "B189").replace("batch-185", "batch-189")
assert source.count("len(expected) == 24") == 1
source = source.replace("len(expected) == 24", "len(expected) == 18")
source = source.replace("Correct N1 batch 185 review findings", "Correct N1 batch 189 review findings")
before = (
    "Defer the optional standalone dragon word without rejecting its attested native reading. "
    "Preserve all ten kanji and curated keys; fix direct meaning pairs, examples, links and source accounting. "
    "Independent confirmations are still required before publication."
)
assert source.count(before) == 1
source = source.replace(before, (
    "Clarify lexical identities, kindling wording and the seasonal noun phrase. Add a short "
    "attested fragrance example, exact comparison links and source records. Preserve all "
    "quiz headers, readings and membership. Original-reviewer confirmations and complete "
    "serial correctness replay remain required before publication."
))
before = '"-c", "core.autocrlf=false", *args])'
assert source.count(before) == 1
source = source.replace(before, '"-c", "core.autocrlf=false", "-c", "core.whitespace=cr-at-eol", *args])')
effective = files / "b189-freeze-corrections-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
