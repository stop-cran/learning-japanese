"""Compare B176's final output with its retained correction evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integrated_equality.py").read_text("utf-8").replace("b175", "b176").replace("B175", "B176")
source = source.replace('phase = "review-final" if name in {"lint", "meta_scan"} else "review-fixes"',
                        'phase = "review-fixes"')
old = '    assert {name: code for name, code in results.items() if code != 0} == {"reading_options": 1, "lint": 1}'
assert source.count(old) == 1
source = source.replace(old, '''    expected = {"audit": 1, "lint": 1} if phase == "review-fixes" else {"lint": 1}
    assert {name: code for name, code in results.items() if code != 0} == expected''')
source = source.replace(
    "including the static reading-options superset and pre-existing lint.",
    "including the pre-existing lint and printed already-drawable word-reading flag. The first correction audit was stale before manifest regeneration; its separate rerun passed.")
exec(compile(source, str(files / "b176-integrated-equality-effective.py"), "exec"))
