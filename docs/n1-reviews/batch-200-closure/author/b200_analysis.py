"""Reproduce baseline diagnostics while preserving raw B200 failures."""
import sys
from pathlib import Path

F = Path(__file__).parent
kind = sys.argv.pop(1)
if kind == "local":
    source = (F / "b192-local-effective.py").read_text("utf-8")
    source = source.replace("b192-", "b200-").replace("batch-192", "batch-200")
    a = source.index("expected_aliases =")
    b = source.index("assert set(expected_components)", a)
    source = source[:a] + '''
expected_aliases = {"頻": ("しきりに", "頻りに", "しき.りに")}
expected_warnings = {
    f"kanji/{ch}.md: {raw} example {word} does not declare {ch} in kanji:"
    for ch, (word, spelling, raw) in expected_aliases.items()
}
expected_components = dict(zip("韻須頑頒頻顧餓駆駒騎",
    ["員", None, "元", "分", None, "雇", "我", "區", "句", "奇"], strict=True))
''' + source[b:]
    a, b = source.index("    structure = {"), source.index("    grade =")
    source = source[:a] + '    structure = ["compound" if ch in "須頻" else "phonetic-compound"]\n' + source[b:]
    source = source.replace(
        'entry["formation"]',
        '"See the inspected Kanjipedia account in batch-200-external-evidence.json."',
    ).replace("== 15", "== 18")
    a = source.index("resolved_baseline_errors =")
    b = source.index('assert set(baseline_reports["draft"]["warnings"])', a)
    source = source[:a] + '''
resolved_baseline_errors = []
assert baseline_reports["base"]["errors"] == baseline_reports["draft"]["errors"], baseline_reports
for reused in ledger["changedReusedPassages"]:
    name = Path(reused["article"]).stem
    before_cards, after_cards = (base_k, kc) if reused["article"].startswith("kanji/") else (base_w, wc)
    assert before_cards[name][0] == after_cards[name][0], reused["article"]
''' + source[b:]
elif kind == "meta":
    source = (F / "b193_meta_delta.py").read_text("utf-8")
    source = source.replace("b193", "b200").replace("batch-193", "batch-200")
    source = source.replace(
        'record["snapshot"][:12]',
        'json.loads((root / "manifest.json").read_bytes())["contentVersion"]',
    )
    source = source.replace(
        'print(json.dumps(record,ensure_ascii=False))',
        '''record.update(
    snapshot=None,
    observedHead=subprocess.check_output(["git","rev-parse","HEAD"]).decode().strip(),
    uncommittedChangesIncluded=True,
    contentVersion=json.loads((root/"manifest.json").read_bytes())["contentVersion"],
    currentScanHashes={name:__import__("hashlib").sha256((root/name).read_bytes()).hexdigest()
                      for name in sorted(set(cards)|{f"kanji/{c}.md" for c in l["membership"]})})
print(json.dumps(record,ensure_ascii=False))''',
    )
else:
    raise ValueError(kind)
effective = F / ("b200-" + kind + "-effective.py")
effective.write_text(source, encoding="utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
