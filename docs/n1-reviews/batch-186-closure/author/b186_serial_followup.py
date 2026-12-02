"""Resume original B186 reviewers one at a time with view-only evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184_serial_followup.py").read_text("utf-8")
source = source.replace("b184", "b186")
source = source.replace('"b186_trace.py"', '"b186_followup_trace.py"')
exec(compile(source, str(files / "b186-serial-followup-effective.py"), "exec"))
