"""Include every reverse meaning target, without semantic pre-filtering."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b199_inspect_labels.py").read_text("utf-8")
source = source.replace("b199", "b203").replace("batch-199", "batch-203")
needle = 'ids = {word: f"L{number:04d}"'
assert source.count(needle) == 1
source = source.replace(needle, '''import re
reverse_log = (files / "b203-gates-author-curated" / "word_quiz.txt").read_text("utf-8")
reverse_text = reverse_log.split("## reverse: existing words whose quizzes can draw a listed word", 1)[1]
meaning_text = reverse_text.split("### reading quiz:", 1)[0]
declared_count = int(re.search(r"meaning quizzes: (\\d+)", meaning_text).group(1))
reverse_pairs = []
for line in meaning_text.splitlines():
    if "shown for" not in line:
        continue
    match = re.fullmatch(r'  (.+?) \\(.+?\\) "(.+?)"  shown for  (.+?) \\(.+?\\) "(.+?)"  \\[score .+\\]', line)
    assert match, line
    candidate, candidate_title, target, target_title = match.groups()
    assert candidate in new and target not in new
    for word, title in ((candidate, candidate_title), (target, target_title)):
        assert word not in labels or labels[word] == title, (word, title)
        labels[word] = title
    reverse_pairs.append((candidate, target, target_title))
assert len(reverse_pairs) == declared_count
ids = {word: f"L{number:04d}"''')
needle = 'kanji = json.loads'
assert source.count(needle) == 1
source = source.replace(needle, '''chunks("reverse-meaning", [
    f"{candidate} shown for {ids[target]} {target} — {title}"
    for candidate, target, title in reverse_pairs
])
kanji = json.loads''')
source = source.replace('"targets": len(unique), "labels": len(labels),',
                        '"targets": len(unique), "labels": len(labels), "reversePairs": len(reverse_pairs),')

source = source.replace("b203-meaning-regressions.json", "b203-author-curated-meaning-regressions.json")
source = source.replace("b203-unguarded-meaning.json", "b203-author-curated-unguarded-meaning.json")
source = source.replace("b203-kanji-meaning-proof.json", "b203-author-curated-kanji-meaning-proof.json")
effective = F / "b203-author-curated-inspect-labels-effective.py"
assert not effective.exists()

effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
