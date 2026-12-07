"""Extend immutable author custody; seal only after accepted expanded reviews."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
assert sys.argv[1:] in (["--check"], ["--seal"])
sealing = sys.argv[1] == "--seal"
initial_path = F / "b210-initial-custody.json"
assert sha(initial_path.read_bytes()) == "02f89076b4a515514a689bb164bc919ab4aad09e1fd7c5d4c1e9a46e2bb1a115"
plan = json.loads(initial_path.read_bytes())
entries, raw_map = plan["files"], plan["rawInputMap"]
excluded = plan["excludedGeneratedOrPublisherPayloads"]
assert len(entries) == 727 and plan["packetFiles"] == 306 and len(raw_map) == 421
for row in entries.values():
    assert sha((F / row["source"]).read_bytes()) == row["sha256"], row["source"]
git = lambda *args: subprocess.check_output(["git", "-c", "core.longpaths=true", *args]).decode().strip()
head = git("rev-parse", "HEAD")
assert head == "8e681945b0c762b3504be9428eb998f1834bc587" and not git("status", "--porcelain")
acceptance_path = F / "b210-acceptance.json"
if sealing:
    acceptance = json.loads(acceptance_path.read_bytes())
    assert acceptance["snapshot"] == acceptance["integratedSnapshot"] == head
    assert acceptance["actionableOpenFindings"] == acceptance["pendingReportClarifications"] == []
    assert acceptance["reviewsAccepted"] == ["correctness", "consistency", "comprehensibility"]


def add(target, path, expected=None):
    name = path.relative_to(F).as_posix()
    raw = path.read_bytes()
    digest = sha(raw)
    assert expected is None or digest == expected, name
    assert target not in entries
    entries[target] = {"source": name, "sha256": digest, "bytes": len(raw)}


for label, folder in (("expanded-common", "b210-packet-8e681945b0c7"),
                      ("expanded-mechanical", "b210-mechanical-8e681945b0c7")):
    directory = F / folder
    inventory = json.loads((directory / "inventory.json").read_bytes())
    for name, row in inventory.items():
        assert (directory / name).stat().st_size == row["bytes"]
        add(f"evidence/{label}/{name}", directory / name, row["sha256"])
    add(f"evidence/{label}/inventory.json", directory / "inventory.json")
    plan["packetFiles"] += len(inventory) + 1
assert plan["packetFiles"] == 623
public_provenance = json.loads((F / "b210-public-reports/derivative-provenance.json").read_bytes())
unsafe_reports = set(public_provenance["originals"])


def track(path):
    path = path.resolve()
    assert path.is_relative_to(F.resolve()) and path.is_file()
    name = path.relative_to(F.resolve()).as_posix()
    assert name not in unsafe_reports, name
    raw = path.read_bytes()
    digest = sha(raw)
    generated = path.suffix in {".bin", ".jar", ".zip", ".class"} or path.name.endswith("-input.tsv")
    publisher_image = name.startswith("b210-publisher-glyph/")
    if generated or publisher_image:
        if name in excluded:
            assert excluded[name]["sha256"] == digest, name
        else:
            excluded[name] = {
                "sha256": digest, "bytes": len(raw),
                "disposition": "Publisher image stays local." if publisher_image else
                "Generated payload omitted; preserve checksum, generator and source bindings.",
            }
    elif name in raw_map:
        assert raw_map[name]["sha256"] == digest, name
    else:
        assert path.suffix in {".json", ".txt", ".py", ".kt", ".tsv", ".xml", ".md",
                               ".diff", ".log", ".html", ".png", ".svg"} or path.name == "LICENSE", name
        target = f"evidence/raw/{len(raw_map) + 1:04d}-{path.name}"
        add(target, path, digest)
        raw_map[name] = {"archive": target, "sha256": digest}


excluded_folders = {"b210-review-runs", "b210-packet-bb68643ca658", "b210-mechanical-bb68643ca658",
                    "b210-packet-8e681945b0c7", "b210-mechanical-8e681945b0c7"}
for folder in sorted(path for path in F.glob("b210-*") if path.is_dir() and path.name not in excluded_folders):
    assert not folder.name.startswith(("b210-ci-", "b210-zip-", "b210-checkpoint")), folder.name
    for path in sorted(path for path in folder.rglob("*") if path.is_file()):
        track(path)
for pattern in ("b210*.json", "b210*.txt", "b210*.py", "b210*.kt"):
    for path in sorted(F.glob(pattern)):
        if path.name != "b210-corrected-custody.json":
            track(path)
for name in ("b188_ci_run.py", "b171_manifest_evidence.py"):
    track(F / name)
assert len(entries) == plan["packetFiles"] + len(raw_map)
destination = ROOT / "docs" / "n1-reviews" / "batch-210-closure"
longest = max(len(str(destination.joinpath(*name.split("/")))) for name in entries)
assert longest < 260
if sealing:
    plan.update(
        initialSnapshot=plan["snapshot"], initialContentVersion=plan["contentVersion"],
        snapshot=head, contentVersion=acceptance["contentVersion"],
        learnerReviewedSnapshot=head, integratedSnapshot=head,
        initialAuthorPlanSha256=sha(initial_path.read_bytes()), acceptanceSha256=sha(acceptance_path.read_bytes()),
        publicReportDerivative=public_provenance,
        payloadBytes=sum(row["bytes"] for row in entries.values()), longestPlannedAbsolutePath=longest,
        limits="All727 initial artifacts remain intact. Added correction/source/native/render evidence is separate. Original reports and receipts are copied to named report paths, except the explicitly labeled proprietary-definition derivative; its untouched originals stay local. Private events/reasoning and generated binary payloads are not published. Custody is not another review or delivery.",
    )
    target = F / "b210-corrected-custody.json"
    assert not target.exists()
    target.write_bytes(encode(plan))
print(json.dumps({"mode": sys.argv[1], "snapshot": head, "files": len(entries),
                  "initialFiles": 727, "packetFiles": plan["packetFiles"],
                  "excludedPayloads": len(excluded), "longestAbsolutePath": longest,
                  "payloadBytes": sum(row["bytes"] for row in entries.values()), "sealed": sealing}))
