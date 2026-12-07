"""Keep initial-candidate receipts intact while checking the signed correction."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_freeze_checks.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208").replace('"207"', '"208"')
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "1c4b43ec20bf4cf672aff57f9086c703fcd7511e")
source = source.replace("b9228b49c381aa1ddbd9478e49e4d9996cbe5420",
                        "b92566a40be1f223926e4826bd22bdc2ac0b3c2a")
source = source.replace("b208-freeze-gates-v1", "b208-freeze-gates-corrected-v1")
source = source.replace("b208-review-freeze.json", "b208-review-freeze-corrected-v1.json")
source = source.replace("pending independent reviews", "pending original-reviewer confirmation")
exec(compile(source, str(F / "b208-freeze-corrected-effective.py"), "exec"))
