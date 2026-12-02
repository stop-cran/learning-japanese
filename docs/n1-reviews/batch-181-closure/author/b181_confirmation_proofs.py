"""Verify actual B181 repairs against the immutable initial review snapshot."""
import ast
import hashlib
import json
import random
import subprocess
from pathlib import Path

import n1lib
import reading_exposure as rexp
import reading_options as ro
import yaml

root = Path.cwd()
files = Path(__file__).parent
initial = "bfc689002e636a601ed0483628f7c7509c2de1d5"


def before_meta(name):
    data = subprocess.check_output(["git", "show", initial + ":" + name]).decode("utf-8")
    return yaml.safe_load(data.split("---", 2)[1])


current = {ch: meta for ch, (meta, _) in n1lib.load_cards()[0].items()}
ledger = json.loads((root / "docs/n1-sources/batch-181-progress.json").read_bytes())
assert ledger["sources"]["readingSafetyAdditions"] == {"獲": ["と.る"]}
old_target = rexp.PCard("獲", before_meta("kanji/獲.md"))
target = rexp.PCard("獲", current["獲"])
assert old_target.quiz_readings("kun") == ["え.る"]
assert target.kun == old_target.kun == ["え.る"]
assert target.on == old_target.on == ["カク"]
assert target.quiz_readings("on") == old_target.quiz_readings("on") == ["カク"]
assert target.quiz_readings("kun") == []
cards = [rexp.PCard(ch, meta) for ch, meta in current.items()]
starter = [c for c in cards if "starter" in c.tags]
pools = rexp.pools_of(cards) + [(rexp.STARTER_LABEL, rexp.starter_pool(starter, target))]
reading = []
for label, pool in pools:
    prompts = [(kind, raw) for kind in ro.KINDS for raw in target.quiz_readings(kind)]
    assert prompts == [("on", "カク")]
    for kind, raw in prompts:
        reach = rexp.reach(target, kind, ro.key(raw), pool, ro.excluded_keys(target))
        assert "とる" not in reach["reachable"]
        for seed in range(1000):
            choices = ro.question(target, kind, pool, {c.kanji: c for c in pool},
                                  random.Random(seed), ro.key(raw), ro.excluded_keys(target))
            assert "とる" not in choices
    reading.append({"pool": label, "prompts": prompts, "kunPrompts": 0,
                    "attestedToruWrongOptions": 0, "onSamples": 1000})

source_path = files / "b181_kanji_meaning_proof.py"
parsed = ast.parse(source_path.read_text("utf-8"))
functions = [node for node in parsed.body
             if isinstance(node, ast.FunctionDef) and node.name in ("excluded", "options")]
assert len(functions) == 2
namespace = {"random": random}
exec(compile(ast.Module(body=functions, type_ignores=[]), str(source_path), "exec"), namespace)
excluded, options = namespace["excluded"], namespace["options"]
meaning = []
for other in ("昭", "朗"):
    names = ["爽", other, "一", "丁"]
    before = {ch: before_meta(f"kanji/{ch}.md") for ch in names}
    after = {ch: current[ch] for ch in names}
    assert not excluded(before, "爽", other) and excluded(after, "爽", other)
    for target_name, forbidden in (("爽", other), (other, "爽")):
        for seed in range(100):
            old, new = options(before, target_name, seed), options(after, target_name, seed)
            assert forbidden in old and len(old) == 3
            assert forbidden not in new and len(new) == 2
        meaning.append({"target": target_name, "forbidden": forbidden,
                        "pool": names, "beforeDrawable": True, "afterDrawable": False, "seeds": 100})
    for seed in range(100):
        assert {"爽", other} <= set(options(before, "一", seed))
        assert not {"爽", other} <= set(options(after, "一", seed))
    meaning.append({"target": "一", "forbiddenWrongPair": ["爽", other], "pool": names,
                    "beforeBothDrawable": True, "afterBothDrawable": False, "seeds": 100})

preserved = ["words/さわやか.md", "words/尚.md", "words/得る.md",
             "words/玉.md", "words/算盤.md", "kanji/暑.md"]
for name in preserved:
    actual = yaml.safe_load((root / name).read_text("utf-8").split("---", 2)[1])
    assert actual == before_meta(name), name
changed = subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false",
     "-c", "core.quotepath=false", "diff", "--name-only", initial]
).decode("utf-8").splitlines()
record = {
    "initialSnapshot": initial,
    "checkedHead": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "currentChangedFiles": {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in changed},
    "reading": reading, "meaningFixtures": meaning, "preservedMetadata": preserved,
    "selectedRows": sum(row["selected"] for row in ledger["readingDispositions"]),
    "offeredKeys": sum(len(row["onKeys"]) + len(row["kunKeys"]) for row in ledger["curatedProjection"]),
    "limits": "Actual corrected files compared with exact initial Git blobs, using retained Python selectors. Partial meaning fixtures do not establish shipped depleted-pool reachability; no native/device execution. Bind current file hashes when signing the corrected snapshot.",
}
assert record["selectedRows"] == 14 and record["offeredKeys"] == 13
(files / "b181-confirmation-proofs.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"readingPools": len(reading), "preservedOnDraws": 3000,
                  "meaningFixtures": len(meaning), "selectedRows": 14, "offeredKeys": 13}))
