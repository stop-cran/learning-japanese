"""Bind B200 draft references to inspected exact-base articles and pinned families."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b199_prepare_author_evidence.py").read_text("utf-8")
source = source.replace("b199", "b200").replace("B199", "B200")
source = source.replace('"batch": "199"', '"batch": "200"')
source = source.replace("All 177 baseline articles completely read in 28 parts.",
                        "All 158 baseline articles completely read in 24 parts.")
assert '"batch": "199"' not in source and "177 baseline" not in source
exec(compile(source, "B200 final-reference preparation", "exec"))
