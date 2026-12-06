"""Extend B206 custody with author evidence and the lossless visual-review aid."""
import hashlib
import json
import subprocess
from pathlib import Path

F = Path(__file__).parent
SNAPSHOT = "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
initial = F / "b206-initial-custody.json"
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
    if source.suffix in {".bin", ".jar", ".zip", ".class"}:
        excluded[name] = {
            "sha256": digest, "bytes": len(raw),
            "disposition": "Generated local input/compiler/recovery payload; retain its checksum, code, source and execution bindings, not this binary.",
        }
    elif name in raw_map:
        assert raw_map[name]["sha256"] == digest, name
    else:
        assert source.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".xml", ".md", ".log", ".html", ".png"} or source.name == "LICENSE", name
        target = f"evidence/raw/{len(raw_map) + 1:03d}-{source.name}"
        assert target not in entries
        entries[target] = {"source": name, "sha256": digest, "bytes": len(raw)}
        raw_map[name] = {"archive": target, "sha256": digest}


author_raw = subprocess.check_output([
    "git", "show", SNAPSHOT + ":docs/n1-sources/batch-206-author-checks.json"
])
author = json.loads(author_raw)
assert author["contentVersion"] == "f908699273b0b8a7"
for name, expected in author["artifactBindings"].items():
    track(name, expected)
for folder in (
    "b205-native-source-preselection-v1",
    "b206-native-preselection-reading-v1/compiler",
    "b206-native-meaning/compiler",
    "b206-native-words/compiler",
    "b206-carried-reverse-word-v2",
    "b206-carried-ureshii-v1",
    "b206-freeze-gates-v1",
    "b206-review-plates-27f0c05ca057",
):
    paths = sorted(p for p in (F / folder).iterdir() if p.is_file())
    assert paths, folder
    for path in paths:
        track(path.relative_to(F).as_posix())
for folder in ("b206-document-scores", "b206-format-trial3"):
    paths = sorted(p for p in (F / folder).rglob("*") if p.is_file())
    assert paths, folder
    for path in paths:
        track(path.relative_to(F).as_posix())
for name in (
    "b206-review-freeze.json",
    "b206-review-inputs-seal.json",
    "b206-panel-state.json",
    "b206-manifest-27f0c05ca057.json",
    "b206-review-freeze-packages.txt",
    "b206-plate-binding-diagnostic.json",
    "b206-plate-line-ending-proof.json",
):
    track(name)
try:
    track("b206-document-scores/round-0.json", "0" * 64)
except AssertionError:
    negative = "A deliberately incorrect expected digest was rejected before altering the custody map."
else:
    raise AssertionError("Corrupt evidence expectation accepted")
assert len(entries) == plan["packetFiles"] + len(raw_map)
destination = Path.cwd() / "docs" / "n1-reviews" / "batch-206-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
plan.update(
    initialPlanSha256=sha(initial.read_bytes()), authorChecksGitSha256=sha(author_raw),
    checkedAuthorInputs=checked, negativeControl=negative,
    payloadBytes=sum(row["bytes"] for row in entries.values()), longestPlannedAbsolutePath=longest,
    limits="Additive custody preparation only, not acceptance, review completion or publication. Original diagnostics, rejected formatting trials and below-target scoring are retained. The visual plates are lossless copies, not new browser captures or proof of reviewer exposure. Independent reports and any later revisions require separate bindings.",
)
target = F / "b206-author-custody.json"
assert not target.exists()
target.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "packetFiles": plan["packetFiles"], "plannedFiles": len(entries),
    "additionalAuthorFiles": len(entries) - initial_count,
    "excludedGeneratedBinaries": len(excluded), "payloadBytes": plan["payloadBytes"],
    "longestAbsolutePath": longest, "sha256": sha(target.read_bytes()),
}))
