"""Extend the preserved native witnesses to the integrated six-word correction."""
from pathlib import Path
import ast
import hashlib
import json

F = Path(__file__).parent
outputs, sources = {}, {}
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def load(name):
    raw = (F / name).read_bytes()
    sources[name] = sha(raw)
    return raw.decode().replace("\r\n", "\n")


def replace(source, old, new, count=1):
    assert source.count(old) == count, (old, source.count(old), count)
    return source.replace(old, new)


def block(source, first, last, value):
    assert source.count(first) == source.count(last) == 1
    a, b = source.index(first), source.index(last)
    assert a < b
    return source[:a] + value + source[b:]


kanji_cases = json.loads(load("b210-kanji-cases-v2.json"))
word_cases = json.loads(load("b210-word-cases-v2.json"))
for case, wanted in ((kanji_cases, 46), (word_cases, 28)):
    assert len({tuple(sorted((a, b))) for a, peers in case["directGuards"].items()
                for b in peers}) == case["uniquePairCount"] == wanted
text = load("b210_native_kanji_v1.kt")
literal = ",\n".join(
    "            " + json.dumps(a, ensure_ascii=False) + " to listOf(" +
    ", ".join(json.dumps(b, ensure_ascii=False) for b in peers) + ")"
    for a, peers in kanji_cases["directGuards"].items())
text = block(text, "        val guards = linkedMapOf(", "        val pairs = guards.flatMap",
             "        val guards = linkedMapOf(\n" + literal + "\n        )\n")
outputs["b210_native_kanji_v2.kt"] = replace(text, "pairs.size == 45", "pairs.size == 46")
text = load("b210_native_kanji_v1.py")
text = replace(text, "b210-native-kanji-v1", "b210-native-kanji-v2")
text = replace(text, "b210_native_kanji_v1.kt", "b210_native_kanji_v2.kt")
outputs["b210_native_kanji_v2.py"] = text

text = load("b210_native_words_v1.kt")
text = replace(text,
    '"正義の名において" to ("せいぎのなにおいて" to setOf("せいぎのなにおいて"))',
    '"正義の名において" to ("せいぎのなにおいて" to setOf("せいぎのなにおいて")),\n'
    '        "押印" to ("おういん" to setOf("おういん")),\n'
    '        "捺印" to ("なついん" to setOf("なついん"))')
text = replace(text, "all.size == 5833", "all.size == 5835")
outputs["b210_native_words_v2.kt"] = replace(text, "pairs.size == 19", "pairs.size == 28")
text = load("b210_native_words_v1.py")
for old, new in (
    ("b210-native-words-v1", "b210-native-words-v2"),
    ("b210-word-cases-v1.json", "b210-word-cases-v2.json"),
    ("b210_native_words_v1.kt", "b210_native_words_v2.kt"),
    ('cases["uniquePairCount"] == 19', 'cases["uniquePairCount"] == 28'),
    ("len(names) == 5833", "len(names) == 5835"),
    ("only four new words", "only six new words"),
    ("Each of the four new", "Each of the six new"),
    ("All four new questions", "All six new questions"),
):
    text = replace(text, old, new)
outputs["b210_native_words_v2.py"] = text

text = load("b210_native_type_v1.py")
tree = ast.parse(text)
probes, = [ast.literal_eval(node.value) for node in tree.body
           if isinstance(node, ast.Assign)
           and any(isinstance(t, ast.Name) and t.id == "PROBES" for t in node.targets)]
targets = ["敏捷", "押捺", "斐然", "正義の名において", "惇厚", "押す", "速い", "押印", "捺印"]
probes += [("速い", "捷い"), ("速い", "疾い"), ("速い", "早い"),
           ("押捺", "押なつ"), ("押す", "押印"), ("押す", "捺印")]
for word, reading in (("押印", "おういん"), ("捺印", "なついん")):
    probes += [(word, answer) for answer in
               [word, reading, *(w for w in ("押捺", "押印", "捺印") if w != word),
                "押す", "おす", "印", "判子", "朱印", "署名"]]
assert len(probes) == len(set(probes)) == 62
literal = "TARGETS = {" + ", ".join(repr(word) for word in targets) + "}\nPROBES = [\n"
literal += "".join(f"    {pair!r},\n" for pair in probes) + "]\n"
text = block(text, "TARGETS = ", "sha = lambda raw:", literal)
text = replace(text, "5833", "5835", count=2)
text = replace(text, "these six targets", "these nine targets")
text = replace(text, '"changes": changes,', '''"changes": changes,
    "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "baseCommit": "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359",
    "gradeChanges": [row for row in changes if row["before"]["verdict"] != row["after"]["verdict"]],''')
outputs["b210_native_type_v2.py"] = text

text = load("b210_reverse_word_screen_v1.py")
for old, new, count in (
    ("5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873", "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359", 1),
    ("b210-four-v1-reverse-word-screen.json", "b210-six-v3-reverse-word-screen.json", 1),
    ("len(all_words) == 5833", "len(all_words) == 5835", 1),
    ("len(added) == 4", "len(added) == 6", 1),
    ("four new reading donors", "six new reading donors", 1),
):
    text = replace(text, old, new, count)
outputs["b210_reverse_word_screen_v3.py"] = text
text = load("b210_reverse_kanji.py")
assert "b210-draft-v2" in text
outputs["b210_reverse_kanji_v3.py"] = text.replace("b210-draft-v2", "b210-integrated-v3")

text = load("b210-draft-v2-gates-effective.py")
text = replace(text,
    'words = list(dict.fromkeys(r["article"][6:-3] for r in ledger["supportMappings"] if r["newArticle"]))',
    'words = list(dict.fromkeys(r["article"][6:-3] for r in '
    '(ledger["supportMappings"] + ledger["supplementaryMappings"]) if r["newArticle"]))\n'
    'assert len(words) == 6 and len(members) == 5')
outputs["b210_integrated_gates.py"] = text
for name, text in outputs.items():
    assert not (F / name).exists(), name
    if name.endswith(".py"):
        compile(text, str(F / name), "exec")
for name, text in outputs.items():
    (F / name).write_text(text, "utf-8", newline="\n")
record = {
    "templates": sources, "outputs": {n: sha(t.encode()) for n, t in outputs.items()},
    "counts": {"kanji": 2071, "words": 5835, "newKanji": 5, "newWords": 6,
               "kanjiMeaningPairs": 46, "wordMeaningPairs": 28, "typeCases": 62, "typeTargets": 9},
    "baseCommit": "1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359",
    "boundary": "Successor harness preparation only; preserves original native sources and all prior outputs.",
}
(F / "b210-native-preparation-v2.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps(record["counts"]))
