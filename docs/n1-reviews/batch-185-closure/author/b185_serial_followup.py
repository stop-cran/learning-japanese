"""Resume the original B185 reviewers serially with local view-only evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184_serial_followup.py").read_text("utf-8")
source = source.replace("b184", "b185")
source = source.replace('"b185_trace.py"', '"b185_followup_trace.py"')
exec(compile(source, str(files / "b185-serial-followup-effective.py"), "exec"))
