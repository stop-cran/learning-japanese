"""Run the established maintenance gates on the exact supported-hint candidate."""
from pathlib import Path
import sys

files = Path(__file__).parent
revision = sys.argv[1]
source = (files / "issue72_gates.py").read_text("utf-8")
old_revision = "3beafeb0a4cec1329794c5465416943a75e44b9a"
assert source.count(old_revision) == 1
source = source.replace(old_revision, revision).replace("issue72-gates-", "issue73-gates-")
exec(compile(source, "Issue 73 maintenance gates", "exec"))
