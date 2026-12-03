"""Include the named feudal-vocabulary comparison in the final source packet."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b190_reference_sources.py").read_text("utf-8")
before = 'source = files / "b190-evidence" / "final"\ntarget = files / "b190-evidence" / "references"'
assert source.count(before) == 1
source = source.replace(before, 'source = files / "b190-evidence" / "safety"\ntarget = files / "b190-evidence" / "metadata"')
source = source.replace("from b190_content import words", "from b190_content import CARD_EXTRA_FORMS, words")
before = 'requested = dict(previous["requestedForms"])'
assert source.count(before) == 1
source = source.replace(before, 'forms.update(form for values in CARD_EXTRA_FORMS.values() for form in values)\n' + before)
source = source.replace('"completeFamiliesRead": 168, "boundedParts": 8',
                        '"completeFamiliesRead": 175, "boundedParts": 10')
exec(compile(source, str(files / "b190-metadata-sources-effective.py"), "exec"))
