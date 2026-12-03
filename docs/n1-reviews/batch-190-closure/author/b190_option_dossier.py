"""Bind the complete unfiltered label inventory to B190's signed candidate."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b183_option_dossier.py").read_text("utf-8")
source = source.replace("b183", "b190").replace("batch-183", "batch-190")
exec(compile(source, str(files / "b190-option-dossier-effective.py"), "exec"))
