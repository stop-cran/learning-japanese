"""Use retained bounded checks with B202's ledger and exact current corpus."""
import sys
from pathlib import Path

files = Path(__file__).parent
kind = sys.argv.pop(1)
templates = {
    "gates": "b172_gates.py", "reverse": "b190-reverse-effective.py",
    "word-reading": "b192-word-reading-effective.py", "kanji-meaning": "b190-kanji-meaning-effective.py",
    "word-meaning": "b191_extra_proofs.py", "manifest": "b191_manifest.py",
    "preview": "b191_preview.py", "capture": "b191_capture_preview.py",
}
template = files / templates[kind]
s = template.read_text("utf-8")
if kind == "gates":
    s = s.replace("b172-gates-", "b202-gates-").replace("batch-172-", "batch-202-").replace('"172"', '"202"')
    start, end = s.index("verified_additions = "), s.index("steps = ")
    s = s[:start] + '''extra = []
for ch,row in ledger["sources"]["characterEntries"].items():
    extra += ["--extra", ch+"="+",".join(dict.fromkeys(row["readings"]+ledger["sources"]["readingSafetyAdditions"].get(ch,[])))]
reused_safety = ledger["sources"]["reusedReadingSafetyAdditions"]
for ch, readings in reused_safety.items():
    extra += ["--extra", ch+"="+",".join(readings)]
safety_members = members + list(reused_safety)
changed = list(dict.fromkeys(changed + list(reused_safety)))
(out/"supplemental-readings.json").write_text(json.dumps({
    "extraArgs":extra, "additionalInventory":ledger["sources"]["readingSafetyAdditions"],
    "reusedAdditionalInventory":reused_safety},ensure_ascii=False,indent=2),"utf-8")
''' + s[end:]
    for name in ("reading_exposure", "reading_options"):
        before = next(line for line in s.splitlines() if line.startswith(f'    ("{name}", '))
        assert "*members]" in before
        s = s.replace(before, before.replace("*members]", "*safety_members]"), 1)
elif kind == "word-reading":
    s = s.replace("batch-192-progress", "batch-202-progress").replace("b192-word-reading-proof", "b202-word-reading-proof").replace('("謀反", "誠に")', '("一之宮", "亨通")')
elif kind == "word-meaning":
    s = s.replace("b191", "b202").replace("B191", "B202").replace("batch-191", "batch-202").replace("seventeen new words", "five new words").replace("b202-native-Words.kt", "b192-native-Words.kt")
    sys.argv.insert(1, kind)
elif kind in ("reverse", "kanji-meaning"):
    s = s.replace("B190", "B202").replace("b190", "b202").replace("batch-190", "batch-202").replace('"batch": 190', '"batch": 202').replace("b202-native-QuizBuilder.kt", "b192-native-QuizBuilder.kt").replace("ten new kanji", "five new kanji")
elif kind in ("manifest", "preview", "capture"):
    s = s.replace("B191", "B202").replace("b191", "b202").replace("batch-191", "batch-202")
effective = files / f"b202-{kind}-effective.py"
effective.write_text(s, "utf-8", newline="\n")
exec(compile(s, str(effective), "exec"))
