"""Build complete, unfiltered B186 meaning-label evidence on the signed candidate."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_option_dossier.py").read_text("utf-8")
source = source.replace("b183", "b186").replace("batch-183", "batch-186")
exec(compile(source, str(files / "b186-option-dossier-effective.py"), "exec"))
