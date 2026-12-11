"""Check article app entries: `app_entry: <role>` front matter that names one ordinary article as an app entry point.

Format and lookup contract: docs/content-format.md#article-app-entries. Declaration syntax is checked per file while
parsing (`validate.check_article_app_entry_declaration`); this module checks that a marker sits in parseable front matter
of an ordinary article and that each role has a single claimant.
"""
import re
from pathlib import Path

import yaml

APP_ENTRY_KEY = "app_entry"
# Roles authoring supports. A reader ignores a well-formed role it does not know, so a later role stays compatible with
# older apps; an unsupported value written today is a typo that would silently hide the entry.
APP_ENTRIES = frozenset({"writing-system"})
# The reader's value grammar (ContentParser in stop-cran/kanji-cards-android#194): one bare kebab-case token.
ENTRY_TOKEN = re.compile(r"[a-z0-9-]+")
# The key of a flat `key: value` header line: a bare identifier in any script, or a quoted key that may hold escapes.
HEADER_KEY = re.compile(r"""\s*("(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[^\W\d][\w-]*)\s*:""")
# The marker itself with unbalanced quotes (`"app_entry': x`) is still the marker, mistyped.
LITERAL_ENTRY = re.compile(rf"""\s*["']?{APP_ENTRY_KEY}["']?\s*:""")


def _header_key(line: str) -> str | None:
    """The decoded key of a line shaped like a flat `key: value` header line, else None.

    Only a quoted key is decoded, never the value, so a bad value or a tab after the colon cannot hide the line.
    """
    match = HEADER_KEY.match(line)
    if not match:
        return APP_ENTRY_KEY if LITERAL_ENTRY.match(line) else None
    key = match.group(1)
    if key[0] in "\"'":
        try:
            key = yaml.safe_load(key)
        except (yaml.YAMLError, ValueError, OverflowError):
            return ""  # undecodable (PyYAML raises OverflowError for an escape such as \UFFFFFFFF)
    return key if isinstance(key, str) else ""


def _header_like_entry(text: str) -> bool:
    """True if the leading `key: value` lines after an opening '---' declare an app entry (Markdown after them is ignored)."""
    for line in text.split("\n")[1:]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key = _header_key(line)
        if key is None:
            return False
        if key == APP_ENTRY_KEY:
            return True
    return False


def check_app_entries(err, articles: list[tuple[Path, dict | None, str]]) -> dict[str, str]:
    """Validate app entry markers and return the role -> article slug mapping they declare.

    ``articles`` holds every parsed article as (path, front matter or None, body). No marker is valid: older content,
    forks and editions without the series have no entry, and the app hides it. A second claimant of a role is an error;
    the app would keep the lexically first slug, so claimants are visited in that order.
    """
    owners: dict[str, str] = {}
    for path, meta, body in sorted(articles, key=lambda article: article[0].stem):
        # No closing delimiter at all (as parse() finds it): a reader shows the header lines as body text.
        if meta is None and body.startswith("---\n") and body.find("\n---", 4) < 0 and _header_like_entry(body):
            err(path, f"'{APP_ENTRY_KEY}' is declared outside parseable front matter "
                "(missing a standalone closing '---')")
            continue
        role = meta.get(APP_ENTRY_KEY) if isinstance(meta, dict) else None
        if not isinstance(role, str) or role not in APP_ENTRIES:
            continue  # absent, or reported as malformed or unsupported while parsing
        if "kana" in meta:
            err(path, f"'{APP_ENTRY_KEY}' is not allowed on a kana note; name an ordinary article")
            continue
        if role in owners:
            err(path, f"'{role}' is already claimed by articles/{owners[role]}.md; an app entry has one article")
            continue
        owners[role] = path.stem
    return owners
