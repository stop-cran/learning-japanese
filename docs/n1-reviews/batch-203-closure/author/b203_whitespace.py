"""Check the retained CRLF file without accepting actual trailing blanks."""
from pathlib import Path
import hashlib
import json
import subprocess
import tempfile

root, files = Path.cwd(), Path(__file__).parent
name = "kanji/人.md"
base = subprocess.check_output(["git", "show", "HEAD:" + name], cwd=root)
current = root.joinpath(*name.split("/")).read_bytes()
assert base.count(b"\r\n") == base.count(b"\n") == 49
assert current.count(b"\r\n") == current.count(b"\n") == 50
line, = [line for line in current.splitlines() if "伶人".encode() in line]
assert line == line.rstrip(b" \t")
whitespace = "blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol"


def run(args, cwd=root):
    p = subprocess.run(["git", "-c", "core.quotepath=false", *args],
                       cwd=cwd, capture_output=True)
    return {"args": args, "exitCode": p.returncode,
            "stdout": p.stdout.decode("utf-8"), "stderr": p.stderr.decode("utf-8")}


original = run(["diff", "--check", "--", name])
assert original["exitCode"] == 2 and "trailing whitespace" in original["stdout"]
corrected = run(["-c", "core.whitespace=" + whitespace, "diff", "--check", "--", name])
assert corrected["exitCode"] == 0
others = run(["diff", "--check", "--", ".", ":(exclude)" + name])
assert others["exitCode"] == 0
with tempfile.TemporaryDirectory(prefix="b203-whitespace-", dir=files) as directory:
    fixture = Path(directory)
    (fixture / "before.txt").write_bytes(b"old\r\n")
    (fixture / "after.txt").write_bytes(b"old\r\nnew\r\n")
    command = ["-c", "core.whitespace=" + whitespace, "diff", "--no-index",
               "--check", "--", "before.txt", "after.txt"]
    clean = run(command, fixture)
    assert clean["exitCode"] == 1 and not clean["stdout"] and not clean["stderr"]
    (fixture / "after.txt").write_bytes(b"old\r\nnew \r\n")
    negative = run(command, fixture)
    assert negative["exitCode"] == 3 and "trailing whitespace" in negative["stdout"]
assert root.joinpath(*name.split("/")).read_bytes() == current
record = {
    "article": name, "baseSha256": hashlib.sha256(base).hexdigest(),
    "currentSha256": hashlib.sha256(current).hexdigest(),
    "cause": "The existing index blob is CRLF, unlike adjacent LF-index files. The added line has only its inherited CRLF terminator, not a trailing space or tab. Default diff --check diagnoses that CR as trailing whitespace.",
    "disposition": "Preserve the existing file's newline convention and all learner bytes. Check only this file with explicit CR-at-EOL handling; all other changed paths use the default check. No repository or global configuration was changed.",
    "original": original, "crAware": corrected, "defaultForOtherPaths": others,
    "cleanCrlfControl": clean, "trailingBlankNegativeControl": negative,
    "controlExitSemantics": "No-index diff adds the ordinary difference bit:1 is clean changed content;3 additionally reports trailing whitespace. Repository diff --check uses0/2.",
    "fixtureRemoved": not Path(directory).exists(),
    "contentChanged": False,
}
out = root / "docs/n1-reviews/batch-203-author/whitespace-check.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"originalExit": original["exitCode"], "crAwareExit": corrected["exitCode"],
                  "otherPathsExit": others["exitCode"], "negativeControlExit": negative["exitCode"],
                  "contentChanged": False, "fixtureRemoved": record["fixtureRemoved"]}))
