"""Freeze the one requested unresolved label's exact card and complete pinned family."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

F, root = Path(__file__).parent, Path.cwd()
snapshot = "d303aac85af3c4d2481f60c7b2f8ac346e4b14e9"
base = "07b940e6fa74080a213b242ed3933f0698a1aae4"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == snapshot
out = F / ("b200-supply-confirm-" + snapshot[:12])
assert not out.exists()
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

source = (F / "n1-inputs" / "JMdict_e.gz").read_bytes()
expected = pinned_hash("continuation-20261201")
sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert sha(source) == expected
xml = extract(source, expected, ["1233630"])
card = subprocess.check_output(["git", "show", snapshot + ":words/供給.md"])
assert card == subprocess.check_output(["git", "show", base + ":words/供給.md"])
payloads = {"供給.md": card, "families.xml": xml}
record = {
    "snapshot": snapshot, "baseCommit": base, "sourcePin": "continuation-20261201",
    "sourceGzipSha256": expected, "completeEntryIds": ["1233630"],
    "files": {name: {"sha256": sha(raw), "bytes": len(raw),
                     "lines": len(raw.decode("utf-8").splitlines())}
              for name, raw in payloads.items()},
    "scope": "Only the requested unchanged 供給 card and complete current-pinned JMdict family.",
    "limits": [
        "No additional external material-distribution usage evidence is offered by this supplement.",
        "Extraction is not semantic adjudication; the hypothesis remains unresolved pending review.",
        "The original confirmation packet and original reports are unchanged."
    ]
}
out.mkdir()
for name, raw in payloads.items():
    (out / name).write_bytes(raw)
(out / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False))
