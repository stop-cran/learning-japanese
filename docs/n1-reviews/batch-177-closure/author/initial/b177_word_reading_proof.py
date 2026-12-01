"""Include the two verified Daijisen alternatives in B177's exact native-dedup model."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_word_reading_proof.py").read_text("utf-8").replace("b173", "b177").replace("batch-173", "batch-177")
needle = "\n\nrows, failures = [], []"
assert source.count(needle) == 1
source = source.replace(needle, '''

external = json.loads((root / "docs/n1-sources/batch-177-external-evidence.json").read_bytes())["additionalWordReadings"]
pinned_attested = attested
def attested(word):
    return pinned_attested(word) | set(external.get(word, {}).get("readings", []))

rows, failures = [], []''')
source = source.replace('if word == "措置"', 'if word in ("水槽", "日没")')
source = source.replace('"newTargets": rows,', '"additionalSourceReadings": external, "newTargets": rows,')
start = source.index("print(json.dumps(")
source = source[:start] + '''print(json.dumps({"newTargets": len(rows), "sampledDraws": 100 * len(rows),
                  "reverseChecks": len(reverse), "problems": failures,
                  "externalAlternatives": external}, ensure_ascii=False))
assert not failures
'''
exec(compile(source, str(files / "b177-word-reading-proof-effective.py"), "exec"))
