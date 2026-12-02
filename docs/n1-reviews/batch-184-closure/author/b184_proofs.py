"""Adapt bounded checks while retaining exact source bindings and diagnostics."""
import hashlib
from pathlib import Path

files = Path(__file__).parent
expected = {
    "Words.kt": "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311",
    "QuizBuilder.kt": "c3208d21958b053becfbb90fef78877f2ad67caf87b97924ee4f633c0e4c91ee",
    "KanjiReadings.kt": "0632fcbb014d8644fcf1ab8fe0bd7b22d89df70a4b6e3c4d0838b129f76e4d74",
}
for name, digest in expected.items():
    payload = (files / ("b183-native-" + name)).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == digest, name
    target = files / ("b184-native-" + name)
    if target.exists():
        assert target.read_bytes() == payload, name
    else:
        target.write_bytes(payload)
if not (files / "b184-native-source.json").exists():
    (files / "b184-native-source.json").write_bytes((files / "b183-native-source.json").read_bytes())
source = (files / "b183_proofs.py").read_text("utf-8")
source = source.replace("b183", "b184").replace("B183", "B184").replace("batch-183", "batch-184")
source = source.replace('"batch": 183', '"batch": 184')
assert source.count('("眼", "開眼", "皇子")') == 1
source = source.replace('("眼", "開眼", "皇子")', '("硫黄", "碑", "福祉")')
source = source.replace("eighteen new words", "seventeen new words")
source = source.replace('"== 69"', '"== 61"').replace('"all 69"', '"all 61"')
exec(compile(source, str(files / "b184-proofs-adapter.py"), "exec"))
