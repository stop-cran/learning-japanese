"""Preserve all B184 candidate labels, including outside-tier samples."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_option_dossier.py").read_text("utf-8")
source = source.replace("b183", "b184").replace("B183", "B184").replace("batch-183", "batch-184")
exec(compile(source, str(files / "b184-option-dossier-effective.py"), "exec"))
