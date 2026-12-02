"""Freshly verify the public Android selector sources for B186."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_native.py").read_text("utf-8").replace("b183", "b186")
exec(compile(source, str(files / "b186-native-effective.py"), "exec"))
