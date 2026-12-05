"""Replay the preserved thirty cases and two later label-derived cases together."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent
original = json.loads((files / "b200-followup-decisions.json").read_bytes())
raw = (files / "b200-additional-label-decisions.json").read_bytes()
additional = json.loads(raw)
combined = dict(original)
combined["directGuards"] = {word: list(others) for word, others in original["directGuards"].items()}
for word, others in additional["directGuards"].items():
    assert not set(others) & set(combined["directGuards"][word])
    combined["directGuards"][word].extend(others)
combined["scope"] = "Thirty original and two additional source-backed direct guard cases."
combined["additionalDecisions"] = additional
combined["additionalDecisionsSha256"] = hashlib.sha256(raw).hexdigest()
target = files / "b200-all-guard-decisions.json"
payload = (json.dumps(combined, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
source = (files / "b200_native_guards.py").read_text("utf-8")
assert source.count("assert len(pairs) == 30") == 1
source = source.replace("b200-followup-decisions.json", "b200-all-guard-decisions.json")
source = source.replace("assert len(pairs) == 30", "assert len(pairs) == 32")
source = source.replace("Thirty hand-authored pair cases", "Thirty-two hand-authored pair cases")
exec(compile(source, str(files / "b200-native-guards-extended-effective.py"), "exec"))
