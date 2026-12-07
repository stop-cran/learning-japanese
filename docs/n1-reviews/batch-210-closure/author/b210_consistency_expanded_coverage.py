"""Include complete new bodies delivered through independently verified diff views."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b210_consistency_expanded_coverage_v1.py").read_text("utf-8")
marker = 'assert {"kanji/印.md", "words/押印.md", "words/捺印.md"} <= set(articles), sorted(articles)'
assert source.count(marker) == 1
source = source.replace(marker, '''
diff_names = ("revision-from-initial-01.txt", "revision-from-initial-02.txt")
assert all("common/" + name in receipt["completeTextFiles"] for name in diff_names)
diff_text = "".join((packet / name).read_text("utf-8") for name in diff_names)
added = "\\n".join(line[1:] for line in diff_text.splitlines()
                  if line.startswith("+") and not line.startswith("+++")) + "\\n"
for name in ("words/押印.md", "words/捺印.md"):
    body = subprocess.check_output(["git", "-c", "core.longpaths=true", "show",
                                    receipt["snapshot"] + ":" + name]).decode("utf-8")
    assert body in added, name
    articles[name] = {
        "normalizedBodySha256": sha(body.strip().encode()),
        "toolCalls": [view["toolCallId"] for view in receipt["views"]
                      if view["source"] in {"common/" + item for item in diff_names}],
        "extent": "Complete new body in the fully returned direct-view revision diff.",
    }
''' + marker)
source = source.replace(
    '"This matcher credits shell-returned full bodies and entries only; direct views, selected contexts and catalog scans have other extents."',
    '"This matcher credits shell-returned full bodies/entries and two complete new bodies in verified direct-view diffs. The initial shell-only matcher failed because it did not handle diff-prefixed delivery; its unchanged source is retained. Selected contexts and catalog scans have other extents."')
source = source.replace(
    'assert len(probes) == 1 and wrong_root',
    'assert len(probes) == 2 and wrong_root')
source = source.replace(
    '"disposition": "Raw Git bytes were initially compared with normalized manifest hashes; later calls traced CRLF normalization and confirmed all26 runtime paths. This was an analysis-probe failure, not a candidate validation failure."',
    '"disposition": ("An implicit Windows text decoder failed after returning the learner/family comparisons; the next call used explicit UTF-8 and completed the rubric and retained-diff check." if "UnicodeDecodeError" in output else "Raw Git bytes were initially compared with normalized manifest hashes; later calls traced CRLF normalization and confirmed all26 runtime paths. This was an analysis-probe failure, not a candidate validation failure.")')
exec(compile(source, str(F / "b210-consistency-expanded-coverage-effective.py"), "exec"))
