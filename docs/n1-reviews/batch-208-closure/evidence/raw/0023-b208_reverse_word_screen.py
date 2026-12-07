"""Apply the inspected full-pin reverse-donor screen to B208's six new words."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_reverse_word_screen.py").read_text("utf-8")
source = source.replace("b207", "b208").replace("B207", "B208")
source = source.replace("b9228b49c381aa1ddbd9478e49e4d9996cbe5420",
                        "b92566a40be1f223926e4826bd22bdc2ac0b3c2a")
source = source.replace("5818", "5824").replace("5812", "5818")
exec(compile(source, str(F / "b208-reverse-word-screen-effective.py"), "exec"))
