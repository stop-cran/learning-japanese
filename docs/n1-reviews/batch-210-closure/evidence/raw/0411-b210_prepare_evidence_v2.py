"""Include the separately inspected ああ comparison in a successor packet."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b210_prepare_evidence.py").read_text("utf-8")
for old, new in [
    ('OUT = F / "b210-prepared-v1"', 'OUT = F / "b210-prepared-v2"'),
    ('"b210-context-supplement": "receipt.json"}',
     '"b210-context-supplement": "receipt.json", "b210-source-completion-v1": "receipt.json"}'),
    ('inspection = json.loads((F / "b210-source-inspection-complete.json").read_bytes())',
     'inspection = json.loads((F / "b210-source-inspection-complete.json").read_bytes())\n'
     'inspection["subsequentCompleteFamilyRead"] = {\n'
     '    "entryId": "2085080", "bytes": 372,\n'
     '    "sha256": "f933004e7c2c685eba6bc38b96cef520027b709c5f58bf3ccbae4dd94e691b5f",\n'
     '    "observation": "The complete capture output was read: adverb ああ, like that/so, for something distant from both speaker and listener; no written 於 spelling and no interjection sense.",\n'
     '    "scope": "Supports the precise distinction from interjection 1565440; not a new selected 於 reading or reuse of the demonstrative article."\n'
     '}\n'
     'assert records["b210-source-completion-v1"]["families"]["2085080"]["sha256"] == inspection["subsequentCompleteFamilyRead"]["sha256"]'),
]:
    assert source.count(old) == 1, old
    source = source.replace(old, new)
effective = F / "b210-prepare-evidence-v2-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
