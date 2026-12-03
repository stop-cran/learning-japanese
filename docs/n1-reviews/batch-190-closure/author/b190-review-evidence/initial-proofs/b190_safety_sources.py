"""Expand complete families for the four newly inspected fear comparisons."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b190_reference_sources.py").read_text("utf-8")
before = 'source = files / "b190-evidence" / "final"\ntarget = files / "b190-evidence" / "references"'
assert source.count(before) == 1
source = source.replace(before, 'source = files / "b190-evidence" / "references"\ntarget = files / "b190-evidence" / "safety"')
before = 'requested = dict(previous["requestedForms"])'
assert source.count(before) == 1
source = source.replace(before, 'forms.update(word for value in words.values() for word in value[6])\n' + before)
source = source.replace('"completeFamiliesRead": 168, "boundedParts": 8',
                        '"completeFamiliesRead": 171, "boundedParts": 9')
exec(compile(source, str(files / "b190-safety-sources-effective.py"), "exec"))
