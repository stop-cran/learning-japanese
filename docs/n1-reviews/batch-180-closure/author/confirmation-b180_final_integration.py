"""Recheck the final candidate without replacing the first integration record."""
from pathlib import Path

files = Path(__file__).parent
adapter = (files / "b180_integration.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
exec(compile(adapter, str(files / "b180-final-integration-adapter.py"), "exec"))
assert source.count("followup-snapshot") == 1
source = source.replace("followup-snapshot", "final-snapshot")
assert source.count('"b180-integration-evidence.json"') == 1
source = source.replace('"b180-integration-evidence.json"', '"b180-final-integration-evidence.json"')
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b180-final-integration-effective.py"), "exec"))
