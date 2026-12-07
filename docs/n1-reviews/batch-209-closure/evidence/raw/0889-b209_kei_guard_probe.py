"""Apply the unchanged controlled-pool experiment to C2's two residual pairs."""
from pathlib import Path

F = Path(__file__).parent
kotlin = (F / "b209_guard_probe.kt").read_text("utf-8")
for old, new in (
    ('"惇"', '"慧"'),
    ('"衷", "允"', '"弁", "鋭"'),
    ('"享", "郭"', '"急", "悲"'),
):
    assert old in kotlin
    kotlin = kotlin.replace(old, new)
target = F / "b209_kei_guard_probe.kt"
assert not target.exists()
target.write_text(kotlin, "utf-8", newline="\n")
source = (F / "b209_guard_probe.py").read_text("utf-8")
for old, new in (
    ("b209-guard-counterexamples", "b209-kei-guard-counterexamples"),
    ("b209_guard_probe.kt", "b209_kei_guard_probe.kt"),
    ("b209-guard-probe-effective.py", "b209-kei-guard-probe-effective.py"),
):
    assert old in source
    source = source.replace(old, new)
exec(compile(source, str(F / "b209-kei-guard-wrapper-effective.py"), "exec"))
