"""Batch-local adaptations of the retained selectors and archive checks."""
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
    s = s.replace("b172-gates-", "b193-gates-").replace("batch-172-", "batch-193-").replace('"172"', '"193"')
    start = s.index("verified_additions = ")
    end = s.index("steps = ", start)
    s = s[:start] + '''extra = []
for ch,row in ledger["sources"]["characterEntries"].items():
    extra += ["--extra", ch+"="+",".join(dict.fromkeys(row["readings"]+ledger["sources"]["readingSafetyAdditions"].get(ch,[])))]
(out/"supplemental-readings.json").write_text(json.dumps({"extraArgs":extra,"additionalInventory":ledger["sources"]["readingSafetyAdditions"]},ensure_ascii=False,indent=2),"utf-8")
''' + s[end:]
elif kind == "word-reading":
    s = s.replace("batch-192-progress", "batch-193-progress").replace("b192-word-reading-proof", "b193-word-reading-proof").replace('("謀反", "誠に")','("貫き通す", "貞節")')
elif kind == "word-meaning":
    s = s.replace("b191","b193").replace("B191","B193").replace("batch-191","batch-193").replace("seventeen new words","twelve new words").replace("b193-native-Words.kt","b192-native-Words.kt")
    sys.argv.insert(1,kind)
elif kind in ("reverse","kanji-meaning"):
    s = s.replace("B190","B193").replace("b190","b193").replace("batch-190","batch-193").replace('"batch": 190','"batch": 193').replace("b193-native-QuizBuilder.kt","b192-native-QuizBuilder.kt")
elif kind in ("manifest","preview","capture"):
    s = s.replace("B191","B193").replace("b191","b193").replace("batch-191","batch-193")
exec(compile(s, str(template), "exec"))
