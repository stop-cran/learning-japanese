"""Use the established duplicate-safe flow only for the reviewed B207 draft."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206-post-checkpoint-effective.py").read_text("utf-8")
assert "b206-issue-post-attempt.json" in source and "### B206 published:" in source
source = source.replace("b206", "b207").replace("B206", "B207")
assert "b206" not in source and "B206" not in source
target = F / "b207-post-checkpoint-effective.py"
payload = source.encode("utf-8")
compile(source, str(target), "exec")
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
exec(compile(source, str(target), "exec"))
