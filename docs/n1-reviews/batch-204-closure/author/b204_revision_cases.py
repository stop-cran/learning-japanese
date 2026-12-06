"""Preserve original cases and derive the explicit, evidence-adjudicated revision."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    path = F / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


original = (F / "b204-kanji-cases.json").read_bytes()
kanji = json.loads(original)
kanji["priorCaseSha256"] = sha(original)
for target, additions in {"匡": ["整"], "叡": ["眼", "弁", "帝"]}.items():
    assert not set(additions) & set(kanji["directGuards"][target])
    kanji["directGuards"][target].extend(additions)
kanji["reviewAdditions"] = [
    {"pair": ["匡", "整"], "reason": "The inspected 整 card's put-in-order/adjust meaning overlaps putting right; a shared 正 neighbor does not create this direct edge."},
    {"pair": ["叡", "眼"], "reason": "The inspected 眼 label explicitly includes discernment; its anatomical sense is not its only ordinary meaning."},
    {"pair": ["叡", "弁"], "reason": "The inspected 弁 label explicitly includes discern; speech/valve/bento senses do not make that reading of its meaning disappear."},
    {"pair": ["叡", "帝"], "reason": "The inspected 帝 label includes imperial; 叡's separately taught imperial-respect use needs this direct context-free safeguard. This does not equate wisdom with emperor."},
]
pairs = {tuple(sorted((target, other))) for target, others in kanji["directGuards"].items() for other in others}
assert len(pairs) == 70
save("b204-kanji-cases-review-v1.json", kanji)

original = (F / "b204-word-cases.json").read_bytes()
words = json.loads(original)
words["priorCaseSha256"] = sha(original)
assert words["directGuards"]["天佑"] == ["恩恵", "援助", "おかげ", "幸運", "運"]
words["directGuards"]["天佑"] = ["恩恵", "援助", "おかげ"]
comparison = words["evidence"][0]
assert comparison["target"] == "天佑"
words["removedGuards"] = [
    {
        "pair": ["天佑", item["word"]], "entryId": item["entryId"],
        "priorReason": item["reason"],
        "disposition": "Distinct legitimate contrast, not an exclusion.",
        "reason": "Inspected complete articles and the actual headed Daijisen 天佑 entry distinguish aid attributed to heaven from luck itself. A person's attribution of a lucky outcome does not establish a shared dictionary sense.",
    }
    for item in comparison["comparisons"] if item["word"] in ("幸運", "運")
]
comparison["comparisons"] = [item for item in comparison["comparisons"] if item["word"] not in ("幸運", "運")]
assert len(words["removedGuards"]) == 2
assert sum(map(len, words["directGuards"].values())) == 20
words["inspection"] = "The original 22 comparison articles and complete applicable families remain inspected evidence: 20 retained guard cases and two removed fortune guards, now explicit legitimate contrasts. No transitive closure or baseline edit is inferred."
words["limits"][1] = "The remaining conservative attachment/improvement boundaries are identified explicitly rather than presented as unrestricted synonym claims."
save("b204-word-cases-review-v1.json", words)
print(json.dumps({"kanjiPairs": len(pairs), "wordPairs": 20, "legitimateWordContrasts": 2}))
