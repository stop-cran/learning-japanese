"""Freeze bounded B200 label hypotheses and their complete source families."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import n1lib
from b200_content import BASE

root, files = Path.cwd(), Path(__file__).parent
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
capture = json.loads((files / "b200-author-draft-author-final.json").read_bytes())
assert json.loads((root / "manifest.json").read_bytes())["contentVersion"] == capture["contentVersion"]
out = files / "b200-overlap-evidence"
out.mkdir()
hypotheses = {
    "頑固": ["くどい", "ねちねち", "粘る", "飽くまで", "継続"],
    "頑な": ["くどい", "ねちねち", "粘る", "飽くまで"],
    "頒布": ["分布", "循環"],
    "頻繁": ["再三", "年中", "いつでも", "ちょこちょこ", "ずっと"],
    "顧客": ["旦那"],
    "顧みる": ["考慮", "検討", "論ずる", "汲む", "気を付ける", "世話", "面倒"],
    "駆使": ["使用", "実用", "用", "用途", "併用", "尽くす", "操作", "濫用"],
    "駆る": ["ドライブ", "呼び掛ける"],
    "駒": ["切れ"],
    "騎士": ["兵隊"],
}
forms = sorted(set(hypotheses) | {word for values in hypotheses.values() for word in values}
               | {"独楽", "一騎"})
data = n1lib.build_jmdict_cache()
by_form = {
    form: sorted(eid for eid, row in data["entries"].items()
                 if form in [part[0] for part in row["k"]] + [part[0] for part in row["r"]])
    for form in forms
}
assert all(by_form.values()), [form for form, ids in by_form.items() if not ids]
ids = sorted({eid for group in by_form.values() for eid in group})
sys.path.insert(0, str(root / "tools"))
from extract_n1_jmdict import extract, pinned_hash

source = (files / "n1-inputs" / "JMdict_e.gz").read_bytes()
packet = extract(source, pinned_hash("continuation-20261201"), ids)
(out / "families.xml").write_bytes(packet)


def parts(prefix, texts):
    groups, current = [], []
    for text in texts:
        combined = "\n\n".join(current + [text])
        if current and (len(combined.encode("utf-8")) > 15500
                        or len(combined.splitlines()) > 220):
            groups.append(current)
            current = []
        current.append(text)
    if current:
        groups.append(current)
    result = {}
    for number, group in enumerate(groups, 1):
        payload = ("\n\n".join(group) + "\n").encode("utf-8")
        name = f"{prefix}-{number:02}.txt"
        (out / name).write_bytes(payload)
        result[name] = {
            "sha256": hashlib.sha256(payload).hexdigest(),
            "lines": len(payload.decode("utf-8").splitlines()),
            "completeItems": len(group),
        }
    return result


family_parts = parts("families", [ET.tostring(entry, encoding="unicode")
                                 for entry in ET.fromstring(packet)])
ledger = json.loads((root / "docs" / "n1-sources" / "batch-200-progress.json").read_bytes())
baseline, article_texts = {}, []
for word in sorted({word for values in hypotheses.values() for word in values}):
    name = f"words/{word}.md"
    payload = subprocess.check_output(["git", "show", BASE + ":" + name])
    assert payload.replace(b"\r\n", b"\n") == (root / "words" / (word + ".md")).read_bytes().replace(b"\r\n", b"\n")
    baseline[name] = {
        "sha256": hashlib.sha256(payload).hexdigest(),
        "lines": len(payload.decode("utf-8").splitlines()),
        "alreadyInBaselineInspection": name in ledger["sources"]["baselineInspectionHashes"],
        "inspection": "Pending complete read; capture alone is not inspection.",
    }
    article_texts.append(f"===== {name} =====\n" + payload.decode("utf-8"))
article_parts = parts("articles", article_texts)
known = set()
for path in (
    files / "b200-evidence" / "candidate-selection.json",
    files / "b200-evidence" / "baseline" / "family-selection.json",
    files / "b200-evidence" / "final" / "selection.json",
):
    known.update(json.loads(path.read_bytes())["entryIds"])
assert len(known) == 232
record = {
    "baseCommit": BASE, "draftContentVersion": capture["contentVersion"],
    "hypotheses": hypotheses, "status": "Hypotheses, not approved exclusions",
    "dictionaryPin": "continuation-20261201-inputs.json",
    "dictionarySha256": hashlib.sha256(source).hexdigest(),
    "packetSha256": hashlib.sha256(packet).hexdigest(),
    "requestedForms": by_form, "entryIds": ids,
    "previouslyInspectedEntryIds": sorted(set(ids) & known),
    "pendingNewEntryIds": sorted(set(ids) - known),
    "baselineArticles": baseline,
    "familyParts": family_parts, "articleParts": article_parts,
    "citationHypotheses": {
        "駒": {"form": "独楽", "entryId": "1455730"},
        "騎": {"form": "一騎", "entryId": "1161760"},
    },
    "limits": "Extraction is not inspection. All complete article/family parts require an actual read. These bounded label leads do not establish new direct guards or an exhaustive corpus audit.",
}
(out / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                  "utf-8", newline="\n")
print(json.dumps({
    "families": len(ids), "newFamilies": len(record["pendingNewEntryIds"]),
    "baselineArticles": len(baseline), "familyParts": family_parts,
    "articleParts": article_parts,
}, ensure_ascii=False))
