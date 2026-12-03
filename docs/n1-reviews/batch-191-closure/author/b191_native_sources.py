"""Verify current selector bytes before reusing the bounded Python ports."""
from pathlib import Path

files = Path(__file__).parent
assert not (files / "b191-native-source.json").exists()
source = (files / "b187_native_sources.py").read_text("utf-8")
source = source.replace("b187", "b191").replace("b186", "b190")
exec(compile(source, str(files / "b191-native-sources-effective.py"), "exec"))
