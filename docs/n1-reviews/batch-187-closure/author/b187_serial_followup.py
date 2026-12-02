"""Resume original B187 reviewers one at a time with view-only evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184_serial_followup.py").read_text("utf-8")
source = source.replace("b184", "b187")
source = source.replace('"b187_trace.py"', '"b187_followup_trace.py"')
exec(compile(source, str(files / "b187-serial-followup-effective.py"), "exec"))
