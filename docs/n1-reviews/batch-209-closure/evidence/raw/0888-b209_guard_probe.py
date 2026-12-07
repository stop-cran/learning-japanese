"""Use the existing hash-bound runner for C2's two omitted-pair counterexamples."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209_native_kanji_v3.py").read_text("utf-8")
source = source.replace('OUT = F / "b209-native-kanji-v3"',
                        'OUT = F / "b209-guard-counterexamples"')
source = source.replace('"b209_native_kanji_v3.kt"', '"b209_guard_probe.kt"')
start = source.index('    "limits": [')
end = source.index('\n    ],', start) + len('\n    ],')
source = source[:start] + '''    "limits": [
        "Real hash-bound Android core FrontMatter/QuizBuilder; unchanged signed B209 source inputs.",
        "Two direct pairs, three four-card pools, two orders, both pair targets and one neutral target,64 seeds.",
        "Before, two one-sided in-memory guards, and reverted stages; no repository content was changed.",
        "Pair co-occurrence for a neutral target is counted separately from target-pair exposure; it is not itself a semantic failure.",
        "A controlled native-selector witness, not an importer, scheduler, UI, device or arbitrary-pool guarantee."
    ],''' + source[end:]
effective = F / "b209-guard-probe-effective.py"
assert not effective.exists()
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
