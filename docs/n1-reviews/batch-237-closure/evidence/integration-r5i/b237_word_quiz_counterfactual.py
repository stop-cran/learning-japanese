"""Counterfactual for the r5->r5i word_quiz gate difference: undo only the upstream #91 quiz_exclusions additions.

On the r5i checkout, temporarily give the 8 upstream front-matter words (あちら あっち いずれ こっち しかし どっち どれ
プレゼント) their r5 front matter while keeping their r5i bodies, rerun the gate's word_quiz audit with the gate's exact
command, restore the files from the index and compare the output with the r5 gate output. Writes a JSON receipt; no commit.
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

F, R = Path(__file__).parent, Path.cwd()
REV, HEAD = "b3e156ff425b4ffb8d23397e0407db3a94e5ef93", "2cc51ee053b4029dd37f4a17be0f9095e6d14c68"
sha = lambda b: hashlib.sha256(b).hexdigest()
out = F / "b237-r5i-word-quiz-counterfactual.json"
assert not out.exists()
git = lambda *a: subprocess.check_output(["git", "-c", "core.quotepath=false", "-c", "core.autocrlf=false", *a], cwd=R)
assert git("rev-parse", "HEAD").decode().strip() == HEAD and not git("status", "--porcelain").strip()
pin = json.loads((F / "b237-r5i-upstream-pin.json").read_bytes())
fm_words = sorted(pin["frontMatterChanges"])
assert len(fm_words) == 8 and all(p.startswith("words/") for p in fm_words)
def split(raw):
    t = raw.decode("utf-8").replace("\r\n", "\n")
    assert t.startswith("---\n")
    end = t.index("\n---\n", 4) + 5
    return t[:end], t[end:]
rows = {}
try:
    for p in fm_words:
        fm5, body5 = split(git("cat-file", "blob", f"{REV}:{p}"))
        fmi, bodyi = split(git("cat-file", "blob", f"{HEAD}:{p}"))
        assert fm5 != fmi
        removed = [l for l in fmi.splitlines() if l not in fm5.splitlines()]
        assert all(l.startswith("quiz_exclusions:") for l in removed), (p, removed)
        rows[p] = {"r5i_frontMatterOnlyLines": removed, "bodyChangedUpstream": body5 != bodyi}
        (R / p).write_bytes((fm5 + bodyi).encode("utf-8"))
    ledger = json.loads((R / "docs" / "n1-sources" / "batch-237-progress.json").read_bytes())
    words = list(dict.fromkeys(r["article"][6:-3] for r in (ledger["supportMappings"] + ledger["supplementaryMappings"]) if r["newArticle"]))
    assert words == ["颯爽", "馨香", "優駿", "首魁", "麿"], words
    py = [sys.executable, "-B", "-X", "utf8"]
    tool = R / "docs" / "n1-reviews" / "batch-156-closure" / "packet" / "evidence" / "audits" / "word_quiz_audit.py"
    cmd = py + [str(F / "b171_legacy_check.py"), str(tool), str(R), *words]
    proc = subprocess.run(cmd, cwd=R, capture_output=True, env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"})
    text = proc.stdout + proc.stderr
finally:
    git("checkout", "-q", "--", *fm_words)
assert not git("status", "--porcelain").strip()
r5 = (F / "b237-b3e156ff425b-gates-r5" / "word_quiz.txt").read_bytes()
r5i = (F / "b237-2cc51ee053b4-gates-r5i" / "word_quiz.txt").read_bytes()
rec = {"head": HEAD, "reviewed": REV, "exitCode": proc.returncode, "frontMatterWords": rows,
       "counterfactualSha256": sha(text), "r5GateSha256": sha(r5), "r5iGateSha256": sha(r5i),
       "counterfactualEqualsR5": text == r5, "counterfactualEqualsR5i": text == r5i,
       "method": "r5i tree with only the 8 upstream quiz_exclusions lines reverted to their r5 front matter (r5i bodies kept, including the 9 body-only upstream words); same audit tool, wrapper, word list and pinned JMdict as the gate.",
       "limits": "One deterministic audit run; it attributes the listed reverse-draw changes to the exclusions, not a claim about every app draw."}
out.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({k: rec[k] for k in ("exitCode", "counterfactualEqualsR5", "counterfactualEqualsR5i")}))
