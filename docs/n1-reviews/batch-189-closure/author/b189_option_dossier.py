"""Build complete, unfiltered B189 meaning-label evidence on the signed candidate."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_option_dossier.py").read_text("utf-8")
source = source.replace("b183", "b189").replace("batch-183", "batch-189")
exec(compile(source, str(files / "b189-option-dossier-effective.py"), "exec"))
