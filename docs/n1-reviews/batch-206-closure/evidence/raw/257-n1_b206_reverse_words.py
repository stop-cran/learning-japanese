"""Check whether B206's four proposed word readings can become wrong options on published targets."""
import collections
import gzip
import io
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

import yaml

from n1_b206_word_check import articles, content, git, repo, root, rows_to_tsv, run_core, save, sha, writer

draft = writer / "b206-draft-v1"
text = {p.relative_to(draft).as_posix(): p.read_bytes() for p in draft.rglob("*.md")}
binding = sha(json.dumps({k: sha(text[k]) for k in sorted(text)}, sort_keys=True).encode())
assert binding == "f75f68a128d7a20fec9481e314d8e71f3430eb229694f2dfe4ff199e1d58eef9"
parsed = {p: yaml.safe_load(b.decode("utf-8-sig").split("---", 2)[1]) for p, b in text.items()}
words = {w["word"]: w for w in articles("words")}
levels = {k["kanji"]: k for k in articles("kanji")}
inputs, new = [], {}
for stage, source in (("L", levels.values()), ("N", (m for p, m in parsed.items() if p.startswith("kanji/") and m["kanji"] not in levels))):
    inputs.extend([stage, k["kanji"], str(k.get("jlpt") or "")] for k in source)
for stage, source in (("W", words.values()), ("C", (m for p, m in parsed.items() if p.startswith("words/") and m["word"] not in words))):
    for w in source:
        inputs.append([stage, w["word"], w["reading"], ",".join(w["kanji"]), ",".join(w["tags"]), str(w.get("jlpt") or "")])
        if stage == "C":
            new[w["word"]] = w["reading"]
assert new == {"奎": "けい", "孟春": "もうしゅん", "宏壮": "こうそう", "宥める": "なだめる"}
assert parsed["words/うれしい.md"] == words["うれしい"]
rdset = set(new.values())
pin = (writer / "n1-inputs" / "JMdict_e.gz").read_bytes()
xml = gzip.decompress(pin)
assert sha(pin) == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
assert sha(xml) == "8e1c2077467b19554cfeb6def63a7bebfca0e81fe831a13706c24fe062f03d20"
found = collections.defaultdict(list)
count = 0
for _, e in ET.iterparse(io.BytesIO(xml), events=("end",)):
    if e.tag != "entry":
        continue
    count += 1
    possible = [rr for rr in e.findall("r_ele") if rr.findtext("reb") in rdset and rr.find("re_nokanji") is None
                and all(i.text != "search-only kana form" for i in rr.findall("re_inf"))]
    for ke in e.findall("k_ele") if possible else ():
        w = ke.findtext("keb")
        if w not in words or any(i.text == "search-only kanji form" for i in ke.findall("ke_inf")):
            continue
        for rr in possible:
            rd = rr.findtext("reb")
            if rd == words[w]["reading"] or rr.findall("re_restr") and w not in [x.text for x in rr.findall("re_restr")]:
                continue
            senses = [n for n, s in enumerate(e.findall("sense"), 1)
                      if (not s.findall("stagk") or w in [x.text for x in s.findall("stagk")])
                      and (not s.findall("stagr") or rd in [x.text for x in s.findall("stagr")])]
            if senses:
                found[rd].append(dict(word=w, entry=e.findtext("ent_seq"), senses=senses))
    e.clear()
assert count == 219335 and set(found) == {"けい"} and {x["word"] for x in found["けい"]} == set("兄形桂頃")
ledger_paths = [p for p in git(repo, "ls-tree", "-r", "--name-only", "-z", content, "--", "docs/n1-sources").decode().split("\0")
                if re.fullmatch(r"docs/n1-sources/(?:batch-\d{3}|pilot)-progress\.json", p)]
assert len(ledger_paths) == 205
stream = io.BytesIO(subprocess.check_output(["git", "-C", str(repo), "cat-file", "--batch"],
                                            input="".join(f"{content}:{p}\n" for p in ledger_paths).encode()))
n_supplements = 0
for p in ledger_paths:
    oid, kind, size = stream.readline().split()
    assert kind == b"blob"
    sources = json.loads(stream.read(int(size))).get("sources", {})
    assert stream.read(1) == b"\n"
    for values in (sources.get("supplementalWordReadings", {}) if isinstance(sources, dict) else {}).values():
        n_supplements += 1
        assert rdset.isdisjoint(values["readings"])
assert not stream.read() and n_supplements == 8
r = run_core(root / "N1B206ReverseWords.kt", "N1B206ReverseWordsKt", rows_to_tsv(inputs))
assert len(r["observations"]) == 16
r.update(draftProseMapSha256=binding, candidateReadings=new, pinnedMatches=dict(found), checkedLedgerCount=len(ledger_paths),
         archivedSupplementCount=n_supplements, dictionaryXmlSha256=sha(xml), runnerSha256=sha(Path(__file__).read_bytes()),
         limits=["Projection uses actual form, reading, declared kanji, tags and level. Non-skipped JVM stock wordLevel, WordStacks, hasReadingToLearn and WordQuizBuilder.options; not database import, UI or device evidence.",
                 "Bare-reading alternative bound uses compatible JMdict entries and eight recorded progress-ledger supplements only; not a claim that all dictionary/history or unrecorded publisher alternatives were exhausted.",
                 "The two-card experiment deliberately removes real competitors. It is not one of the four offered stacks. Word padding filters to eligible IDs and does not widen the option pool."])
save("n1-b206-reverse-word-donor-12d27487.json", r)
