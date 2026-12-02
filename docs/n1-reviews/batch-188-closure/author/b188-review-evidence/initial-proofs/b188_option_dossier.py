"""Build complete, unfiltered B188 meaning-label evidence on the signed candidate."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_option_dossier.py").read_text("utf-8")
source = source.replace("b183", "b188").replace("batch-183", "batch-188")
exec(compile(source, str(files / "b188-option-dossier-effective.py"), "exec"))
