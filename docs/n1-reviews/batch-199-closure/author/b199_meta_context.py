"""Reconcile exact bibliography-title matches without changing the raw scanner."""
import hashlib
import json
from pathlib import Path

root, files = Path.cwd(), Path(__file__).parent
digest = lambda data: hashlib.sha256(data).hexdigest()
version = json.loads((root / "manifest.json").read_bytes())["contentVersion"]
raw_path = files / f"b199-meta-delta-{version}.json"
raw = json.loads(raw_path.read_bytes())
expected = [f"{c}.md: 字通 5743792 not listed" for c in "陵隆"]
assert raw["newWhole"] == expected, raw["newWhole"]
matches = []
for character in "陵隆":
    name = f"kanji/{character}.md"
    data = (root / name).read_bytes()
    assert digest(data) == raw["currentScanHashes"][name]
    lines = data.decode("utf-8").splitlines()
    occurrences = [(i, line) for i, line in enumerate(lines, 1) if "字通" in line]
    assert len(occurrences) == 1, (name, occurrences)
    number, line = occurrences[0]
    assert line.startswith("Lexical recognition evidence: [Digital Daijisen / ")
    assert "Seisenban Nihon Kokugo Daijiten / 字通, " in line
    assert "](https://kotobank.jp/word/" in line and line.endswith(").")
    matches.append({
        "article": name, "line": number, "text": line,
        "disposition": "The only occurrence names the cited dictionary in a bibliography link, not a taught vocabulary item. Do not add a vocabulary entry ID merely to silence the scanner.",
    })
record = {
    "contentVersion": version, "snapshot": None, "observedHead": raw["observedHead"],
    "rawReceiptSha256": digest(raw_path.read_bytes()),
    "rawWholeRunFindings": raw["newWhole"], "rawAssertionExit": 1,
    "contextualDispositions": matches, "newUnresolvedWholeRunMatches": [],
    "substring": raw["newSubstring"],
    "substringDisposition": "起す is contained inside the explicitly written 隆起する. The card cites the full 隆起 family 1552930; the substring is not a separate word claim.",
    "limits": "Preserves the scanner's two whole-run findings and the failed strict assertion. This narrow contextual reconciliation does not alter scanner code, add uninspected dictionary IDs, certify all source citations, or suppress future matches.",
}
out = files / f"b199-meta-context-{version}.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"rawWholeRunFindings": len(expected), "bibliographyTitleMatches": len(matches),
                  "newUnresolvedWholeRunMatches": []}))
