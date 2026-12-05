"""Reproduce the two EnToJp prompts and the 24 ordered native option draws for each, on both real word trees."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile
import time
import zipfile

import witness_n1_support_readings as compiler


BEFORE = "0b071ffdd2aba7170dcf147d99d1d7ecdf17d482"
AFTER = "997ddde7f05d2de8765e5b4a00e6e5f1abfb4ce2"
PREVIOUS = "3119220be9d7c0bb1f3e60afc0e5dccf403efaac381e19b6f0fe1630b69caf71"

MAIN = r'''
    for ((index, file) in args.withIndex()) {
        val stage = listOf("before", "after")[index]
        val entities = cards(file)
        val byId = entities.associateBy { it.word }
        val pool = entities.map { it.toCard() }
        check(entities.size == 5718 && byId.size == entities.size)
        for (id in listOf("搾る", "絞る")) {
            val entity = byId.getValue(id)
            val direction = WordDirection.EnToJp
            selectedLocale = "en"
            val en = promptHint(entity)
            selectedLocale = "ru"
            val ru = promptHint(entity)
            for (seed in 0..23) {
                val options = WordQuizBuilder.options(entity.toCard(), pool, direction, Random(seed))
                val row = mutableListOf(stage, id, seed.toString(), entity.title, en, ru,
                    ChoiceResult(entity, direction, id).key)
                check(options.size == 4 && options.distinctBy { it.word }.size == 4)
                check(options.count { ChoiceResult(entity, direction, it.word).correct } == 1)
                for (o in options) {
                    val card = byId.getValue(o.word)
                    row.addAll(listOf(o.word, o.label, card.title, card.reading,
                        ChoiceResult(entity, direction, o.word).correct.toString()))
                }
                check(row.none { '\t' in it || '\n' in it || '\r' in it })
                println(row.joinToString("\t"))
            }
        }
    }
}
'''


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("repo", "previous_capture", "report", "capture"):
        p.add_argument(arg, type=Path)
    a = p.parse_args()
    if a.report.exists() or a.capture.exists():
        p.error("outputs must be new files")
    sha = lambda data: hashlib.sha256(data).hexdigest()
    original = a.previous_capture.read_bytes()
    assert sha(original) == PREVIOUS
    with zipfile.ZipFile(io.BytesIO(original)) as z:
        prov = json.loads(z.read("provenance.json"))
        assert all(sha(z.read(k)) == v for k, v in prov["sha256"].items())
        assert z.read("tools/witness_n1_support_readings.py") == Path(compiler.__file__).read_bytes()
        src = z.read("derived/Replay.kt").decode().replace("\r\n", "\n")
        previous = json.loads(z.read("result/native-report.json"))
        vm_file, = [k for k in z.namelist() if k.endswith("/WordQuizViewModel.kt")]
        screen_file, = [k for k in z.namelist() if k.endswith("/WordQuizScreen.kt")]
        vm, screen = (z.read(k).decode().replace("\r\n", "\n") for k in (vm_file, screen_file))
    key_prop, = re.findall(r"^        val key: String get\(\) = [^\n]+\n        val correct: Boolean get\(\) = [^\n]+",
                           vm, flags=re.M)
    assert "WordQuizUi.Answer(q.word, q.direction, q.options, word," in vm
    assert all(t in screen for t in ("WordQuizPrompt(s.word, s.direction, s.font, big = true,",
                                     "WordQuizChoices(s) { vm.pick(it, origin = s) }",
                                     "onPick(option.word)", "WordOptionLabel(option.label,"))
    declarations, prior_main = src.split("fun main(args: Array<String>) {")
    reader, _ = prior_main.split("    val targets = mapOf(", 1)
    assembled = (declarations + "\nprivate data class ChoiceResult(val word: WordEntity, val direction: WordDirection, "
                 "val picked: String) {\n" + key_prop + "\n}\nfun main(args: Array<String>) {" + reader + MAIN)
    git = lambda *s, data=None: subprocess.check_output(["git", "-C", a.repo, *s], input=data)
    root = Path(tempfile.mkdtemp(dir=Path.cwd(), prefix="n1-shiboru-choices-"))
    try:
        inputs = []
        for stage, ref in (("before", BEFORE), ("after", AFTER)):
            listed = [line.split(b"\t", 1) for line in git("ls-tree", "-r", "-z", ref, "--", "words").split(b"\0")
                      if line.endswith(b".md")]
            ids = [meta.split()[2] for meta, _ in listed]
            stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(v + b"\n" for v in ids)))
            path = root / (stage + ".bin")
            with path.open("wb") as out:
                out.write(struct.pack(">i", len(listed)))
                for (_, name), oid in zip(listed, ids):
                    got, kind, n = stream.readline().split()
                    assert got == oid and kind == b"blob"
                    for field in (name[6:-3], stream.read(int(n))):
                        out.write(struct.pack(">i", len(field)))
                        out.write(field)
                    assert stream.read(1) == b"\n"
            assert not stream.read()
            with path.open("rb") as f:
                assert hashlib.file_digest(f, "sha256").hexdigest() == previous["inputs"][stage]["allWordInputSha256"]
            inputs.append(path)
        cmd = compiler.compile_replay(root, assembled)
        raw = subprocess.check_output([*cmd, *inputs])
        compiled = (root / "Replay.kt").read_bytes()
    finally:
        for attempt in range(5):
            try:
                shutil.rmtree(root)
                break
            except PermissionError:
                if attempt == 4:
                    raise
                time.sleep(0.5 * (attempt + 1))
    stages = {"before": [], "after": []}
    for line in raw.decode().splitlines():
        stage, word, seed, title, en, ru, key, *rest = line.split("\t")
        assert len(rest) == 20
        opts = [dict(pickedId=i, label=l, title=t, reading=r, correct=c == "true")
                for i, l, t, r, c in zip(*(iter(rest),) * 5)]
        assert sum(o["correct"] for o in opts) == 1 and next(o["pickedId"] for o in opts if o["correct"]) == key == word
        stages[stage].append(dict(target=word, seed=int(seed), promptTitle=title, hints={"en": en, "ru": ru},
                                  gradingKey=key, orderedOptions=opts))
    expected = [(w, n) for w in ("搾る", "絞る") for n in range(24)]
    for stage, rows in stages.items():
        assert [(r["target"], r["seed"]) for r in rows] == expected
        hints = {(h["word"], h["locale"]): h for h in previous["stages"][stage]["hints"]}
        assert all(r["hints"][lang] == hints[r["target"], lang]["hint"] and
                   r["promptTitle"] == hints[r["target"], lang]["title"] for r in rows for lang in ("en", "ru"))
    assert all({k: v for k, v in l.items() if k != "hints"} == {k: v for k, v in r.items() if k != "hints"}
               for l, r in zip(stages["before"], stages["after"]))
    data = dict(direction="EnToJp", seeds="0..23 per target, independent Kotlin Random(seed)",
                pool="5,718 committed English word articles in Git filename order",
                inputs=previous["inputs"], androidRevision=previous["androidRevision"], sourceCaptureSha256=PREVIOUS,
                compiledSourceSha256=sha(compiled), nativeOutputSha256=sha(raw), stages=stages,
                limits="Underlying option label, selection value, grading key and computed correctness; not the optional "
                       "additional kanji help text, a Compose/device rendering, actual user sessions, exposure rates, "
                       "or a measurement of whether a learner recognizes the component.")
    report = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
    files = {"source/previous-capture.zip": original, "derived/Replay.kt": compiled, "result/native-stdout.tsv": raw,
             "result/entojp-choices.json": report, "tools/replay_issue73_entojp_choices.py": Path(__file__).read_bytes(),
             "tools/witness_n1_support_readings.py": Path(compiler.__file__).read_bytes()}
    provenance = dict(sha256={k: sha(v) for k, v in sorted(files.items())}, source=previous["androidRevision"],
                      command="python -B tools/replay_issue73_entojp_choices.py CONTENT_REPO source/previous-capture.zip "
                              "NEW_REPORT.json NEW_CAPTURE.zip",
                      derivation="Unmodified parser, mappings, tag localization, words/option selectors and resources from "
                                 "the hash-verified preceding capture. EnToJp only; Answer.key/correct properties copied "
                                 "from the raw view model, in an isolated data class. See prior Android Apache-2.0 license.")
    files["provenance.json"] = (json.dumps(provenance, indent=2) + "\n").encode()
    with zipfile.ZipFile(a.capture, "x") as z:
        for name, value in sorted(files.items()):
            z.writestr(zipfile.ZipInfo(name), value, compress_type=zipfile.ZIP_DEFLATED)
    a.report.write_bytes(report)
    print("48 EnToJp quartets per tree; all keys, titles, IDs and labels equal, 48 changed orthographic hints.")
    print("report", sha(report), "capture", sha(a.capture.read_bytes()), "native stdout", sha(raw))


if __name__ == "__main__":
    main()
