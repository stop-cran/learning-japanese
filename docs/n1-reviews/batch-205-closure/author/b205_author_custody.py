"""Extend initial custody with already recorded author proofs and rejected trials."""
from pathlib import Path
import hashlib
import json
import subprocess

F = Path(__file__).parent
SNAPSHOT = "1319c8e35ea327d6c9742c0a6ca7d9d3b1a875b1"
sha = lambda value: hashlib.sha256(value).hexdigest()
initial = F / "b205-initial-custody.json"
plan = json.loads(initial.read_bytes())
assert plan["snapshot"] == SNAPSHOT
entries, raw_map, excluded = plan["files"], plan["rawInputMap"], plan["excludedGeneratedBinaries"]
initial_count = len(entries)
checked = {}


def track(name, expected=None):
    source = F.joinpath(*name.split("/")).resolve()
    assert source.is_relative_to(F.resolve()) and source.is_file(), name
    raw = source.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, name
    checked[name] = digest
    if source.suffix in {".bin", ".jar", ".zip"}:
        excluded[name] = {
            "sha256": digest, "bytes": len(raw),
            "disposition": "Generated local input/compiler/recovery archive; retain its checksum, code, exact source and execution bindings, not this generated payload.",
        }
    elif name in raw_map:
        assert raw_map[name]["sha256"] == digest, name
    else:
        target = f"evidence/raw/{len(raw_map) + 1:03d}-{source.name}"
        assert target not in entries
        entries[target] = {"source": name, "sha256": digest, "bytes": len(raw)}
        raw_map[name] = {"archive": target, "sha256": digest}


author_raw = subprocess.check_output([
    "git", "show", SNAPSHOT + ":docs/n1-sources/batch-205-author-checks.json"
])
author = json.loads(author_raw)
for name, expected in author["artifactBindings"].items():
    track(name, expected)
for folder in (
    "b205-native-source-preselection-v1",
    "b205-native-reading/author-v3/compiler",
    "b205-native-meaning/compiler",
    "b205-native-words-v2/compiler",
    "b205-native-upstream-custody",
    "b205-format-trial1",
    "b205-format-trial2",
):
    paths = sorted(p for p in (F / folder).iterdir() if p.is_file())
    assert paths, folder
    for path in paths:
        assert path.suffix in {".kt", ".json", ".txt", ".jar", ".py", ".md", ".png", ".html"}, path
        track(path.relative_to(F).as_posix())
for name in (
    "b205-author-scorecard-round0-input.json",
    "b205-author-scorecard-round0.json",
    "b205-formal-round0-articles.zip",
    "b205-review-packet-verification.json",
    "b205-glyph-check-1319c8e35ea3.json",
    "b205-whitespace-diagnostic.json",
    "b205-review-receipt-startup-before.txt",
    "b205-review-receipt-startup-after.txt",
):
    track(name)
try:
    track("b205-author-scorecard-round0.json", "0" * 64)
except AssertionError:
    negative = "Changed expected evidence hash rejected before adding a binding."
else:
    raise AssertionError("Corrupt evidence expectation accepted")
assert len(entries) == plan["packetFiles"] + len(raw_map)
destination = Path.cwd() / "docs" / "n1-reviews" / "batch-205-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
plan.update(
    initialPlanSha256=sha(initial.read_bytes()),
    authorChecksGitSha256=sha(author_raw),
    checkedAuthorInputs=checked,
    negativeControl=negative,
    payloadBytes=sum(row["bytes"] for row in entries.values()),
    longestPlannedAbsolutePath=longest,
    limits="Additive initial/author custody preparation only, not final closure, acceptance or publication. Original failures, rejected formatting trials and below-target scoring remain intact. Later revised content, independent reports and confirmation evidence still require separate bindings.",
)
target = F / "b205-author-custody.json"
assert not target.exists()
target.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "packetFiles": plan["packetFiles"], "plannedFiles": len(entries),
    "additionalAuthorFiles": len(entries) - initial_count,
    "excludedGeneratedBinaries": len(excluded), "payloadBytes": plan["payloadBytes"],
    "longestAbsolutePath": longest, "sha256": sha(target.read_bytes()),
}))
