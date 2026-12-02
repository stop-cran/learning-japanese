"""Verify current selector source bytes, without starting the Android font task."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b187_native_sources.py").read_text("utf-8")
source = source.replace("b187", "b188").replace("b186", "b187")
exec(compile(source, str(files / "b188-native-sources-effective.py"), "exec"))
