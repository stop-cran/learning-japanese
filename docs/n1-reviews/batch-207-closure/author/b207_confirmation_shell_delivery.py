"""Audit exact shell delivery against the narrower correction packet."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_shell_delivery.py").read_text("utf-8")
source = source.replace('packet = F / "b207-packet-832e38bf9731"',
                        'packet = F / "b207-confirmation-f25e5cbbf4d6"')
old = 'expected = ("snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt")'
new = 'expected = ("snapshot.txt", "corrected-articles.txt", "learner.diff")'
assert source.count(old) == 1
source = source.replace(old, new)
exec(compile(source, str(F / "b207-confirmation-shell-delivery-effective.py"), "exec"))
