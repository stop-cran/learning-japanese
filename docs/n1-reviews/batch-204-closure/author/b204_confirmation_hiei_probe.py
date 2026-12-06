"""Repeat the rejected alternative diagnostic on the signed revised corpus."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204-review-hiei-probe-effective.py").read_text("utf-8")
for before, after in (
    (
        'BASE = "33545cd8713e21c077d80b8c9db8cc82700bb4ff"',
        'BASE = "0633ae36089d0a86b6a6ca195966d195c9daff58"',
    ),
    (
        'OUT = F / "b204-review-hiei-alternative-v1"',
        'OUT = F / "b204-confirmation-hiei-alternative-v1"',
    ),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-confirmation-hiei-probe-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
