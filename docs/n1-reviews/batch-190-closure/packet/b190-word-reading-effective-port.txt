"""Check B190 word readings with native exact-string deduplication semantics."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_word_reading_proof.py").read_text("utf-8")
source = source.replace("b173", "b190").replace("batch-173", "batch-190")
source = source.replace('if word == "措置"', 'if word in ("藩", "恐れ", "褐色")')
source = source.replace("7b547e97af1ed611681a2ae58f92f34ddc352f8e", "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5")
start = source.index("print(json.dumps(")
source = source[:start] + '''print(json.dumps({"newTargets": len(rows), "sampledDraws": 100 * len(rows),
                  "reverseChecks": len(reverse), "problems": failures}, ensure_ascii=False))
assert not failures
'''
exec(compile(source, str(files / "b190-word-reading-proof-effective.py"), "exec"))
