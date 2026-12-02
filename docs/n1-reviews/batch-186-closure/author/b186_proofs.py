"""Bind prior inspected proof machinery to B186, without inherited exceptions."""
import hashlib
from pathlib import Path

files = Path(__file__).parent
expected = {
    "Words.kt": "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311",
    "QuizBuilder.kt": "c3208d21958b053becfbb90fef78877f2ad67caf87b97924ee4f633c0e4c91ee",
    "KanjiReadings.kt": "0632fcbb014d8644fcf1ab8fe0bd7b22d89df70a4b6e3c4d0838b129f76e4d74",
}
for name, digest in expected.items():
    assert hashlib.sha256((files / ("b186-native-" + name)).read_bytes()).hexdigest() == digest
assert (files / "b186-native-source.json").exists()
source = (files / "b183_proofs.py").read_text("utf-8")
source = source.replace("b183", "b186").replace("B183", "B186").replace("batch-183", "batch-186")
source = source.replace('"batch": 183', '"batch": 186')
assert source.count('("眼", "開眼", "皇子")') == 1
source = source.replace('("眼", "開眼", "皇子")', '("網戸", "紳士", "通信網")')
source = source.replace('"== 69"', '"== 68"').replace('"all 69"', '"all 68"')
source = source.replace('"eighteen new words"', '"nineteen new words"')
needle = 'exec(compile(source, str(files / f"b186-{kind}-adapter.py"), "exec"))'
assert source.count(needle) == 1
source = source.replace(needle,
    '(files / f"b186-{kind}-effective.py").write_text(source, "utf-8", newline="\\n")\n' + needle)
exec(compile(source, str(files / "b186-proofs-adapter.py"), "exec"))
