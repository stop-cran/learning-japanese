"""Preserve the failing author draft, then synchronize derived audit metadata."""
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
ledger_path = root / "docs" / "n1-sources" / "batch-184-progress.json"
ledger = json.loads(ledger_path.read_bytes())
preserved = files / "b184-before-author-corrections"


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")


assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == ledger["baseCommit"]
assert not subprocess.check_output(["git", "diff", "--cached", "--name-only"]).strip()
if sys.argv[1:] == ["capture"]:
    paths = {f"kanji/{ch}.md" for ch in ledger["membership"]}
    paths |= {f"strokes/{ch}.json" for ch in ledger["membership"]}
    paths |= {row["article"] for row in ledger["supportMappings"] if row["newArticle"]}
    paths |= {row["article"] for row in ledger["changedReusedPassages"]}
    paths |= {"manifest.json"}
    paths |= {f"docs/n1-sources/batch-184-{name}" for name in (
        "membership.json", "progress.json", "jmdict-selection.json", "jmdict.xml",
        "external-evidence.json", "stroke-evidence.json")}
    assert len(paths) == 61 and not preserved.exists()
    payloads = [("runtime/" + name, (root / name).read_bytes()) for name in sorted(paths)]
    payloads += [("author/" + name, (files / name).read_bytes()) for name in (
        "b184_content.py", "b184_render.py", "b184-render-effective.py", "b184-local-proofs.json")]
    payloads += [("gates/" + path.name, path.read_bytes())
                 for path in sorted((files / "b184-gates-initial").iterdir()) if path.is_file()]
    binding = {}
    for name, payload in payloads:
        target = preserved / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        binding[name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
    save(preserved / "binding.json", {
        "baseCommit": ledger["baseCommit"], "state": "Uncommitted author draft, never published.",
        "files": binding,
        "observedFailures": {
            "readingExposure": "硫/リュウ can offer actual outside-table ル via curated 流 or fallback.",
            "audit": "The linked character interrupted literal 称める in words/ほめる.md, so the exact spelling assertion failed.",
            "warnings": "祉/祥 exclusion was mirrored on both new cards; nine errors and 72 warnings are identical to the inherited lint baseline.",
        },
    })
    print(json.dumps({"preservedRuntimePaths": len(paths), "capturedFiles": len(binding)}))
elif sys.argv[1:] == ["sync"]:
    import yaml
    assert preserved.exists() and "authorCorrections" not in ledger["sources"]
    passages = []
    for name in sorted({row["article"] for row in ledger["changedReusedPassages"]}):
        baseline = subprocess.check_output(["git", "show", ledger["baseCommit"] + ":" + name])
        before = baseline.decode("utf-8").replace("\r\n", "\n")
        after = (root / name).read_text("utf-8")
        old, new = before.split("\n\n"), after.split("\n\n")
        operations = [row for row in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes()
                      if row[0] != "equal"]
        if any(kind != "replace" for kind, *_ in operations):
            passages.append({"article": name, "before": before, "after": after})
        else:
            rebuilt = before
            for _, a, b, c, d in operations:
                previous, following = "\n\n".join(old[a:b]), "\n\n".join(new[c:d])
                assert previous and rebuilt.count(previous) == 1, name
                passages.append({"article": name, "before": previous, "after": following})
                rebuilt = rebuilt.replace(previous, following, 1)
            assert rebuilt == after, name
        style = "\r\n" if b"\r\n" in baseline else "\n"
        (root / name).write_bytes(after.replace("\n", style).encode("utf-8"))
    ledger["changedReusedPassages"] = passages
    for row in ledger["kanjiQuizAudit"]["directExclusions"]:
        meta = yaml.safe_load((root / "kanji" / (row["kanji"] + ".md")).read_text("utf-8").split("---", 2)[1])
        row["exclude"] = meta["quiz_exclusions"]
        options = meta["distractors"]
        ledger["quizAudit"][row["kanji"]] = {
            "title": meta["title"], "distractors": options,
            "labels": [yaml.safe_load((root / "kanji" / (ch + ".md")).read_text("utf-8").split("---", 2)[1])["title"]
                       for ch in options],
        }
    for row in ledger["wordQuizAudit"]["directExclusions"]:
        meta = yaml.safe_load((root / "words" / (row["word"] + ".md")).read_text("utf-8").split("---", 2)[1])
        row["exclude"] = meta["quiz_exclusions"]
    ledger["sources"]["authorCorrections"] = {
        "uncommittedOriginal": "Preserved byte-for-byte in b184-before-author-corrections; no failed draft was published.",
        "readingCollision": "Replace 硫's 流/硝/砕 with 研/破/硝; rerun exact exposure before claiming the collision fixed.",
        "spellingEvidence": "Keep literal rare 称める together, placing the link on 称 in the allocation explanation. No audit check was weakened.",
        "mirrors": "Keep each new-new direct exclusion on one side only; the native relation is undirected.",
        "limits": "Author corrections are not independent review. Revised validation remains required.",
    }
    save(ledger_path, ledger)
    print(json.dumps({"changedReusedArticles": len({row["article"] for row in passages}),
                      "runtimePublished": False}))
else:
    raise ValueError("Expected capture or sync")
