"""Run fresh checks under new filenames; keep first-integration evidence intact."""
from pathlib import Path
import sys

F = Path(__file__).parent
assert sys.argv[1:] in (["delivery"], ["native"])
kind = sys.argv[1]
source = (F / ("b204_integration_" + kind + ".py")).read_text("utf-8")
for before, after in (
    ("e89a4bad066755c911e20b73a579fd5e21396e9d", "717b43bf060c2f7b71b1706221dfb73f16f056f2"),
    ("455662043a617ef047ef35e0768751acd1770fbe", "0f533b835c445a96182943042a8bc8a1e520b37a"),
    ("24866b2b421921ee", "dcbbd8f0e299d0bb"),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
if kind == "delivery":
    for before, after in (
        ('assert git("rev-parse", "HEAD^1").decode().strip() == REVIEWED',
         'assert git("rev-parse", "HEAD^1").decode().strip() == "e89a4bad066755c911e20b73a579fd5e21396e9d"'),
        ('{"words/ちょっと.md", "words/少し.md"}',
         '{"words/ちょっと.md", "words/少し.md", "words/遠い.md"}'),
        ("upstream's two word changes", "upstream's three word changes"),
    ):
        assert source.count(before) == 1, before
        source = source.replace(before, after)
else:
    assert source.count("integrated-v1") == 6
    source = source.replace("integrated-v1", "integrated-v2")
    for before, after in (
        ("b204-integration-hiei-alternative-v1", "b204-integration-hiei-alternative-v2"),
        ("b204-integration-hiei-probe-effective.py", "b204-integration-hiei-probe-v2-effective.py"),
        ("b204-integration-native-v1", "b204-integration-native-v2"),
    ):
        assert source.count(before) >= 1, before
        source = source.replace(before, after)
effective = F / ("b204-integration-" + kind + "-v2-effective.py")
compile(source, str(effective), "exec")
assert not effective.exists(), "Inspect the existing attempt before rerunning."
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
