"""Run literal B204 readings and the parked-只 regression on actual selector code."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b202_native_reading.py").read_text("utf-8")
start, end = source.index("HARNESS = r'''"), source.index("\n\nlabel = sys.argv[1]")
source = source[:start] + "HARNESS = " + repr(
    "\n" + (F / "b204_native_reading.kt").read_text("utf-8")
) + source[end:]
source = source.replace('OUT = F / "b202-native-reading"', 'OUT = F / "b204-native-reading"')
source = source.replace(
    '"expectedCase": {"target": "布", "neverWrongKey": "の", "source": "JMdict 2671670"},',
    '"expectedCase": {"source": "Literal frozen/source reading inventories in b204_native_reading.kt; '
    'three retained ただ prompts compare accepted baseline with current six-card inputs. '
    'The parked 只 is absent."},'
)
source = source.replace(
    "All shipped kanji parsed; five 布 prompts in four pools, 64 Kotlin seeds each.",
    "All current2039 kanji parsed; six selected prompts in N1/All/Starter and every one-holder pool "
    "for their literal alternatives, plus three retained prompts before/after,64 Kotlin seeds each.",
)
effective = F / "b204-native-reading-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
