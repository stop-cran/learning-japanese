"""Check the signed glyph correction without overwriting prior candidate receipts."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_freeze_checks.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208").replace('"207"', '"208"')
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "905d3f665706fcb7c2172ce1d04af9e6022f32f0")
source = source.replace("b9228b49c381aa1ddbd9478e49e4d9996cbe5420",
                        "b92566a40be1f223926e4826bd22bdc2ac0b3c2a")
source = source.replace("b208-freeze-gates-v1", "b208-freeze-gates-glyph-v1")
source = source.replace("b208-review-freeze.json", "b208-review-freeze-glyph-v1.json")
source = source.replace("pending independent reviews", "pending original-reviewer glyph confirmation")
exec(compile(source, str(F / "b208-freeze-glyph-effective.py"), "exec"))
