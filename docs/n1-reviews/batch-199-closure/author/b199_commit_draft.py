"""Save the exact captured B199 draft locally; never push it here."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b198_commit_draft.py").read_text("utf-8")
for before, after in (
    ("b198", "b199"), ("B198", "B199"), ("batch 198", "batch 199"),
    ("author-round-1", "overlap-corrected"), ("== 54", "== 55"),
    ("thirteen supporting word cards", "fifteen supporting word cards"),
):
    assert before in source, before
    source = source.replace(before, after)
exec(compile(source, str(files / "b199-commit-draft-effective.py"), "exec"))
