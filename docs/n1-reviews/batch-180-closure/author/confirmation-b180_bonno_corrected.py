"""Rebind the complete initial Bonno inventory to an exact corrected commit."""
import re
import sys
from pathlib import Path

files = Path(__file__).parent
assert len(sys.argv) == 2 and re.fullmatch(r"[0-9a-f]{40,64}", sys.argv[1])
expected = sys.argv[1]
assert expected != "99e6afab4651cd1398513557e6a81125a1a9c158"
source = (files / "b180_bonno_proof.py").read_text("utf-8")
old = 'assert head == "99e6afab4651cd1398513557e6a81125a1a9c158"'
assert source.count(old) == 1
source = source.replace(old, "assert head == " + repr(expected))
source = source.replace('out = files / "b180-bonno-proof.json"',
                        'out = files / "b180-bonno-proof-corrected.json"')
exec(compile(source, str(files / "b180-bonno-corrected-effective.py"), "exec"))
