"""Prepare, sign and bind the one-line residual from the serial correctness replay."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
initial = "af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33"
article = "kanji/藩.md"
ledger_path = root / "docs/n1-sources/batch-190-progress.json"
old = "The historical enclosure meaning is separate from the modern domain explanation."
new = "The enclosure meaning is listed separately from the domain sense."


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "-c", "core.autocrlf=false", *args])


mode = sys.argv[1]
if mode == "prepare":
    assert git("rev-parse", "HEAD").decode().strip() == initial
    before = git("show", initial + ":" + article).decode().replace("\r\n", "\n")
    assert before.count(old) == 1
    assert (root / article).read_text("utf-8") == before.replace(old, new)
    ledger = json.loads(ledger_path.read_bytes())
    assert "confirmationResidual" not in ledger["sources"]["reviewCorrections"]
    ledger["sources"]["reviewCorrections"]["confirmationResidual"] = {
        "snapshot": initial,
        "finding": "The complete serial correctness replay found a remaining Notes line implying the unsupported enclosure/domain chronology.",
        "article": article, "before": old, "after": new,
        "scope": "One sentence only; no selector, reading, title, source-family or mapping changes.",
        "status": "Authored; bounded original-correctness confirmation still required.",
    }
    ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
    state = json.loads((files / "b190-panel-state.json").read_bytes())
    packet = Path(state["packet"])
    out = files / "b190-review-evidence/first-confirmation-proofs"
    out.mkdir(exist_ok=False)
    bindings = json.loads((packet / "confirm-selector-binding.json").read_bytes())["freshCorrectedProofHashes"]
    for name in (f"b190-manifest-{initial[:12]}.json", f"b190-package-check-{initial[:12]}.txt"):
        bindings[name] = hashlib.sha256((files / name).read_bytes()).hexdigest()
    for name, digest in bindings.items():
        raw = (files / name).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        (out / name).write_bytes(raw)
    (out / "inventory.json").write_text(json.dumps(bindings, indent=2) + "\n", "utf-8")
    print(json.dumps({"changedLearnerSentences": 1, "preservedProofFiles": len(bindings)}))
elif mode == "freeze":
    source = (files / "b185_freeze_corrections.py").read_text("utf-8")
    source = source.replace("b185", "b190").replace("B185", "B190").replace("batch-185", "batch-190")
    marker = 'initial = json.loads((files / "b190-panel-state.json").read_bytes())["snapshot"]'
    assert source.count(marker) == 1
    source = source.replace(marker, f"initial = {initial!r}")
    start = source.index('expected = set(')
    end = source.index('assert set(git("diff", "--name-only")', start)
    source = source[:start] + (
        'expected = {"kanji/藩.md", "manifest.json", "docs/n1-sources/batch-190-progress.json"}\n'
    ) + source[end:]
    source = source.replace("Correct N1 batch 185 review findings", "Align remaining N1 B190 origin note")
    start = source.index('    "-m", "Defer the optional')
    end = source.index('\n    "-m", "Co-authored-by:', start)
    source = source[:start] + (
        '    "-m", "Remove the remaining unsupported chronology implication identified by the '
        'complete serial correctness replay. Preserve all selector inputs and other learner bytes. '
        'Original-reviewer confirmation remains pending.",'
    ) + source[end:]
    source = source.replace("b190-correction-freeze.json", "b190-residual-freeze.json")
    source = source.replace('"-c", "core.autocrlf=false", *args])',
                            '"-c", "core.autocrlf=false", "-c", "core.whitespace=cr-at-eol", *args])')
    effective = files / "b190-residual-freeze-effective.py"
    effective.write_text(source, "utf-8", newline="\n")
    exec(compile(source, str(effective), "exec"), {"__file__": str(effective), "__name__": "residual_freeze"})
elif mode == "verify":
    record = json.loads((files / "b190-residual-freeze.json").read_bytes())
    head = record["candidate"]
    assert record["initial"] == initial == git("rev-parse", "HEAD^").decode().strip()
    assert git("rev-parse", "HEAD").decode().strip() == head
    assert not git("status", "--porcelain").strip()
    manifests = [json.loads(git("show", ref + ":manifest.json")) for ref in (initial, head)]
    assert manifests[0]["files"].keys() == manifests[1]["files"].keys()
    changed = [name for name, value in manifests[0]["files"].items()
               if value != manifests[1]["files"][name]]
    assert changed == [article]
    before = git("show", initial + ":" + article).decode().replace("\r\n", "\n")
    after = git("show", head + ":" + article).decode().replace("\r\n", "\n")
    assert after == before.replace(old, new)
    ledgers = [json.loads(git("show", ref + ":docs/n1-sources/batch-190-progress.json"))
               for ref in (initial, head)]
    residual = ledgers[1]["sources"]["reviewCorrections"].pop("confirmationResidual")
    assert ledgers[0] == ledgers[1]
    result = {
        "initial": json.loads((files / "b190-panel-state.json").read_bytes())["snapshot"],
        "firstCorrection": initial, "candidate": head,
        "changedFromFirstCorrection": changed, "residual": residual,
        "allOtherRuntimeBytesAndSelectorInputsPreserved": True,
        "allOtherLedgerValuesPreserved": True,
        "limits": "Exact byte/JSON preservation, not independent linguistic acceptance.",
    }
    (files / "b190-final-candidate.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
    source = (files / "b190_correction_invariants.py").read_text("utf-8")
    source = source.replace("b190-correction-freeze.json", "b190-final-candidate.json")
    source = source.replace("b190-correction-invariants.json", "b190-final-correction-invariants.json")
    exec(compile(source, str(files / "b190-final-invariants-effective.py"), "exec"))
else:
    raise ValueError(mode)
