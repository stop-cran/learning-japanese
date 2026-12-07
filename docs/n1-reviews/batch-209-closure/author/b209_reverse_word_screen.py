"""Run the inspected full-pin reverse-donor screen for B209."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_reverse_word_screen.py").read_text("utf-8")
source = source.replace("b207", "b209").replace("B207", "B209")
source = source.replace("b9228b49c381aa1ddbd9478e49e4d9996cbe5420",
                        "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f")
source = source.replace("5818", "5830").replace("5812", "5824")
effective = F / "b209-reverse-word-screen-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
