"""Check B179 word readings using the exact native-dedup model."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_word_reading_proof.py").read_text("utf-8").replace("b173", "b179").replace("batch-173", "batch-179")
source = source.replace('if word == "措置"', 'if word in ("溝", "漆")')
start = source.index("print(json.dumps(")
source = source[:start] + '''print(json.dumps({"newTargets": len(rows), "sampledDraws": 100 * len(rows),
                  "reverseChecks": len(reverse), "problems": failures}, ensure_ascii=False))
assert not failures
'''
exec(compile(source, str(files / "b179-word-reading-proof-effective.py"), "exec"))
