from pathlib import Path
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
option = "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol"

def git(*args):
    p = subprocess.run(["git", *args], capture_output=True)
    return {"exitCode": p.returncode, "stdout": p.stdout.decode("utf-8"),
            "stderr": p.stderr.decode("utf-8")}

raw = (ROOT / "kanji" / "木.md").read_bytes()
base = subprocess.check_output(["git", "show",
    "03ab49d3433cd84540495b3de317877f33a68f0f:kanji/木.md"])
assert raw.count(b"\r\n") == raw.count(b"\n") == 48
assert base.count(b"\r\n") == base.count(b"\n") == 44
assert raw.split(b"---", 2)[1] == base.split(b"---", 2)[1]
assert not any(line.rstrip(b"\r").endswith((b" ", b"\t")) for line in raw.split(b"\n"))
default = git("diff", "--check")
aware = git("-c", option, "diff", "--check")
control = git("-c", option, "diff", "--no-index", "--check",
              str(F / "b205-whitespace-controls" / "base.txt"),
              str(F / "b205-whitespace-controls" / "space.txt"))
assert default["exitCode"] == 2 and aware["exitCode"] == 0
assert control["exitCode"] == 3 and "trailing whitespace." in control["stdout"]
record = {
    "cause": "All 44 accepted-base lines and all 48 current 木 lines use CRLF. No actual trailing space/tab precedes their line endings; the metadata header is byte-identical.",
    "default": default, "crAware": aware, "realSpaceControl": control,
    "initialProbeError": "The first probe incorrectly expected no-index --check to return the indexed code2. It actually returned3 while rejecting the real-space fixture; this is a harness expectation correction, not a content change.",
    "disposition": "Preserve the inherited CRLF and header. The per-command CR-aware check passes and still rejects real trailing spaces. No Git configuration, content or scope changed."
}
out = F / "b205-whitespace-diagnostic.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(record["disposition"])
