"""Verify current selector bytes; the post-N1 Android font task has not begun."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_native_sources.py").read_text("utf-8")
source = source.replace("b187", "b189").replace("b186", "b188")
exec(compile(source, str(files / "b189-native-sources-effective.py"), "exec"))
