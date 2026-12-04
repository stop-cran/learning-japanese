"""Reproduce the issue-71 source and forward-correction checks."""
import argparse
import gzip
import hashlib
import io
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

BASE = "77ef93f46d47e922c18170c961f77454fe8422e3"
WORD = "虞美人草"
TAGS = {"news1", "news2", "ichi1", "spec1", "spec2", "gai1"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("sources", "check"))
    parser.add_argument("repo", type=Path)
    parser.add_argument("dictionary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = args.repo
    git = lambda *a: subprocess.check_output(["git", "-C", str(root), *a])
    def blobs(paths):
        requests = "".join(f"{BASE}:{p}\n" for p in paths).encode("utf-8")
        stream = io.BytesIO(subprocess.check_output(
            ["git", "-C", str(root), "cat-file", "--batch"], input=requests
        ))
        for path in paths:
            _, kind, size = stream.readline().split()
            assert kind == b"blob", path
            yield path, stream.read(int(size))
            assert stream.read(1) == b"\n"
        assert not stream.read()
    pin = json.loads((root / "docs/n1-sources/continuation-20261201-inputs.json").read_bytes())
    pin, = pin["inputs"].values()
    compressed = args.dictionary.read_bytes()
    xml = gzip.decompress(compressed)
    assert hashlib.sha256(compressed).hexdigest() == pin["sha256"]
    assert hashlib.sha256(xml).hexdigest() == pin["xmlSha256"]
    families, tagged = {}, []
    for _, entry in ET.iterparse(io.BytesIO(xml), events=("end",)):
        if entry.tag != "entry":
            continue
        eid = entry.findtext("ent_seq")
        forms = entry.findall("k_ele")
        if eid in {"1245270", "1373470", "2651380", "1236660"} or any(
            "虞" in ke.findtext("keb") for ke in forms
        ):
            families[eid] = ET.fromstring(ET.tostring(entry))
        for ke in forms:
            if "虞" in ke.findtext("keb") and TAGS.intersection(v.text for v in ke.findall("ke_pri")):
                tagged.append({"entry": eid, "spelling": ke.findtext("keb")})
        entry.clear()
    selected = families["1245270"]
    spelling, = [e for e in selected.findall("k_ele") if e.findtext("keb") == WORD]
    reading, = [e for e in selected.findall("r_ele") if e.findtext("reb") == "ぐびじんそう"]
    assert not spelling.findall("ke_inf") and not spelling.findall("ke_pri")
    assert all(reading.find(k) is None for k in ("re_inf", "re_restr", "re_nokanji"))
    sense, = selected.findall("sense")
    assert all(sense.find(k) is None for k in ("stagk", "stagr", "misc"))
    assert "common poppy (Papaver rhoeas)" in [g.text for g in sense.findall("gloss")]
    assert selected.findall("r_ele")[1].find("re_nokanji") is not None
    aliases = re.compile(
        r"虞美人草|[ぐグ][びビ][じジ][んン][そソ][うウ]|[ひヒ][なナ][げゲ][しシ]|"
        r"[こコ][くク][りリ][こコ]|雛罌粟|雛芥子|1245270|1373470|2651380|"
        r"\bpopp(?:y|ies)\b|Papaver\s+rhoeas", re.I
    )
    alias_hits = []
    paths = git("ls-tree", "-r", "-z", "--name-only", BASE, "--", "words").decode().split("\0")[:-1]
    for path, data in blobs(paths):
        if aliases.search(data.decode("utf-8-sig")):
            alias_hits.append(path)
    assert not alias_hits, alias_hits
    result = {
        "baseline": BASE, "dictionaryPin": pin["sha256"], "xmlPin": pin["xmlSha256"],
        "completeFamilies": sorted(families), "taggedSpellingsContainingGu": tagged,
        "baselineWordArticlesSearched": len(paths), "baselineAliasMatches": alias_hits,
        "eligiblePair": {"entry": "1245270", "spelling": WORD, "reading": "ぐびじんそう", "sense": 1},
        "limits": "Source flags and aliases are checked, not frequency or native-speaker naturalness."
    }
    if args.stage == "sources":
        args.output.parent.mkdir(parents=True, exist_ok=True)
        packet = ET.Element("JMdict")
        for eid in sorted(families):
            packet.append(families[eid])
        ET.indent(packet)
        args.output.with_suffix(".xml").write_bytes(
            ET.tostring(packet, encoding="utf-8", xml_declaration=True) + b"\n"
        )
    else:
        word_path = root / "words" / (WORD + ".md")
        assert word_path.exists(), "虞 still has no eligible support article: words/虞美人草.md is absent"
        norm = lambda b: b.replace(b"\r\n", b"\n")
        old = lambda p: norm(git("show", f"{BASE}:{p}"))
        text = lambda p: (root / p).read_text("utf-8-sig")
        header = lambda s: yaml.safe_load(s.split("---", 2)[1])
        gu = header(text("kanji/虞.md"))
        old_gu = header(old("kanji/虞.md").decode())
        assert gu.pop("quizOnyomi") == ["グ"]
        old_gu.pop("quizOnyomi")
        assert gu == old_gu, "Existing kanji identity, full readings and kun quiz selection must survive"
        assert norm((root / "words/恐れ.md").read_bytes()) == old("words/恐れ.md")
        meta = header(word_path.read_text("utf-8"))
        assert meta["reading"] == "ぐびじんそう" and meta["word"] == WORD
        assert meta["kanji"] == list(WORD) and "jlpt" not in meta
        for ch in WORD:
            assert f"../words/{WORD}.md" in text(f"kanji/{ch}.md")
            assert f"../kanji/{ch}.md" in word_path.read_text("utf-8")
        assert "../words/恐れ.md" in text("kanji/虞.md")
        frozen = git("ls-tree", "-r", "-z", "--name-only", BASE, "--", "docs/n1-sources", "docs/n1-reviews/batch-190-closure").decode().split("\0")[:-1]
        frozen = [p for p in frozen if "batch-190" in p or "batch-195" in p]
        for p, data in blobs(frozen):
            assert norm((root / p).read_bytes()) == norm(data), ("Frozen batch evidence changed", p)
        record = json.loads((root / "docs/n1-sources/issue-071-forward-correction.json").read_bytes())
        mapping, = record["supportMappings"]
        assert mapping["article"] == f"words/{WORD}.md" and mapping["kanji"] == "虞"
        assert mapping["entryIds"] == ["1245270"] and mapping["senseNumbers"] == [1]
        assert mapping["primaryReading"] == "ぐびじんそう" and mapping["recognitionOnly"] is False
        assert mapping["priorityTags"] == [] and mapping["priorityException"]
        assert record["newKanjiCount"] == 0 and record["baseCommit"] == BASE
        manifest = json.loads((root / "manifest.json").read_bytes())
        changed = [f"kanji/{ch}.md" for ch in WORD] + [f"words/{WORD}.md"]
        for p in changed:
            assert hashlib.sha256(norm((root / p).read_bytes())).hexdigest() == manifest["files"][p], p
        result.update(
            contentVersion=manifest["contentVersion"], frozenFilesPreserved=len(frozen),
            fearArticlePreserved=True, existingGuHeaderExceptOnSelectionPreserved=True,
            reciprocalPairs=len(WORD), newKanjiCount=0, eligibleForwardSupportMappings=1,
        )
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
