"""Use the established off-path renderer for the seven prose corrections."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b197_review_draft_preview.py").read_text("utf-8")
source = source.replace("b197-sakugo", "b197-review-prose")
old = 'paths = ["words/錯誤.md"]'
assert source.count(old) == 1
source = source.replace(old, '''paths = [
    "kanji/采.md", "kanji/鋳.md", "kanji/錠.md", "kanji/錦.md",
    "kanji/錬.md", "kanji/錯.md", "words/精錬.md",
]''')
exec(compile(source, str(files / "b197-review-prose-adapter.py"), "exec"))
