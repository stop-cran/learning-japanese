"""Reproduce final diagnostics and unfiltered label vectors without replacing earlier runs."""
import sys
from pathlib import Path

F = Path(__file__).parent
kind = sys.argv.pop(1)
if kind in {"local", "meta"}:
    source = (F / "b201_analysis.py").read_text("utf-8")
    source = source.replace('("b201-" + kind + "-adapter-effective.py")',
                            '("b201-review-" + kind + "-adapter-effective.py")')
    if kind == "local":
        anchor = 'effective.write_text(source, encoding="utf-8", newline="\\n")'
        assert source.count(anchor) == 1
        source = source.replace(anchor,
            'source = source.replace("b201-local-proofs.json", "b201-review-local-proofs.json")\n' + anchor)
    sys.argv.insert(1, kind)
elif kind == "labels":
    source = (F / "b201_inspect_labels.py").read_text("utf-8")
    source = source.replace("b201-gates-curation", "b201-gates-review-final")
    source = source.replace("== declared_count == 903", "== declared_count")
    source = source.replace("b201-inspect-labels-effective.py", "b201-review-inspect-labels-effective.py")
    anchor = 'effective.write_text(source, "utf-8", newline="\\n")'
    assert source.count(anchor) == 1
    edits = "\n".join(
        f"source = source.replace({before!r}, {after!r})"
        for before, after in (
            ("b201-meaning-regressions.json", "b201-review-meaning-regressions.json"),
            ("b201-unguarded-meaning.json", "b201-review-unguarded-meaning.json"),
            ("b201-kanji-meaning-proof.json", "b201-review-kanji-meaning-proof.json"),
        )
    )
    source = source.replace(anchor, edits + "\n" + anchor)
else:
    raise ValueError(kind)
exec(compile(source, str(F / f"b201-review-{kind}-diagnostics.py"), "exec"))
