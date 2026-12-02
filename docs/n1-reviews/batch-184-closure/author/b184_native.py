"""Reverify the source-bound selectors without changing the Android repository."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_native.py").read_text("utf-8").replace("b183", "b184").replace("B183", "B184")
exec(compile(source, str(files / "b184-native-effective.py"), "exec"))
