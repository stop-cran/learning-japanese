"""Carry the frozen reading RED/GREEN forward to the current native rerun."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b203_author_diagnostics.py").read_text("utf-8")
before = 'assert green["contentVersion"] == json.loads((root / "manifest.json").read_bytes())["contentVersion"]'
after = '''assert green["contentVersion"] == "7d8b2fc06b7b797a"
current_green_path = reading_dir / run_label / "report.json"
current_green = json.loads(current_green_path.read_bytes())
assert current_green["exitCode"] == 0
assert current_green["contentVersion"] == json.loads((root / "manifest.json").read_bytes())["contentVersion"]
assert current_green["compiledSourceSha256"] == green["compiledSourceSha256"]
assert current_green["compiledJarSha256"] == green["compiledJarSha256"]
assert set(current_green["allKanjiHashes"]) == set(green["allKanjiHashes"])
assert sorted(name for name in green["allKanjiHashes"]
              if green["allKanjiHashes"][name] != current_green["allKanjiHashes"][name]) == [
                  "kanji/亮.md", "kanji/伍.md", "kanji/伽.md"]
current_stdout = (reading_dir / run_label / "stdout.tsv").read_bytes()
assert sha(current_stdout) == current_green["stdoutSha256"]
assert current_stdout.decode("utf-8").splitlines()[-1] == "result\\t2033\\t118\\t23\\t1472\\t0"
'''
assert source.count(before) == 1
source = source.replace(before, after)
before = '"baseCommit": base, "contentVersion": green["contentVersion"],'
assert source.count(before) == 1
source = source.replace(before, '"baseCommit": base, "contentVersion": current_green["contentVersion"],')
before = 'out = files / f"b203-{run_label}-diagnostics.json"'
after = '''record["readingReconciliation"]["currentConfirmation"] = {
    "reportSha256": sha(current_green_path.read_bytes()),
    "contentVersion": current_green["contentVersion"],
    "stdoutSha256": sha(current_stdout),
    "draws": 1472, "pools": 23, "hits": 0,
    "scope": "A fresh execution on the current draft. The original isolated RED/GREEN remains unchanged; only the three stated kanji blobs changed afterward.",
}
out = files / f"b203-{run_label}-diagnostics.json"'''
assert source.count(before) == 1
source = source.replace(before, after)
effective = F / "b203-author-final-diagnostics-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
