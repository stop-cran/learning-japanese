"""Keep corrected B201 checks separate from the immutable initial-review evidence."""
import sys
from pathlib import Path

F = Path(__file__).parent
kind = sys.argv.pop(1)
if kind == "capture":
    source = (F / "b196_capture_draft.py").read_text("utf-8").replace("b196", "b201")
    old = 'paths = git("ls-files", "-m", "-o", "--exclude-standard").decode("utf-8").splitlines()'
    assert source.count(old) == 1
    source = source.replace(old, '''base = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
paths = git("diff", "--name-only", base, "--").decode("utf-8").splitlines()
initial = json.loads((files / "b201-author-draft-author-checked.json").read_bytes())
assert set(paths) == set(initial["files"])
assert not git("ls-files", "-o", "--exclude-standard").strip()''')
    source = source.replace("== 60", "== 35")
    old = 'record = {"baseCommit": git("rev-parse", "HEAD").decode().strip(),'
    assert source.count(old) == 1
    source = source.replace(old, '''record = {"baseCommit": base,
          "observedHead": git("rev-parse", "HEAD").decode().strip(),
          "initialReviewSnapshot": "39c357fdff8467546d66eb18c2460b8c25e2408a",
          "uncommittedChangesIncluded": bool(git("status", "--porcelain").strip()),''')
elif kind in {"word-meaning", "word-meaning-source"}:
    import ast
    import hashlib
    import json

    setup = (F / "b190_meaning_regressions.py").read_text("utf-8")
    stop = '\nexec(compile(source,'
    assert setup.count(stop) == 1
    namespace = {"__file__": str(F / "b190_meaning_regressions.py")}
    exec(compile(setup.split(stop)[0], "Retained meaning wrapper setup", "exec"), namespace)
    middle = namespace["source"]
    for before, after in (
        ("b190", "b201"), ("B190", "B201"), ("batch-190", "batch-201"),
        ("eighteen new words", "eight new words"),
        ('== {("バランス", "均衡")}',
         '== {pair for pair in pairs if before[pair[0]]["title"] == before[pair[1]]["title"]}'),
    ):
        middle = middle.replace(before, after)
    assert middle.count(stop) == 1
    exec(compile(middle.split(stop)[0], "Retained meaning model expansion", "exec"), namespace)
    source = namespace["source"].replace(
        "b201-meaning-regressions.json", "b201-review-meaning-regressions.json")
    source += '''
record_path = files / "b201-review-meaning-regressions.json"
record = json.loads(record_path.read_bytes())
record["nativeRevision"] = "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5"
record["nativeSourceSha256"] = hashlib.sha256((files / "b192-native-Words.kt").read_bytes()).hexdigest()
record_path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\\n", "utf-8", newline="\\n")
'''
    assert '"b201-meaning-regressions.json"' not in source
    ast.parse(source)
    if kind == "word-meaning-source":
        effective = F / "b201-review-word-meaning-flat.py"
        assert not effective.exists()
        effective.write_text(source, "utf-8", newline="\n")
        print(json.dumps({"flatSourceSha256": hashlib.sha256(effective.read_bytes()).hexdigest(),
                          "initialOutputNameAbsent": True, "executed": False}))
        raise SystemExit(0)
    assert not (F / "b201-review-meaning-regressions.json").exists()
elif kind in {"gates", "reverse", "word-reading", "kanji-meaning"}:
    source = (F / "b193_checks.py").read_text("utf-8")
    for before, after in (
        ("b193", "b201"), ("B193", "B201"), ("batch-193", "batch-201"),
        ('"193"', '"201"'), ('"batch": 193', '"batch": 201'),
        ("twelve new words", "eight new words"), ("貫き通す", "魂"), ("貞節", "麻"),
    ):
        source = source.replace(before, after)
    replacements = {
        "gates": ("b201-gates-", "b201-gates-review-"),
        "reverse": ("b201-reverse-kanji.json", "b201-review-reverse-kanji.json"),
        "word-reading": ("b201-word-reading-proof.json", "b201-review-word-reading-proof.json"),
        "kanji-meaning": ("b201-kanji-meaning-proof.json", "b201-review-kanji-meaning-proof.json"),
    }
    anchor = 'exec(compile(s, str(template), "exec"))'
    assert source.count(anchor) == 1
    before, after = replacements[kind]
    injection = f"s = s.replace({before!r}, {after!r})\n"
    if kind == "kanji-meaning":
        injection += 's = s.replace("ten new kanji", "five new kanji")\n'
    source = source.replace(anchor, injection + anchor)
    sys.argv.insert(1, kind)
elif kind == "followup":
    source = (F / "b201_meaning_followup.py").read_text("utf-8")
    for before, after in (
        ("b201-author-draft-curation.json", "b201-author-draft-review-final.json"),
        ("b201-meaning-regressions.json", "b201-review-meaning-regressions.json"),
        ("len(pairs) == 27", "len(pairs) == 43"),
        ("len(old_targets) == 16", "len(old_targets) == 27"),
        ("5400", "8600"), ("3200", "5400"),
        ("sixteen old guard counterparts", "twenty-seven old guard counterparts"),
        ("b201-meaning-followup.json", "b201-review-meaning-followup.json"),
    ):
        assert before in source, before
        source = source.replace(before, after)
elif kind == "unguarded":
    source = (F / "b201_unguarded_meaning.py").read_text("utf-8")
    source = source.replace("b201-author-draft-curation.json", "b201-author-draft-review-final.json")
    source = source.replace("20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3",
                            "39c357fdff8467546d66eb18c2460b8c25e2408a")
    source = source.replace("b201-unguarded-meaning-effective.py", "b201-review-unguarded-effective.py")
    anchor = 'effective.write_text(source, "utf-8", newline="\\n")'
    assert source.count(anchor) == 1
    source = source.replace(anchor,
        'source = source.replace("b201-unguarded-meaning.json", "b201-review-unguarded-meaning.json")\n' + anchor)
else:
    raise ValueError(kind)
exec(compile(source, str(F / f"b201-review-{kind}-adapter.py"), "exec"))
