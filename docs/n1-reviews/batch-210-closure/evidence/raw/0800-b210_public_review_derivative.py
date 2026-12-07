"""Keep originals local and make an explicitly labeled short-quotation derivative."""
from pathlib import Path
import hashlib
import json
import re

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
paths = [
    F / "b210-review-runs/correctness/policy-source-followup/report-1.md",
    F / "b210-review-runs/correctness/policy/report-1.md",
]
raw = paths[0].read_bytes()
assert paths[1].read_bytes() == raw
text = raw.decode("utf-8")
lines = text.splitlines(keepends=True)
selected = [(index, line) for index, line in enumerate(lines) if line.startswith("1. 押捺:")]
assert len(selected) == 1
index, line = selected[0]
pattern = r'( has [^"\n]+)"([^"\n]+)"'
matches = list(re.finditer(pattern, line))
assert len(matches) == 1
removed = matches[0].group(2)
assert 10 <= len(removed) <= 40 and removed.endswith("。")
lines[index] = re.sub(pattern, lambda match: match.group(1)
                     + "[full proprietary definition omitted; it describes seal stamping]", line, count=1)
header = ("> Public derivative: one complete proprietary dictionary definition was removed. "
          "The source heading and short attested example remain; no review verdict was changed. "
          f"The untouched local original has SHA-256 `{sha(raw)}`. "
          "This derivative is not byte-identical to that original.\n\n")
public = (header + "".join(lines)).encode()
assert removed.encode() not in public and all(path.read_bytes() == raw for path in paths)
directory = F / "b210-public-reports"
assert not directory.exists()
directory.mkdir()
target = directory / "correctness-source-addendum.md"
target.write_bytes(public)
record = {
    "transformation": "One complete proprietary definition replaced by a labeled omission; short example and all substantive verdicts remain.",
    "originals": [path.relative_to(F).as_posix() for path in paths],
    "originalSha256": sha(raw), "originalBytes": len(raw), "originalsRemainUnmodified": True,
    "publicDerivative": target.relative_to(F).as_posix(), "publicSha256": sha(public), "publicBytes": len(public),
    "removedQuotationSha256": sha(removed.encode()), "removedQuotationCharacters": len(removed),
    "publicArchiveRule": "Use the derivative for both identical report occurrences; preserve their original checksums, receipts and this transformation record. Do not copy their original bodies into the public archive.",
}
(directory / "derivative-provenance.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"unchangedLocalOriginals": len(paths), "publicDerivativeBytes": len(public),
                  "originalSha256": sha(raw), "publicSha256": sha(public)}))
