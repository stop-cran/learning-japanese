"""Capture focused public usage sources privately before inspecting their actual entries."""
from pathlib import Path

source = (Path(__file__).parent / "b198_pages.py").read_text("utf-8")
source = source.replace("b198", "b200").replace("B198", "B200")
start, end = source.index("forms = "), source.index("records = []")
source = source[:start] + (
    'forms = ["余韻", "必須", "頑な", "頑固", "頒布", "顧客", "顧みる", "駆る", "駒"]\n'
) + source[end:]
exec(compile(source, "B200 private dictionary usage capture", "exec"))
