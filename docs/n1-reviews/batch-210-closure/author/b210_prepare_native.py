"""Specialize the inspected, pinned native harnesses for the B210 draft."""
from pathlib import Path
import hashlib
import json
import re

F = Path(__file__).parent
outputs, sources = {}, {}
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def load(name):
    raw = (F / name).read_bytes()
    sources[name] = sha(raw)
    return raw.decode().replace("\r\n", "\n").replace("b209", "b210").replace("B209", "B210")


def replace(text, old, new, count=1):
    assert text.count(old) == count, (old, text.count(old), count)
    return text.replace(old, new)


def block(text, start, end, new):
    assert text.count(start) == text.count(end) == 1
    a, b = text.index(start), text.index(end)
    assert a < b
    return text[:a] + new + text[b:]


kanji_guards = {
    "捷": ["敏", "速", "早", "疾", "迅", "急", "勝", "凱"],
    "捺": ["押", "印", "判", "刷", "圧", "抑"],
    "敦": ["惇", "厚", "仁", "慈", "懇", "篤", "優", "恕", "恵", "愛", "温", "尊", "貴", "敬", "尚", "勤"],
    "斐": ["文", "紋", "柄", "模", "章", "彩", "麗", "華", "美", "佳", "彬", "雅"],
    "於": ["在", "中", "内"],
}
word_guards = {
    "敏捷": ["速い", "早い", "迅速", "急速", "敏感", "利口", "賢い", "鋭い", "さっさと",
           "すっと", "ひょいと", "きびきび", "しゃきしゃき", "俊足"],
    "押捺": ["押す"],
    "斐然": ["美しい", "きれい", "優雅", "立派"],
    "正義の名において": [],
}
kanji_pairs = {tuple(sorted((a, b))) for a, peers in kanji_guards.items() for b in peers}
word_pairs = {tuple(sorted((a, b))) for a, peers in word_guards.items() for b in peers}
assert len(kanji_pairs) == 45 and len(word_pairs) == 19
word_cases = {
    "scope": "Literal author-adjudicated candidate pairs from complete comparison articles and dictionary families; independent semantic review is still pending.",
    "directGuards": word_guards, "uniquePairCount": len(word_pairs),
    "source": "These cases are explicitly enumerated here, not scraped from the installed quiz_exclusions.",
    "limits": "Direct pairs only. Counterfactual exposure proves filtering behavior, not synonymy or Type acceptance.",
}
outputs["b210-word-cases-v1.json"] = json.dumps(word_cases, ensure_ascii=False, indent=2) + "\n"
outputs["b210-kanji-cases-v1.json"] = json.dumps({
    "directGuards": kanji_guards, "uniquePairCount": len(kanji_pairs),
    "source": word_cases["source"], "scope": word_cases["scope"], "limits": word_cases["limits"],
}, ensure_ascii=False, indent=2) + "\n"

text = load("b209_native_kanji_v4.kt")
text = replace(text, "all.size == 2066", "all.size == 2071")
text = replace(text, 'setOf("恕", "惇", "惟", "惣", "慧")', 'setOf("捷", "捺", "敦", "斐", "於")')
literal = ",\n".join(
    "            " + json.dumps(a, ensure_ascii=False) + " to listOf(" +
    ", ".join(json.dumps(b, ensure_ascii=False) for b in peers) + ")"
    for a, peers in kanji_guards.items()
)
text = block(text, "        val guards = linkedMapOf(", "        val pairs = guards.flatMap",
             "        val guards = linkedMapOf(\n" + literal + "\n        )\n")
text = replace(text, "pairs.size == 49", "pairs.size == 45")
text = block(text, "    val expected = linkedMapOf(", "    for ((id, keys) in extras)",
             '''    val expected = linkedMapOf(
        "捷" to (listOf("しょう") to emptyList<String>()),
        "捺" to (listOf("なつ") to emptyList<String>()),
        "敦" to (listOf("とん") to emptyList<String>()),
        "斐" to (listOf("ひ") to emptyList<String>()),
        "於" to (emptyList<String>() to listOf("おいて"))
    )
    val extras = mapOf(
        "捷" to setOf("かつ"),
        "斐" to setOf("あや"),
        "於" to setOf("う", "ここに")
    )
''')
outputs["b210_native_kanji_v1.kt"] = text
text = load("b209_native_kanji_v4.py").replace("_v4", "_v1").replace("-v4", "-v1")
text = replace(text, "len(names) == 2066", "len(names) == 2071")
text = replace(text, "Five selected raw readings make five queued keys. All seventeen frozen raw readings remain in metadata.",
               "Five selected raw readings expose five native quiz keys. All twenty frozen raw readings remain in metadata; this is not scheduler execution.")
text = replace(text, "Protect all active frozen keys plus five explicitly sourced supplemental keys. Withdrawn 悌 is not an active prompt.",
               "Protect all twenty frozen raw readings plus four sourced supplemental keys: 捷かつ, 斐あや, 於う/ここに. Supplemental keys do not become selected practice.")
outputs["b210_native_kanji_v1.py"] = text

text = load("b209_native_words_v3.kt")
text = block(text, "    val expected = linkedMapOf(", "    val newIds = expected.keys",
             '''    val expected = linkedMapOf(
        "敏捷" to ("びんしょう" to setOf("びんしょう")),
        "押捺" to ("おうなつ" to setOf("おうなつ")),
        "斐然" to ("ひぜん" to setOf("ひぜん")),
        "正義の名において" to ("せいぎのなにおいて" to setOf("せいぎのなにおいて"))
    )
''')
text = replace(text, "all.size == 5829", "all.size == 5833")
text = replace(text, "pairs.size == 33", "pairs.size == 19")
outputs["b210_native_words_v1.kt"] = text
text = load("b209_native_words_v3.py").replace("_v3", "_v1").replace("-v3", "-v1")
text = replace(text, 'cases["uniquePairCount"] == 33', 'cases["uniquePairCount"] == 19')
text = replace(text, "len(names) == 5829", "len(names) == 5833")
text = replace(text, "Meaning counterfactual removes only five new words' direct exclusions",
               "Meaning counterfactual removes only four new words' direct exclusions")
text = replace(text, "Protect しゆい for 思惟 and えげん for 慧眼, as documented in complete pinned families and headed publisher entries; no alternate lexical reading is invented from character metadata.",
               "Each of the four new selected families supplies one unrestricted whole-word reading. No extra lexical reading is inferred from individual-character metadata.")
text = replace(text, "All five new questions fail on any sampled protected-reading exposure. No retained word is recertified.",
               "All four new questions fail on any sampled protected-reading exposure. Retained words participate in the scoped direct-pair checks, not a whole-article recertification.")
outputs["b210_native_words_v1.py"] = text

targets = ["敏捷", "押捺", "斐然", "正義の名において", "惇厚", "押す"]
probes = [
    ("敏捷", "敏捷"), ("敏捷", "びんしょう"), ("敏捷", "利口"), ("敏捷", "賢い"),
    ("敏捷", "鋭い"), ("敏捷", "速い"), ("敏捷", "早い"), ("敏捷", "きびきび"), ("敏捷", "敏感"),
    ("押捺", "押捺"), ("押捺", "おうなつ"), ("押捺", "押す"), ("押捺", "おす"),
    ("押捺", "押印"), ("押捺", "捺印"),
    ("押す", "押す"), ("押す", "おす"), ("押す", "押捺"), ("押す", "おうなつ"),
    ("惇厚", "惇厚"), ("惇厚", "とんこう"), ("惇厚", "敦厚"),
    ("斐然", "斐然"), ("斐然", "ひぜん"), ("斐然", "美しい"), ("斐然", "きれい"),
    ("斐然", "優雅"), ("斐然", "立派"),
    ("正義の名において", "正義の名において"), ("正義の名において", "せいぎのなにおいて"),
    ("正義の名において", "正義の名に於て"), ("正義の名において", "正義の名に於いて"),
    ("ちょっと", "少し"), ("にわたって", "に亘って"), ("ぜひ", "是非"), ("ぜひとも", "是非共"),
]
text = load("b209_native_type_v3.py")
literal = "TARGETS = {" + ", ".join(repr(word) for word in targets) + "}\nPROBES = [\n"
literal += "".join(f"    {pair!r},\n" for pair in probes) + "]\n"
text = block(text, "TARGETS = ", "sha = lambda raw:", literal)
text = replace(text, "5829", "5833", count=2)
outputs["b210_native_type_v1.py"] = text

text = load("b209_reverse_word_screen_v3.py")
text = replace(text, "48921d4f1b586fd53e14c2e9c91a31f3487a2a3f",
               "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873")
text = replace(text, "b210-five-v3-reverse-word-screen.json", "b210-four-v1-reverse-word-screen.json")
text = re.sub(r"\b(?:5824|5829)\b", lambda m: {"5824": "5829", "5829": "5833"}[m[0]], text)
text = replace(text, "len(added) == 5", "len(added) == 4")
text = replace(text, "five new reading donors", "four new reading donors")
text = replace(text, "(ROOT / name).read_bytes()", 'ROOT.joinpath(*name.split("/")).read_bytes()')
outputs["b210_reverse_word_screen_v1.py"] = text

for name, text in outputs.items():
    assert not (F / name).exists(), name
    if name.endswith(".py"):
        compile(text, str(F / name), "exec")
    elif name.endswith(".json"):
        json.loads(text)
for name, text in outputs.items():
    (F / name).write_text(text, "utf-8", newline="\n")
receipt = {
    "templates": sources, "outputs": {name: sha(text.encode()) for name, text in outputs.items()},
    "counts": {"kanji": 2071, "words": 5833, "newKanji": 5, "newWords": 4,
               "kanjiMeaningPairs": 45, "wordMeaningPairs": 19, "typeCases": len(probes)},
    "boundary": "Preparation and Python syntax checks only. Native compilation and execution have not happened in this receipt.",
}
(F / "b210-native-preparation.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                                              "utf-8", newline="\n")
print(json.dumps(receipt["counts"]))
