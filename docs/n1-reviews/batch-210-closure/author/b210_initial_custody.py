"""Adapt the inspected custody routine to the unchanged B210 candidate."""
from pathlib import Path
import subprocess
import sys

F = Path(__file__).parent
source = (F / "b209-initial-custody-effective.py").read_text("utf-8")
assert 'SHA = "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e"' in source
source = source.replace("b209", "b210").replace("batch-209", "batch-210")
source = source.replace("b844f9b66ce9a01855f5dd07a466ca3d22f22e1e",
                        "bb68643ca658ebbc8b895b06778a4246c76bdfed")
source = source.replace('"a2108c4cfdb10a72"', '"ae1dc7be3dcf87fb"')
start = source.index("folders = (\n")
end = source.index("\nfor folder in folders:", start)
source = source[:start] + '''folders = (
    "b210-context", "b210-context-supplement", "b210-research",
    "b210-prepared-v1", "b210-prepared-v2", "b210-source-completion-v1",
    "b210-draft-v1", "b210-draft-v2",
    "b210-native-kanji-v1", "b210-native-words-v1",
    "b210-native-type-draft-v1", "b210-native-type-draft-v2",
    "b210-gates-draft-v2", "b210-freeze-gates-v1",
    "b210-author-checks-v1", "b210-author-checks-v2",
    "b210-author-v2-preview", "b210-author-v2-render",
    "b205-native-source-preselection-v1",
    "b210-policy-evidence-v1",
)''' + source[end:]
source = source.replace('track(F / "b210-live-base-confirmation-v3.json", "0" * 64)',
                        'track(F / "b210-review-freeze.json", "0" * 64)')
old = "Initial source, author, failed-attempt and packet custody only. Six-member drafts, the source-capture correction, withdrawn 悌 proof and five-member candidate are distinct. The retired unexecuted completion script is not a completed scoring run. No repository copy, review acceptance or publication. Later review reports/corrections need additional bindings. No private event transcript or complete proprietary publisher page is included."
new = ("Initial author/source/packet custody only. The v1 draft, v2 filler correction, "
       "failed-attempt diagnostics and signed candidate are distinct. The five current "
       "native v2 runs do not silently replace their v1 predecessors. Policy evidence "
       "was captured after the first correctness review and is not part of the frozen "
       "blind packet. The 47 full-page/table captures and four contact sheets are not "
       "a claim of 51 independent pixel inspections. No repository copy, review acceptance "
       "or publication. Original review reports remain local and require later separate "
       "bindings and a short-quotation check before public archival. No private event "
       "transcript or complete proprietary publisher page is included.")
assert old in source
source = source.replace(old, new)
source = source.replace('before = len(entries), len(raw_map), len(excluded)',
                        'track(F / "b209-initial-custody-effective.py")\n'
                        'before = len(entries), len(raw_map), len(excluded)', 1)
assert "Six-member" not in source and "b210-live-base" not in source
target = F / "b210-initial-custody-effective.py"
assert not target.exists()
target.write_text(source, "utf-8", newline="\n")
subprocess.run([sys.executable, "-B", "-X", "utf8", str(target)], check=True)
