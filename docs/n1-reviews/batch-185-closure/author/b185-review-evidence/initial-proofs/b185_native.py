"""Recheck B185's public selector-source bindings without changing the app."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_native.py").read_text("utf-8").replace("b183", "b185")
exec(compile(source, str(files / "b185-native-effective.py"), "exec"))
