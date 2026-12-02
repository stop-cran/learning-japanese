"""Preserve the rejected six-choice draft and verify the supported three-choice repair."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b189_reverse_repair.py").read_text("utf-8")
source = source[:source.index("\nprevious = json.loads(")]
source = source.replace("== 53", "== 54")
source = source.replace('"b189-author-initial"', '"b189-author-six-choice"')
source = source.replace('"b189-author-draft-before-corrections.json"', '"b189-author-draft-before-trio.json"')
source = source.replace('proposal = ["急", "能", "息", "月", "北", "小"]',
                        'proposal = ["月", "北", "小"]')
source = source.replace('== proposal[:3]', '== ["急", "能", "息", "月", "北", "小"]')
source = source.replace('if phase == "proposed" and ch == "態":\n            fm["distractors"] = proposal',
                        'if ch == "態":\n            fm["distractors"] = proposal if phase == "proposed" else ["急", "能", "息"]')
source = source.replace('"b189-reading-plan.json"', '"b189-reading-plan-trio.json"')
source = source.replace(
    "Preserve the three original curated comparisons and add three real starter shape comparisons. No metadata reading or exclusion changes.",
    "Replace the original curated trio with three inspected starter shape comparisons; retain original comparison prose, metadata readings, curation and exclusions. The current auditor requires exactly three recorded replacements.",
)
source += '\nprint(json.dumps({"cases": len(cases), "proposedWrongKeyCases": sum(row["reachableAsWrong"] for row in cases if row["phase"] == "proposed"), "preservedPaths": len(paths)}))\n'
exec(compile(source, str(files / "b189-trio-plan-effective.py"), "exec"))
