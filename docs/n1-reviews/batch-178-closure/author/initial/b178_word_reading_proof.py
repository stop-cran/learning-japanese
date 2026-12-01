"""Include the separately inspected classical 浸す reading in B178's exact word port."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b177_word_reading_proof.py").read_text("utf-8").replace("b177", "b178").replace("B177", "B178").replace("batch-177", "batch-178")
source = source.replace('if word in ("水槽", "日没")', 'if word in ("分泌", "浸す")')
exec(compile(source, str(files / "b178-word-reading-proof-adapter.py"), "exec"))
