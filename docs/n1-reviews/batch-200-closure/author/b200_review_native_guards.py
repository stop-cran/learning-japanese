"""Extend the preserved actual-JVM guard matrix with the independent review case."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
original_raw = (F / "b200-all-guard-decisions.json").read_bytes()
original = json.loads(original_raw)
pairs = {word: list(others) for word, others in original["directGuards"].items()}
assert sum(len(others) for others in pairs.values()) == 32
assert "激励" not in pairs["駆使"]
pairs["駆使"].append("激励")
cases = {
    "directGuards": pairs,
    "initialCasesSha256": hashlib.sha256(original_raw).hexdigest(),
    "addedCase": ["駆使", "激励"],
    "sourceEntries": ["1244850", "1253760"],
    "scope": "Thirty-two preserved cases plus the independent consistency review's direct driving/spurring label case. Passing exclusions do not independently certify linguistic equivalence."
}
target = F / "b200-review-guard-cases.json"
raw = (json.dumps(cases, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
if target.exists():
    assert target.read_bytes() == raw
else:
    target.write_bytes(raw)
source = (F / "b200_native_guards.py").read_text("utf-8")
assert source.count("assert len(pairs) == 30") == 1
source = source.replace("b200-followup-decisions.json", "b200-review-guard-cases.json")
source = source.replace("assert len(pairs) == 30", "assert len(pairs) == 33")
source = source.replace("Thirty hand-authored pair cases", "Thirty-three authored/review-derived pair cases")
exec(compile(source, str(F / "b200-review-native-guards-effective.py"), "exec"))
