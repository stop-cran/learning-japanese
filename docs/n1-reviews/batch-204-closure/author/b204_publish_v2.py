"""Use the recorded integration parent without mislabeling the reviewed snapshot."""
from pathlib import Path
import sys

F = Path(__file__).parent
source = (F / "b204-publication-effective.py").read_text("utf-8")
before = '            assert git("rev-parse", "HEAD^1") == ledger["reviewedSnapshot"]'
after = '''            assert git("rev-parse", "HEAD^1") == integration.get("previousHead", ledger["reviewedSnapshot"])
            run("git", "merge-base", "--is-ancestor", ledger["reviewedSnapshot"],
                git("rev-parse", "HEAD^1"))'''
assert source.count(before) == 1
source = source.replace(before, after)
effective = F / "b204-publication-v2-effective.py"
compile(source, str(effective), "exec")
if effective.exists():
    assert effective.read_text("utf-8") == source
else:
    effective.write_text(source, "utf-8", newline="\n")
if sys.argv[1:] == ["--prepare"]:
    print("Prepared publisher; no authentication, commit or push executed.")
else:
    assert sys.argv[1:] in (["content"], ["receipt"], ["verify"])
    exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
