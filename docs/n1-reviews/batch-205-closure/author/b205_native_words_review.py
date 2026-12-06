"""Extend the frozen native word witness with the review's apricot/tree pair."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent
baseline = F / "b205-word-cases-v2.json"
cases = json.loads(baseline.read_bytes())
assert cases["uniquePairCount"] == 37
assert cases["directGuards"]["喬木"] == ["木", "大木"]
cases["schemaVersion"] = 3
cases["uniquePairCount"] = 38
cases["directGuards"]["喬木"].append("杏")
cases["additionalDirectDecisions"].append({
    "pair": ["喬木", "杏"],
    "reason": "The existing 杏 label includes the tree. Fresh Nipponica and Heibonsha entries classify the apricot as a deciduous medium/tall tree; the separately attributed Shoku no Igakukan entry explicitly calls it 喬木. This is a conservative category/member exclusion, not lexical synonymy or a claim that the fruit is a tree.",
    "source": "https://kotobank.jp/word/%E3%81%82%E3%82%93%E3%81%9A-1730201",
})
cases["reviewQualification"] = {
    "qualifies": baseline.name,
    "baselineSha256": hashlib.sha256(baseline.read_bytes()).hexdigest(),
    "sourceScope": "Complete existing words/杏.md and complete pinned family 1586930, plus the named publisher entries; no change to the existing primary article.",
    "nativeScope": "The added pair is a literal author expectation. The unguarded run must expose it before a candidate exclusion is credited.",
}
case_bytes = (json.dumps(cases, ensure_ascii=False, indent=2) + "\n").encode()
case_path = F / "b205-word-cases-v3.json"
if case_path.exists():
    assert case_path.read_bytes() == case_bytes
else:
    with case_path.open("xb") as stream:
        stream.write(case_bytes)

driver = F / "b205_native_words.py"
source = driver.read_text("utf-8")
changes = (
    ('OUT = F / "b205-native-words-v2"', 'OUT = F / "b205-native-words-review-v3"'),
    ('cases_path = F / "b205-word-cases-v2.json"', 'cases_path = F / "b205-word-cases-v3.json"'),
    ('assert len(pairs) == cases["uniquePairCount"] == 37',
     'assert len(pairs) == cases["uniquePairCount"] == 38'),
    ('harness = harness_path.read_text("utf-8")',
     'harness = harness_path.read_text("utf-8")\n'
     'assert harness.count("check(pairs.size == 37)") == 1\n'
     'harness = harness.replace("check(pairs.size == 37)", "check(pairs.size == 38)")'),
    ('(run / "report.json").write_text(',
     'record["reviewAdapterSha256"] = sha((F / "b205_native_words_review.py").read_bytes())\n'
     'record["originalDriverSha256"] = sha((F / "b205_native_words.py").read_bytes())\n'
     'record["additionalPair"] = ["喬木", "杏"]\n'
     '(run / "report.json").write_text('),
)
for before, after in changes:
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b205-native-words-review-effective.py"
encoded = source.encode()
if effective.exists():
    assert effective.read_bytes() == encoded
else:
    with effective.open("xb") as stream:
        stream.write(encoded)
exec(compile(source, str(effective), "exec"))
