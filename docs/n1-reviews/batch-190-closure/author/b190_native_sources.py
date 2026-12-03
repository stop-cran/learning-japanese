"""Verify current selector bytes; post-N1 font implementation has not begun."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_native_sources.py").read_text("utf-8")
source = source.replace("b187", "b190").replace("b186", "b189")
exec(compile(source, str(files / "b190-native-sources-effective.py"), "exec"))
