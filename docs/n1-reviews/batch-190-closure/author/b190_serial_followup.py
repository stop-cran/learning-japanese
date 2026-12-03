"""Resume one original B190 reviewer at a time with view-only evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b184_serial_followup.py").read_text("utf-8")
source = source.replace("b184", "b190")
assert source.count('str(files / "b190_trace.py")') == 1
source = source.replace('str(files / "b190_trace.py")', 'str(files / "b190_followup_trace.py")')
exec(compile(source, str(files / "b190-serial-followup-effective.py"), "exec"))
