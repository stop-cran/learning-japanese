"""Preserve original proofs and run the label-corrected B201 checks."""
import hashlib
import json
import shutil
import sys
from pathlib import Path

F = Path(__file__).parent
kind = sys.argv.pop(1)
if kind == "archive":
    out = F / "b201-proofs-curation"
    out.mkdir(exist_ok=False)
    names = [
        "b201-reverse-kanji.json", "b201-kanji-meaning-proof.json",
        "b201-meaning-regressions.json", "b201-meaning-followup.json",
        "b201-local-proofs.json", "b201-word-reading-proof.json",
        "b201-unguarded-meaning.json",
    ]
    hashes = {}
    for name in names:
        raw = (F / name).read_bytes()
        (out / name).write_bytes(raw)
        hashes[name] = hashlib.sha256(raw).hexdigest()
    (out / "inventory.json").write_text(json.dumps(hashes, indent=2) + "\n", "utf-8")
    print(json.dumps({"preservedProofFiles": len(hashes)}))
elif kind == "native":
    source = (F / "b201_native_guards.py").read_text("utf-8")
    source = source.replace("27 authored", "40 authored").replace("== 27", "== 40")
    source = source.replace("Twenty-seven authored", "Forty authored")
    source = source.replace("b201-native-guards-effective.py", "b201-native-labels-effective.py")
    exec(compile(source, str(F / "b201-native-labels-adapter.py"), "exec"))
elif kind == "followup":
    source = (F / "b201_meaning_followup.py").read_text("utf-8")
    for before, after in (
        ("b201-author-draft-curation.json", "b201-author-draft-labels.json"),
        ("len(pairs) == 27", "len(pairs) == 40"),
        ("len(old_targets) == 16", "len(old_targets) == 25"),
        ("5400", "8000"), ("3200", "5000"),
        ("sixteen old guard counterparts", "twenty-five old guard counterparts"),
        ("b201-meaning-followup.json", "b201-meaning-followup-labels.json"),
    ):
        assert before in source, before
        source = source.replace(before, after)
    exec(compile(source, str(F / "b201-meaning-followup-labels-effective.py"), "exec"))
elif kind == "kanji-meaning":
    source = (F / "b190-kanji-meaning-effective.py").read_text("utf-8")
    source = source.replace("b190", "b201").replace("B190", "B201").replace("batch-190", "batch-201")
    source = source.replace('"batch": 190', '"batch": 201')
    source = source.replace("b201-native-QuizBuilder.kt", "b192-native-QuizBuilder.kt")
    source = source.replace("ten new kanji", "five new kanji")
    exec(compile(source, str(F / "b201-kanji-meaning-labels-effective.py"), "exec"))
elif kind == "labels":
    source = (F / "b201_inspect_labels.py").read_text("utf-8")
    source = source.replace("b201-gates-curation", "b201-gates-labels")
    source = source.replace("== declared_count == 903", "== declared_count")
    source = source.replace("b201-inspect-labels-effective.py", "b201-inspect-labels-final-effective.py")
    exec(compile(source, str(F / "b201-labels-final-adapter.py"), "exec"))
elif kind == "unguarded":
    source = (F / "b201_unguarded_meaning.py").read_text("utf-8")
    source = source.replace("b201-author-draft-curation.json", "b201-author-draft-labels.json")
    needle = 'exec(compile(source, str(effective), "exec"))'
    assert source.count(needle) == 1
    source = source.replace(
        needle,
        'source = source.replace("b201-unguarded-meaning.json", "b201-unguarded-meaning-labels.json")\n'
        + needle)
    exec(compile(source, str(F / "b201-unguarded-labels-adapter.py"), "exec"))
elif kind in ("preview", "capture"):
    template = "b191_preview.py" if kind == "preview" else "b191_capture_preview.py"
    source = (F / template).read_text("utf-8")
    source = source.replace("b191", "b201").replace("B191", "B201").replace("batch-191", "batch-201")
    source = source.replace('"b201-preview"', '"b201-preview-labels"')
    if kind == "preview":
        out = F / "b201-preview-labels"
        out.mkdir(exist_ok=False)
        for path in (F / "b201-preview").glob("*.gfm.html"):
            shutil.copyfile(path, out / path.name)
    exec(compile(source, str(F / f"b201-{kind}-labels-effective.py"), "exec"))
elif kind in ("readability", "scroll", "dossier"):
    templates = {
        "readability": ("b197_readability.py", "b197"),
        "scroll": ("b191_scroll_evidence.py", "b191"),
        "dossier": ("b200_render_dossier.py", "b200"),
    }
    template, old = templates[kind]
    source = (F / template).read_text("utf-8").replace(old, "b201")
    source = source.replace('"b201-preview"', '"b201-preview-labels"')
    if kind == "scroll":
        source = source.replace("b201-scroll-review-correction", "b201-scroll-labels")
        source = source.replace("== 25", "== 12").replace('": 25', '": 12')
    if kind == "dossier":
        source = source.replace("b201-render-author-checked", "b201-render-labels")
        source = source.replace("b201-scroll-author-checked", "b201-scroll-labels")
        source = source.replace("b201-render-dossier", "b201-render-dossier-labels")
        source = source.replace("0b9ae15a0c09faaf", "41929426ecf19223")
        source = source.replace("== 38", "== 23").replace("== 20", "== 12")
        source = source.replace('"tableEdgeSheets": 5', '"tableEdgeSheets": 3')
    exec(compile(source, str(F / f"b201-{kind}-labels-effective.py"), "exec"))
else:
    raise ValueError(kind)
