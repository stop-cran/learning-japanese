"""Reuse original B189 reviewers serially, with local read-only evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184_serial_followup.py").read_text("utf-8")
source = source.replace("b184", "b189")
assert source.count('str(files / "b189_trace.py")') == 1
source = source.replace('str(files / "b189_trace.py")', 'str(files / "b189_followup_trace.py")')
exec(compile(source, str(files / "b189-serial-followup-effective.py"), "exec"))
