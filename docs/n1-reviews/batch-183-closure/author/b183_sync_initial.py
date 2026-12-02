"""Preserve the actual initial draft and reconcile bounded author corrections."""
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import yaml

root = Path.cwd()
files = Path(__file__).parent
original = files / "b183-initial-runtime-draft"
ledger_path = root / "docs/n1-sources/batch-183-progress.json"
ledger = json.loads(ledger_path.read_bytes())


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false",
         "-c", "core.autocrlf=false", *args])


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    "utf-8", newline="\n")


def preserve():
    assert not original.exists()
    assert git("rev-parse", "HEAD").decode().strip() == ledger["baseCommit"]
    paths = git("ls-files", "-m", "-o", "--exclude-standard").decode("utf-8").splitlines()
    expected = {f"{folder}/{ch}.{suffix}" for ch in ledger["membership"]
                for folder, suffix in (("kanji", "md"), ("strokes", "json"))}
    expected |= {row["article"] for row in ledger["supportMappings"] if row["newArticle"]}
    expected |= {row["article"] for row in ledger["changedReusedPassages"]}
    expected |= {f"docs/n1-sources/batch-183-{name}" for name in (
        "membership.json", "progress.json", "jmdict-selection.json", "jmdict.xml",
        "external-evidence.json", "stroke-evidence.json")}
    expected.add("manifest.json")
    assert set(paths) == expected and len(paths) == 70
    captured = {}
    for name in paths:
        payload = (root / name).read_bytes()
        target = original / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        captured[name] = {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
    save(original / "binding.json", {
        "baseCommit": ledger["baseCommit"],
        "state": "Uncommitted initial author draft; not a reviewed or published candidate.",
        "files": captured,
        "failedGates": "b183-gates-draft/results.json",
    })
    print(json.dumps({"capturedInitialPaths": len(captured), "published": False}))


def sync():
    assert original.exists() and "authorCorrections" not in ledger["sources"]
    names = {row["article"] for row in ledger["changedReusedPassages"]}
    passages = []
    for name in sorted(names):
        baseline = git("show", ledger["baseCommit"] + ":" + name)
        path = root / name
        before = baseline.decode("utf-8").replace("\r\n", "\n")
        after = path.read_text("utf-8")
        if before.endswith("\n") and not after.endswith("\n"):
            after += "\n"
            style = "\r\n" if b"\r\n" in baseline else "\n"
            path.write_bytes(after.replace("\n", style).encode("utf-8"))
        if before == after:
            continue
        old, new = before.split("\n\n"), after.split("\n\n")
        operations = [row for row in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes()
                      if row[0] != "equal"]
        if any(kind != "replace" for kind, *_ in operations):
            passages.append({"article": name, "before": before, "after": after})
            continue
        rebuilt = before
        for _, a, b, c, d in operations:
            source, replacement = "\n\n".join(old[a:b]), "\n\n".join(new[c:d])
            assert source and rebuilt.count(source) == 1, name
            passages.append({"article": name, "before": source, "after": replacement})
            rebuilt = rebuilt.replace(source, replacement, 1)
        assert rebuilt == after, name
    ledger["changedReusedPassages"] = passages
    for ch in ledger["membership"]:
        header = yaml.safe_load((root / "kanji" / (ch + ".md")).read_text("utf-8").split("---", 2)[1])
        labels = []
        for other in header["distractors"]:
            value = yaml.safe_load((root / "kanji" / (other + ".md")).read_text("utf-8").split("---", 2)[1])
            labels.append(value["title"])
        ledger["quizAudit"][ch] = {
            "title": header["title"], "distractors": header["distractors"], "labels": labels}
    ledger["sources"]["authorCorrections"] = {
        "initialBinding": "b183-initial-runtime-draft/binding.json",
        "literalAliases": "Keep 盟う and 硝子 contiguous while linking their characters separately. The audit requires literal spelling evidence; the original fragmented Markdown links were readable but did not satisfy that check.",
        "blindReading": "Initial 盲 distractors 亡/忘/育 offered attested outside-table ボウ as wrong: both production pools and all 100 sampled seeds reproduced it. Replace them with existing 育/音/背; preserve モウ/めくら frozen metadata and the ボウ recognition note. Corrected production, Starter and one-holder tests remain required.",
        "notes": "Explain existing 病 in 癒's Notes and the 君 meaning exclusion in 皇's Notes.",
        "formatting": "Preserve original terminal newlines and discard the renderer's newline-only 誓 change. No baseline reading array, identity or level is changed.",
        "limits": "Author corrections are not independent review or native execution. Initial bytes and failing outputs remain preserved.",
    }
    save(ledger_path, ledger)
    print(json.dumps({"changedExistingArticles": len({row["article"] for row in passages}),
                      "reciprocalPairs": len(ledger["requiredReciprocalPairs"])}))


{"preserve": preserve, "sync": sync}[sys.argv[1]]()
