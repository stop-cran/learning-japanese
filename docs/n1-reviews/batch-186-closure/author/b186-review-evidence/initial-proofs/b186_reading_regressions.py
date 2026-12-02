"""Reproduce the four captured B186 exposures against the corrected target states."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b185_reading_regressions.py").read_text("utf-8")
source = source.replace("b185", "b186").replace("B185", "B186")
source = source.replace("b186-author-draft-before-reading-corrections.zip",
                        "b186-author-draft-before-corrections.zip")
source = source.replace('"on"', "kind")
start = source.index("cases = {")
end = source.index("\nrows, bindings", start)
source = source[:start] + '''cases = {
    "紋": ("on", "ぶん", ["糸", "紅", "終"], ["父", "六", "大"]),
    "紛": ("kun", "みだれる", ["糸", "級", "切"], ["力", "八", "父"]),
    "網": ("on", "ぼう", ["糸", "細", "終"], ["日", "月", "口"]),
    "繊": ("on", "ちん", ["紙", "級", "終"], ["来", "東", "車"]),
}''' + source[end:]
source = source.replace("(probe, old_choices, new_choices)", "(kind, probe, old_choices, new_choices)")
source = source.replace('"kanji": ch, "state": state,', '"kanji": ch, "kind": kind, "state": state,')
source = source.replace('"capturedTargetSha256":', '"capturedTargetRawSha256":')
before = '"currentTargetManifestSha256": manifest["files"][f"kanji/{ch}.md"],'
assert source.count(before) == 1
source = source.replace(before, before + '\n            "currentTargetRawSha256": hashlib.sha256((root / "kanji" / (ch + ".md")).read_bytes()).hexdigest(),')
start = source.index('    "inventoryEvidence": ')
end = source.index('\n    "legacyDiagnosticReconciliation":', start)
source = source[:start] + (
    '    "inventoryEvidence": "All four probes are actual Kanjipedia character readings. '
    'They remain outside the frozen practice projection but must not be offered as wrong answers '
    'in the inspected named pools. Raw target hashes and canonical manifest hashes are explicit.",'
) + source[end:]
effective = files / "b186-reading-regressions-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
