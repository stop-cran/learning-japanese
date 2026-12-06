"""Extend the original native regression by the independently found literal pair."""
import hashlib
import json
from pathlib import Path

F = Path(__file__).parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()


def preserve(path, raw):
    if path.exists():
        assert path.read_bytes() == raw, path
    else:
        path.write_bytes(raw)


original_cases = (F / "b206-word-cases.json").read_bytes()
cases = json.loads(original_cases)
assert cases["uniquePairCount"] == 22 and "莫大" not in cases["directGuards"]["宏壮"]
cases["directGuards"]["宏壮"].append("莫大")
cases["uniquePairCount"] = 23
cases["initialCasesSha256"] = sha(original_cases)
cases["scope"] = (
    "Original 22 author expectations plus C2-1's literal 宏壮/莫大 pair. "
    "The added conservative guard concerns displayed gloss ambiguity, not unrestricted Japanese substitution."
)
cases["reviewAddition"] = {
    "finding": "C2-1", "snapshot": "27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e",
    "pair": ["宏壮", "莫大"], "additionalDictionaryEntry": "1476060",
    "dictionaryExcerptSha256": "809a1a9e916f4ec7024f2e91e295a0086103f2075a45fc91c738f041013aae3c",
}
case_bytes = (json.dumps(cases, ensure_ascii=False, indent=2) + "\n").encode()
preserve(F / "b206-word-cases-review.json", case_bytes)

harness_raw = (F / "b206_native_words.kt").read_bytes()
harness = harness_raw.decode("utf-8")
assert harness.count("check(pairs.size == 22)") == 1
harness = harness.replace("check(pairs.size == 22)", "check(pairs.size == 23)")
preserve(F / "b206_native_words_review.kt", harness.encode())

runner_raw = (F / "b206_native_words.py").read_bytes()
source = runner_raw.decode("utf-8")
for before, after in (
    ('OUT = F / "b206-native-words"', 'OUT = F / "b206-native-words-review"'),
    ('cases_path = F / "b206-word-cases.json"', 'cases_path = F / "b206-word-cases-review.json"'),
    ('cases["uniquePairCount"] == 22', 'cases["uniquePairCount"] == 23'),
    ('harness_path = F / "b206_native_words.kt"', 'harness_path = F / "b206_native_words_review.kt"'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b206-native-words-review-effective.py"
preserve(effective, source.encode())
record = {
    "originalRunnerSha256": sha(runner_raw), "originalHarnessSha256": sha(harness_raw),
    "originalCasesSha256": sha(original_cases), "revisedCasesSha256": sha(case_bytes),
    "revisedHarnessSha256": sha(harness.encode()), "effectiveRunnerSha256": sha(source.encode()),
    "scope": "Only the additional independent literal pair, pair-count assertion and isolated output/compiler locations differ. Production selectors, serialization, pool orders, targets, directions and seed counts are unchanged.",
}
preserve(F / "b206-native-words-review-adapter.json",
         (json.dumps(record, indent=2) + "\n").encode())
exec(compile(source, str(effective), "exec"))
