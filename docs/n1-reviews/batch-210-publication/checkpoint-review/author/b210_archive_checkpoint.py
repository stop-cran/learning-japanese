"""Preserve the accepted draft, original reports and verified posted body."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209_archive_checkpoint.py").read_text("utf-8")
source = source.replace("B209", "B210").replace("b209", "b210").replace("batch-209", "batch-210")
source = source.replace('"batch": 209', '"batch": 210')
source = source.replace('"b210_make_checkpoint.py", "b210_checkpoint_review_receipt.py",',
                        '"b210_make_checkpoint.py", "b210_checkpoint_review_receipt.py",\n'
                        '    "b210-checkpoint-routing.json",')
exec(compile(source, str(F / "b210-checkpoint-archive-effective.py"), "exec"))
