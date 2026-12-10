"""Check kana notes: articles/kana-*.md whose front matter maps practice kana to the note.

Format and lookup contract: docs/content-format.md#kana-notes. Selection list: docs/kana-notes.md.
"""
import os
import re
from pathlib import Path

# Mirrors KanaCatalog.kt in stop-cran/kanji-cards-android at 0f1ddcd (46 basic + 25 voiced + 33 combinations per script).
_BASIC = "あいうえお かきくけこ さしすせそ たちつてと なにぬねの はひふへほ まみむめも やゆよ らりるれろ わをん"
_VOICED = "がぎぐげご ざじずぜぞ だぢづでど ばびぶべぼ ぱぴぷぺぽ"
_COMBINATION_HEADS = "きしちにひみりぎじびぴ"
KATAKANA_OFFSET = 0x60


def _katakana(hiragana: str) -> str:
    return "".join(chr(ord(char) + KATAKANA_OFFSET) for char in hiragana)


HIRAGANA_CATALOG = tuple(
    [char for char in (_BASIC + _VOICED) if not char.isspace()]
    + [head + small for head in _COMBINATION_HEADS for small in "ゃゅょ"]
)
KANA_CATALOG = frozenset(HIRAGANA_CATALOG) | frozenset(_katakana(kana) for kana in HIRAGANA_CATALOG)
# Kana outside the practice catalog that may still be mapped. Empty by decision (docs/kana-notes.md): small っ/ッ,
# standalone small kana, ー and ヴ are taught by the writing-system articles, and no app surface shows them a note.
KANA_INFO_ONLY: frozenset[str] = frozenset()

NOTE_SLUG = re.compile(r"kana-[a-z0-9]+(?:-[a-z0-9]+)*")
NOTE_KEYS = {"title", "kana"}
MAX_NOTE_CODE_POINTS = 2000
MAX_NOTE_KANA = 80
# Stricter than other articles: any tag-like '<' is rejected, including inside code and in <https://...> autolinks.
ANY_HTML = re.compile(r"<\s*[/!?A-Za-z]")
IMAGE = re.compile(r"!\[")
REFERENCE = re.compile(r"(?m)^ {0,3}\[[^\]]+\]:|\]\[")
TARGET = re.compile(r"\]\(([^)]*)\)")
# Only the app's simple inline form: an HTTPS URL, a sibling article or a kanji/words/articles page, without a title,
# percent-encoding or whitespace (the app looks the path up literally).
RELATIVE_TARGET = re.compile(r"(?:\.\./(kanji|words|articles)/)?([^/\\\s%\"'#?]+\.md)(#\S*)?")
HEADER_LINE = re.compile(r"\s*(?:#.*|[\"']?[A-Za-z_][A-Za-z0-9_-]*[\"']?\s*:.*)?")


def _header_like_kana(text: str) -> bool:
    """True if the leading `key: value` lines after an opening '---' declare kana (ordinary Markdown after them is ignored)."""
    for line in text.split("\n")[1:]:
        if not HEADER_LINE.fullmatch(line):
            return False
        if re.match(r"\s*[\"']?kana[\"']?\s*:", line):
            return True
    return False


def check_kana_notes(err, notes: list[tuple[Path, dict | None, str]]) -> dict[str, str]:
    """Validate kana-note articles and return the kana -> article slug mapping they declare.

    ``notes`` holds every parsed article as (path, front matter or None, body).
    """
    owners: dict[str, str] = {}
    for path, meta, body in notes:
        if meta is None and body.startswith("---\n") and _header_like_kana(body):
            err(path, "'kana' is declared outside parseable front matter (missing a standalone closing '---')")
            continue
        if not isinstance(meta, dict) or "kana" not in meta:
            continue
        slug = path.stem
        if not NOTE_SLUG.fullmatch(slug):
            err(path, "'kana' mappings are only allowed in articles/kana-<id>.md (lowercase kebab-case)")
            continue
        unknown = sorted(str(key) for key in set(meta) - NOTE_KEYS)
        if unknown:
            err(path, f"kana note front matter allows only 'title' and 'kana', not: {', '.join(unknown)}")
        kana = meta["kana"]
        if not isinstance(kana, list) or not kana or any(not isinstance(item, str) for item in kana):
            err(path, "'kana' must be a nonempty inline list of kana strings")
            continue
        if len(kana) > MAX_NOTE_KANA:
            err(path, f"'kana' lists {len(kana)} entries; a note may map at most {MAX_NOTE_KANA}")
        seen: set[str] = set()
        for item in kana:
            if item in seen:
                err(path, f"'kana' lists '{item}' more than once")
                continue
            seen.add(item)
            if item not in KANA_CATALOG and item not in KANA_INFO_ONLY:
                err(path, f"'{item}' is not a practice-catalog kana or a declared info-only kana")
                continue
            if item in owners:
                err(path, f"'{item}' is already mapped by articles/{owners[item]}.md; a kana has at most one note")
                continue
            owners[item] = slug
        if not body.strip():
            err(path, "kana note body is empty")
        if len(body) > MAX_NOTE_CODE_POINTS:
            err(path, f"kana note body has {len(body)} code points; the limit is {MAX_NOTE_CODE_POINTS}")
        if ANY_HTML.search(body):
            err(path, "raw HTML is not allowed in kana notes")
        if IMAGE.search(body):
            err(path, "images are not allowed in kana notes")
        if REFERENCE.search(body):
            err(path, "reference-style links are not allowed in kana notes; use inline [text](target) links")
        for target in TARGET.findall(body):
            if re.fullmatch(r"https://\S+", target):
                continue
            match = RELATIVE_TARGET.fullmatch(target)
            folder = path.parent.parent / (match.group(1) or "articles") if match else None
            # The app looks pages up by exact name; a case-insensitive file system must not hide a mismatch.
            if not match or not folder.is_dir() or match.group(2) not in os.listdir(folder):
                err(path, "kana note link target must be an existing kanji/, words/ or articles/ page written "
                    f"literally, or an https:// URL without a title: {target}")
    return owners
