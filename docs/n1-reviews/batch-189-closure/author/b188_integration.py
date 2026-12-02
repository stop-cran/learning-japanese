"""Bind accepted B188 to live main, retaining the exact reviewed runtime path set."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b188").replace("B175", "B188").replace("batch-175", "batch-188")
before = 'review = (files / "b188-review-runs" / "followup-snapshot").read_text("ascii").strip()'
assert source.count(before) == 1
source = source.replace(before, 'acceptance = json.loads((files / "b188-acceptance.json").read_bytes())\n'
                       'assert acceptance["actionableUnresolved"] == []\n'
                       'review = acceptance["snapshot"]')
before = "assert len(paths) == 45"
assert source.count(before) == 1
source = source.replace(before, '''expected_paths = {row["article"] for row in ledger["changedReusedPassages"]}
expected_paths.update(row["article"] for row in ledger["supportMappings"] if row["newArticle"])
expected_paths.update(f"kanji/{ch}.md" for ch in ledger["membership"])
expected_paths.update(f"strokes/{ch}.json" for ch in ledger["membership"])
assert set(paths) == expected_paths, (set(paths) - expected_paths, expected_paths - set(paths))''')
before = "counts[upstream] == 768 and counts[head] == 778"
assert source.count(before) == 1
source = source.replace(before, 'counts[upstream] == ledger["accounting"]["publishedPendingRecordsWithCards"] '
                       'and counts[head] == counts[upstream] + len(ledger["membership"])')
source = source.replace('["git", "-c", "core.quotepath=false", *args]',
                        '["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args]')
exec(compile(source, str(files / "b188-integration-effective.py"), "exec"))
