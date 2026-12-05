"""Run the retained bounded checks on B199 without relabeling failures."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b193_checks.py").read_text("utf-8")
source = source.replace("b193", "b199").replace("B193", "B199").replace("batch-193", "batch-199")
source = source.replace('"193"', '"199"').replace('"batch": 193', '"batch": 199')
source = source.replace("twelve new words", "fifteen new words")
source = source.replace("貫き通す", "陳列").replace("貞節", "御霊")
exec(compile(source, str(files / "b199-checks-effective.py"), "exec"))
