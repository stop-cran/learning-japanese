"""Freeze the source-backed B208 replacement without modifying its failed witness."""
from pathlib import Path
import copy
import difflib
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
OLD, OUT = F / "b208-draft-v1", F / "b208-draft-v2"
sys.path.insert(0, str(ROOT / "tools"))
from audit_n1_batch import metadata_and_hint


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def git(*args):
    return subprocess.check_output(["git", "--no-pager", "-c", "core.longpaths=true", *args])


def normalized(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


def save(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert not OUT.exists()
old_inventory = json.loads((OLD / "inventory.json").read_bytes())
for name, entry in old_inventory.items():
    assert sha(OLD.joinpath(*name.split("/")).read_bytes()) == entry["sha256"], name
old = json.loads((OLD / "selection.json").read_bytes())
selection = copy.deepcopy(old)
paths = set(old_inventory) - {"selection.json", "kanji/山.md", "words/山彦.md"}
paths |= {"kanji/俊.md", "words/俊彦.md"}
assert len(paths) == 25
dirty = set(git("diff", "--name-only", "-z").decode().split("\0")) - {""}
dirty |= set(git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0")) - {""}
assert dirty == paths | {"manifest.json"}, dirty ^ (paths | {"manifest.json"})
assert not (ROOT / "words" / "山彦.md").exists()
assert normalized(ROOT / "kanji" / "山.md") == git("show", f"{BASE}:kanji/山.md").replace(b"\r\n", b"\n")
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
assert len(manifest["files"]) == 10289
assert sum(len(v) for v in manifest.values() if isinstance(v, dict)) == 11357
assert "words/山彦.md" not in manifest["files"]

replacement = {
    "kanji": "彦", "kind": "on", "sourceReading": "ゲン", "spelling": "俊彦",
    "reading": "しゅんげん", "article": "words/俊彦.md", "entryId": "1882280",
    "senseNumber": 1, "additionalSenseNumbers": [], "reuse": False,
    "writtenPriority": [], "primaryWrittenPriority": [], "readingPriority": [],
    "senseFlags": {"1": ["rare term"]},
    "rationale": (
        "No qualifying-priority 彦 spelling exists in the complete pinned window. "
        "Withdraw the unpublished 山彦 question after an exact-native selector witness "
        "offered Nikkoku's valid やまひこ as wrong in 172/256 draws. "
        "俊彦/しゅんげん is the unrestricted rare noun in complete family 1882280, "
        "also verified in Daijisen and Nikkoku. Existing 俊 supplies シュン. "
        "Teach literary recognition with a labeled definition example, not a name "
        "pronunciation or an invented everyday collocation. This does not fix the app."
    ),
}
selection["selections"] = [replacement if row["kanji"] == "彦" else row
                           for row in selection["selections"]]
for c in selection["members"]:
    meta, _ = metadata_and_hint(normalized(ROOT / "kanji" / f"{c}.md").decode())
    selection["cards"][c]["metadata"] = meta
    if c != "彦":
        assert meta == old["cards"][c]["metadata"]
    else:
        preserved = {k: v for k, v in meta.items() if k not in ("quizOnyomi", "quizKunyomi")}
        assert preserved == {k: v for k, v in old["cards"][c]["metadata"].items()
                             if k not in ("quizOnyomi", "quizKunyomi")}
        assert meta["quizOnyomi"] == ["ゲン"] and meta["quizKunyomi"] == []
for row in selection["readingDispositions"]:
    if row["kanji"] != "彦":
        continue
    if row["reading"] == "ゲン":
        row.update(disposition="selected", supportArticles=["words/俊彦.md"],
                   sourceOnlyRationale=None)
    else:
        assert row["reading"] == "ひこ"
        row.update(disposition="source-only", supportArticles=[], sourceOnlyRationale=(
            "Retain 山彦/やまびこ and Nikkoku's やまひこ as reference. The new word "
            "question was withdrawn after 172 wrong-alternative exposures in 256 draws; "
            "the valid frozen ひこ reading is not removed."))
assert len(selection["readingDispositions"]) == 18
assert sum(row["disposition"] == "selected" for row in selection["readingDispositions"]) == 6
retained = set(selection["retained"]) - {"kanji/山.md"} | {"kanji/俊.md"}
selection["retained"] = {}
for name in sorted(retained):
    baseline = git("show", f"{BASE}:{name}").replace(b"\r\n", b"\n")
    current = normalized(ROOT.joinpath(*name.split("/")))
    assert metadata_and_hint(baseline.decode()) == metadata_and_hint(current.decode()), name
    selection["retained"][name] = {
        "baseNormalizedSha256": sha(baseline), "draftNormalizedSha256": sha(current),
        "metadataUnchanged": True,
    }
selection["typingHints"].pop("words/山彦.md")
selection["typingHints"]["words/俊彦.md"] = []
for name, expected in selection["typingHints"].items():
    _, actual = metadata_and_hint(normalized(ROOT.joinpath(*name.split("/"))).decode())
    assert [list(row) for row in actual] == expected, name
failure_dir = F / "b208-native-words-v1" / "reading-draft-v1"
failed = json.loads((failure_dir / "report.json").read_bytes())
assert failed["exitCode"] == 1
assert failed["resultLines"] == ["result\treading\t5824\t6\t24\t1536\t172"]
failure = {
    "candidateContentVersion": failed["contentVersion"],
    "candidateManifestSha256": failed["manifestSha256"],
    "reportSha256": sha((failure_dir / "report.json").read_bytes()),
    "stdoutSha256": sha((failure_dir / "stdout.tsv").read_bytes()),
    "stderrSha256": sha((failure_dir / "stderr.txt").read_bytes()),
    "resultLine": failed["resultLines"][0], "question": "山彦", "validAlternative": "やまひこ",
    "exposureCounts": {"All": 36, "All-reversed": 36, "Small+猫+犬+山": 36,
                       "Undersized+camera+hotel": 64},
    "rootCause": (
        "Words.kt ReadingOptions adds voicing mutations, including び to ひ, "
        "before pool alternatives. Only the primary reading initially occupies "
        "the used set; meaning exclusions and Type hints are not consulted."
    ),
    "scope": "Content selection correction only. The app selector is unchanged and its limitation persists.",
}
for line in (failure_dir / "stdout.tsv").read_text("utf-8").splitlines():
    parts = line.split("\t")
    if parts[0] == "reading" and parts[1] == "山彦":
        assert int(parts[4]) == failure["exposureCounts"][parts[2]]
selection["authorRevision"] = {
    "from": "b208-draft-v1",
    "sourceInventorySha256": sha((OLD / "inventory.json").read_bytes()),
    "failure": failure,
    "rejectedAlternatives": [
        {"word": "彦星", "reason": "Nikkoku records historical ひこほし; the traced ぼ-to-ほ mutation predicts the same hazard. No separately executed trial."},
        {"word": "彦", "reason": "Nipponica says secure independent-use examples are not established. Do not manufacture an ordinary standalone-boy example."},
    ],
    "otherCorrections": [
        "Attribute 彦's phonetic formation to Shinjigen and disclose 字通's different meaning-based analysis.",
        "Verify 公報 in complete pinned family 1274700; narrow the comparison to official bulletin and cite the entry.",
    ],
}
selection["status"] = "Second installed unpublished author draft; replacement native checks and independent reviews pending."
selection["limits"] = [
    "Author source reading, not independent acceptance.",
    "The preserved v1 failure is not erased by replacing the new question; no engine-fix or whole-corpus reading-safety claim.",
    "Type hints request primary spellings without changing accepted spellings, identity or grading.",
    "No Android UI, phone or font acceptance; issue 147 remains separate.",
]
OUT.mkdir()
unchanged, diffs = [], []
for name in sorted(paths):
    raw = normalized(ROOT.joinpath(*name.split("/")))
    assert sha(raw) == manifest["files"][name], name
    destination = OUT.joinpath(*name.split("/"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    prior = OLD.joinpath(*name.split("/"))
    if name.endswith(".md"):
        prior_text = prior.read_text("utf-8") if prior.exists() else ""
        if prior_text == raw.decode():
            unchanged.append(name)
        else:
            diffs.extend(difflib.unified_diff(prior_text.splitlines(keepends=True),
                                            raw.decode().splitlines(keepends=True),
                                            "v1/" + name, "v2/" + name))
for name in ("kanji/山.md", "words/山彦.md"):
    prior = OLD.joinpath(*name.split("/")).read_text("utf-8")
    current = normalized(ROOT.joinpath(*name.split("/"))).decode() if name.startswith("kanji/") else ""
    diffs.extend(difflib.unified_diff(prior.splitlines(keepends=True), current.splitlines(keepends=True),
                                    "v1/" + name, "v2/" + name))
assert len(unchanged) == 15
selection["authorRevision"]["unchangedArticleBodies"] = unchanged
save(OUT / "selection.json", selection)
(OUT / "manifest.json").write_bytes(manifest_raw)
(OUT / "learner-v1-to-v2.diff").write_text("".join(diffs), "utf-8", newline="\n")
save(OUT / "inventory.json", {
    p.relative_to(OUT).as_posix(): {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                                   "lines": len(p.read_bytes().splitlines())}
    for p in sorted(OUT.rglob("*")) if p.is_file()
})
print(json.dumps({"snapshot": str(OUT), "runtimePaths": len(paths), "unchangedArticles": 15,
                  "contentVersion": manifest["contentVersion"], "sourceRowsStillUnpublished": 163}))
