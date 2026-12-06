"""Run seven literal B203 pair expectations through the pinned JVM harness."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b202-native-guards-effective.py").read_text("utf-8")
source = source.replace("b202", "b203").replace("B202", "B203")
before = "assert len(pairs) == len(set(pairs)) == 29"
assert source.count(before) == 1
source = source.replace(before, "assert len(pairs) == len(set(pairs)) == 7")
source = source.replace("Twenty-nine hand-authored pair cases,", "Seven hand-authored pair cases,")
effective = F / "b203-native-guards-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
