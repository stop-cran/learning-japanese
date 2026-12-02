"""Build the complete unfiltered meaning-label dossier for the signed B185 tree."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_option_dossier.py").read_text("utf-8")
source = source.replace("b183", "b185").replace("batch-183", "batch-185")
exec(compile(source, str(files / "b185-option-dossier-effective.py"), "exec"))
