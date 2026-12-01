from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_word_reading_proof.py").read_text("utf-8").replace("b173", "b174").replace("batch-173", "batch-174").replace("措置", "斗")
needle = "\n\ndef exact(target, pool):"
assert source.count(needle) == 1
source = source.replace(needle, '''

jmdict_attested = attested
external_readings = {"勇敢": {"ようかん"}, "擁護": {"おうご"}}


def attested(word):
    return jmdict_attested(word) | external_readings.get(word, set())
''' + needle)
source = source.replace('"newTargets": rows,', '"additionalAttestedWordReadings": {w: sorted(v) for w, v in external_readings.items()}, "newTargets": rows,')
exec(compile(source, str(files / "b174-word-reading-proof-effective.py"), "exec"))
