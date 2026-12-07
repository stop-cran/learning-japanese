"""Run the existing signed-archive checks at the corrected review snapshot."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_freeze_checks.py").read_text("utf-8")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "f25e5cbbf4d61761a391f33ba0ed352b0312e817")
source = source.replace("b207-freeze-gates-v1", "b207-freeze-gates-v2")
source = source.replace("b207-review-freeze.json", "b207-corrected-review-freeze.json")
exec(compile(source, str(F / "b207-corrected-freeze-effective.py"), "exec"))
