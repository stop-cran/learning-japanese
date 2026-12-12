#!/usr/bin/env python3
"""Validate kanji/, words/, articles/ and strokes/ of this content repo.

Usage: python tools/validate.py
Requires: pip install pyyaml markdown-it-py==4.3.0
Exit code 1 when any error is found.
"""
import functools
import json
import math
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

import yaml

from validate_scenes import IMAGE_PATH, check_scenes
from content_language import HEADINGS, read_language
from validate_app_entries import APP_ENTRIES, APP_ENTRY_KEY, ENTRY_TOKEN, check_app_entries
from validate_kana_notes import check_kana_notes

ROOT = Path(__file__).resolve().parent.parent
# Kotlin Char.isWhitespace includes Unicode separators, but not U+0085 (NEL).
KOTLIN_WHITESPACE = ("\t\n\v\f\r\x1c\x1d\x1e\x1f \u00a0\u1680"
                     "\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a"
                     "\u2028\u2029\u202f\u205f\u3000")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
ATX_MARKER = re.compile(r"^ {0,3}#{1,6}(?=[ \t]|$)", re.M)
SCHEME_URL = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:[^\s()<>\[\]]*")
# Cheap pre-filter: a "](" whose destination reaches a "(" before any ")".
APP_PAREN_HINT = re.compile(r"\]\([^)]*\(")
# Unicode 13 Other_Alphabetic symbols (circled and squared Latin letters): GitHub keeps them in anchors.
ALPHABETIC_SYMBOLS = ((0x24B6, 0x24E9), (0x1F130, 0x1F149), (0x1F150, 0x1F169), (0x1F170, 0x1F189))
# The app's Markdown.kt (kanji-cards-android 2919dd40). Java's \s and . differ from Python's.
JAVA_SPACE = "[ \t\n\x0b\f\r]"
JAVA_DOT = "[^\n\r\x85\u2028\u2029]"
APP_HEADING = re.compile(f"(#{{1,6}}){JAVA_SPACE}+({JAVA_DOT}*?){JAVA_SPACE}*#*{JAVA_SPACE}*")
APP_BULLET = re.compile(f"({JAVA_SPACE}*)[-*+]{JAVA_SPACE}+({JAVA_DOT}*)")
APP_NUMBERED = re.compile(f"({JAVA_SPACE}*)([0-9]+)[.)]{JAVA_SPACE}+({JAVA_DOT}*)")
APP_TABLE_SEP = re.compile(f"{JAVA_SPACE}*\\|?{JAVA_SPACE}*:?-{{2,}}:?{JAVA_SPACE}*"
                           f"(?:\\|{JAVA_SPACE}*:?-{{2,}}:?{JAVA_SPACE}*)*\\|?{JAVA_SPACE}*")
APP_ESCAPABLE = "\\`*_{}[]()#+-.!|>"
APP_MAX_DEPTH = 8
APP_MAX_LABEL = 2_000
KANA = re.compile(r"^[ぁ-ゟァ-ヿー.\-]+$")
RAW_HTML = re.compile(r"<\s*/?\s*(script|iframe|style|object|embed|img|a|div|span|svg)\b", re.I)

KANJI_REQUIRED = ["kanji", "title", "jlpt", "tags", "strokes", "radical", "radicalNumber", "onyomi", "kunyomi"]
WORD_REQUIRED = ["word", "reading", "title", "type", "kanji", "tags"]
WORD_TYPES = {"kango", "wago", "jukujikun", "gairaigo"}
KANJI_LISTS = ("tags", "onyomi", "kunyomi", "distractors", "quizOnyomi", "quizKunyomi", "quiz_exclusions")
WORD_LISTS = ("kanji", "tags", "quiz_exclusions", "quiz_distractors", "typing_alternatives")
MAX_QUIZ_DISTRACTORS = 3
MAX_TYPING_HINT_CODE_POINTS = 32
TYPING_HINT_FORBIDDEN = set("[]{}'\"#:&*!|>%@`\\")
# FrontMatter.parseStringList rejects these even when PyYAML reads them as strings.
ANDROID_NON_STRING_SCALAR = re.compile(
    r"~|null|true|false|yes|no|on|off|"
    r"[-+]?(?:[0-9][0-9_]*(?:\.[0-9_]*)?|\.[0-9_]+)(?:e[-+]?[0-9]+)?|"
    r"[-+]?0(?:x[0-9a-f_]+|o[0-7_]+|b[01_]+)|[-+]?\.(?:inf|nan)|"
    r"[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}(?:[Tt ].*)?",
    re.IGNORECASE | re.ASCII,
)
MAX_IMAGE_BYTES = 100 * 1024
MAX_IMAGES_TOTAL_BYTES = 25 * 1024 * 1024
KANJI_INTS = ("jlpt", "strokes", "radicalNumber")
KANJI_SECTIONS = ["Meaning and origin", "Readings", "Common words", "Notes"]
KANJI_COMBINE_SECTION = "How the kanji combine"
WORD_SECTIONS = ["Meaning", KANJI_COMBINE_SECTION, "Synonyms and antonyms", "Distinctive meaning"]
# Generated from Java 17 Character.isIdeographic(int), Unicode 13.0, as used by the app.
IDEOGRAPHIC_RANGES = (
    (0x3006, 0x3007),
    (0x3021, 0x3029),
    (0x3038, 0x303A),
    (0x3400, 0x4DBF),
    (0x4E00, 0x9FFC),
    (0xF900, 0xFA6D),
    (0xFA70, 0xFAD9),
    (0x16FE4, 0x16FE4),
    (0x17000, 0x187F7),
    (0x18800, 0x18CD5),
    (0x18D00, 0x18D08),
    (0x1B170, 0x1B2FB),
    (0x20000, 0x2A6DD),
    (0x2A700, 0x2B734),
    (0x2B740, 0x2B81D),
    (0x2B820, 0x2CEA1),
    (0x2CEB0, 0x2EBE0),
    (0x2F800, 0x2FA1D),
    (0x30000, 0x3134A),
)

errors: list[str] = []


def err(path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT).as_posix()}: {message}")


def parse(path: Path):
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        err(path, f"not valid UTF-8: {exc}")
        return None, ""
    text = text.removeprefix("\ufeff").replace("\r\n", "\n")
    end = text.find("\n---", 4) if text.startswith("---\n") else -1
    if end < 0:
        return None, text
    header = text[4:end]
    yaml_header = header
    after_marker = text.find("\n", end + 1)
    body = text[after_marker + 1:].lstrip("\n") if after_marker >= 0 else ""
    fields = parse_android_header(header)
    if path.parent.name == "kanji":
        for key in ("quizOnyomi", "quizKunyomi"):
            check_word_list_declaration(path, header, key)
        check_kanji_quiz_exclusions_declaration(path, header)
    if path.parent.name == "words":
        suffix = text[end + 4:after_marker] if after_marker >= 0 else text[end + 4:]
        if suffix.strip(KOTLIN_WHITESPACE) and (
                suffix[0] not in KOTLIN_WHITESPACE
                or not suffix.lstrip(KOTLIN_WHITESPACE).startswith("#")):
            err(path, "word front matter must end with a standalone '---' delimiter")
        check_word_header_keys(path, header)
        check_word_jlpt_declaration(path, header)
        check_word_quiz_exclusions_declaration(path, header)
        check_word_list_declaration(path, header, "quiz_distractors")
        check_word_list_declaration(path, header, "typing_alternatives")
        typing_hint = check_word_typing_hint_declaration(path, header)
        if typing_hint is not None:
            # Android retains this field as raw text, not a YAML boolean, number or date.
            yaml_header = "\n".join(
                "typing_hint: " + json.dumps(typing_hint, ensure_ascii=False)
                if line.partition(":")[0].rstrip(KOTLIN_WHITESPACE) == "typing_hint" else line
                for line in header.split("\n"))
    article = path.parent.name == "articles"
    if article and fields is not None:
        suffix = text[end + 4:after_marker] if after_marker >= 0 else text[end + 4:]
        check_article_kana_declaration(path, header, suffix)
        check_article_app_entry_declaration(path, header, suffix)
    if article:
        current = current_reader_end(text)
        for key, label in (("kana", "kana note"), (APP_ENTRY_KEY, "app entry")):
            if current != end and (word_declarations(header, key)
                                   or (current >= 0 and word_declarations(text[4:current], key))):
                err(path, f"{label} front matter must end with a standalone '---' line")
    try:
        if article and fields is None and not has_yaml_mapping_root(header):
            return None, text
        meta = yaml.safe_load(yaml_header)
    except RecursionError:
        err(path, "front matter YAML nesting is too deep")
        return None, text
    except (yaml.YAMLError, ValueError) as exc:
        err(path, f"invalid front matter YAML: {exc}")
        return None, text
    if article and meta is None and fields == {}:
        meta = {}
    if not isinstance(meta, dict):
        err(path, "front matter must be a mapping of field names to values")
        return None, body
    check_android_front_matter(path, fields, meta)
    if path.parent.name in ("kanji", "words") and APP_ENTRY_KEY in meta:
        err(path, f"'{APP_ENTRY_KEY}' is only allowed in an ordinary articles/<slug>.md")
    return meta, text if article and fields is None else body


def has_yaml_mapping_root(header: str) -> bool:
    """Distinguish intended article metadata from ordinary Markdown after a thematic break."""
    try:
        for event in yaml.parse(header):
            if isinstance(event, (yaml.MappingStartEvent, yaml.SequenceStartEvent,
                                  yaml.ScalarEvent, yaml.AliasEvent)):
                return isinstance(event, yaml.MappingStartEvent)
    except yaml.YAMLError:
        return False
    return False


def parse_android_header(header: str) -> dict[str, str | list[str]] | None:
    """Mirror FrontMatter.kt at kanji-cards-android 8c130a25, including its whitespace."""
    def unquote(value: str) -> str:
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            return value[1:-1]
        return value

    fields: dict[str, str | list[str]] = {}
    for line in header.split("\n"):
        if not line.strip(KOTLIN_WHITESPACE) or line.lstrip(KOTLIN_WHITESPACE).startswith("#"):
            continue
        key, colon, raw = line.partition(":")
        if not colon or not key:
            return None
        raw = raw.strip(KOTLIN_WHITESPACE)
        if raw.startswith("[") and raw.endswith("]"):
            inner = raw[1:-1]
            value = ([unquote(item.strip(KOTLIN_WHITESPACE)) for item in inner.split(",")]
                     if inner.strip(KOTLIN_WHITESPACE) else [])
        else:
            value = unquote(raw)
        fields[key.strip(KOTLIN_WHITESPACE)] = value
    return fields


def check_word_header_keys(path: Path, header: str) -> None:
    # Validate raw keys before YAML can decode aliases or collapse duplicate names.
    for line in header.split("\n"):
        if not line.strip(KOTLIN_WHITESPACE) or line.lstrip(KOTLIN_WHITESPACE).startswith("#"):
            continue
        key, colon, _ = line.partition(":")
        if colon and (line[0] in KOTLIN_WHITESPACE
                      or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", key.strip(KOTLIN_WHITESPACE))):
            err(path, "word front matter keys must be unquoted, unindented plain identifiers")


def word_declarations(header: str, name: str) -> list[tuple[str, str, bool]]:
    declarations = []
    for line in header.split("\n"):
        if not line.strip(KOTLIN_WHITESPACE) or line.lstrip(KOTLIN_WHITESPACE).startswith("#"):
            continue
        key, colon, raw = line.partition(":")
        key = key.strip(KOTLIN_WHITESPACE)
        if colon and key.strip("'\"") == name:
            declarations.append((key, raw.strip(KOTLIN_WHITESPACE), line[0] in KOTLIN_WHITESPACE))
    return declarations


def check_word_jlpt_declaration(path: Path, header: str) -> None:
    # Last-value-wins parsing can hide duplicate or indented declarations.
    declarations = word_declarations(header, "jlpt")
    if declarations and (len(declarations) != 1 or declarations[0][0] != "jlpt"
                         or declarations[0][2] or not re.fullmatch("[1-5]", declarations[0][1])):
        err(path, "'jlpt' must be a single top-level unquoted integer from 1 to 5")


def valid_word_typing_hint(hint: object) -> bool:
    return (isinstance(hint, str) and 1 <= len(hint) <= MAX_TYPING_HINT_CODE_POINTS
            and not any(unicodedata.category(char) == "Cc" or char in TYPING_HINT_FORBIDDEN
                        for char in hint)
            and hint not in {"~", "null", "Null", "NULL"} and not hint.startswith(("- ", "? ")))


def check_word_typing_hint_declaration(path: Path, header: str) -> str | None:
    declarations = word_declarations(header, "typing_hint")
    if not declarations:
        return None
    if len(declarations) != 1 or declarations[0][0] != "typing_hint" or declarations[0][2]:
        err(path, "'typing_hint' must be a single top-level unquoted key")
        return None
    hint = declarations[0][1]
    if not valid_word_typing_hint(hint):
        err(path, "'typing_hint' must be 1-32 code points of plain, unquoted single-line text "
            "without YAML syntax, null literals or control characters")
        return None
    return hint


def valid_word_string_list(raw: str) -> bool:
    """Check native string syntax within the repository's comma-free-item subset."""
    if not raw.startswith("[") or not raw.endswith("]"):
        return False
    inner = raw[1:-1]
    if not inner.strip(KOTLIN_WHITESPACE):
        return True
    for token in inner.split(","):
        item = token.strip(KOTLIN_WHITESPACE)
        if len(item) >= 2 and item[0] == item[-1] and item[0] in "'\"":
            value = item[1:-1]
            if item[0] in value or "\\" in value:
                return False
        elif (not item or any(char in "[]{}'\",:&*!#?|>@`\\" for char in item)
              or ANDROID_NON_STRING_SCALAR.fullmatch(item)):
            return False
    return True


def check_word_list_declaration(path: Path, header: str, name: str) -> None:
    declarations = word_declarations(header, name)
    if declarations and (len(declarations) != 1 or declarations[0][0] != name
                         or declarations[0][2] or not valid_word_string_list(declarations[0][1])):
        err(path, f"'{name}' must be a single top-level unquoted key with an inline list "
            "of native-compatible strings")


def check_word_quiz_exclusions_declaration(path: Path, header: str) -> None:
    check_word_list_declaration(path, header, "quiz_exclusions")


def check_kanji_quiz_exclusions_declaration(path: Path, header: str) -> None:
    check_word_list_declaration(path, header, "quiz_exclusions")
    # YAML decoding can conceal a quoted, escaped, tagged or anchored duplicate key.
    try:
        root = yaml.compose(header)
    except (yaml.YAMLError, ValueError, RecursionError):
        return  # The normal front-matter parse reports malformed YAML.
    if not isinstance(root, yaml.MappingNode):
        return
    decoded = [key for key, _ in root.value
               if isinstance(key, yaml.ScalarNode) and key.value == "quiz_exclusions"]
    raw = word_declarations(header, "quiz_exclusions")
    if len(decoded) != len(raw):
        err(path, "'quiz_exclusions' must be a single top-level unquoted key with an inline list")


def current_reader_end(text: str) -> int:
    """Header end as found by the current FrontMatter.kt, which skips '---' lines followed by text."""
    end = text.find("\n---", 3)
    while end >= 0:
        line_end = text.find("\n", end + 1)
        if not text[end + 4:line_end if line_end >= 0 else len(text)].strip(KOTLIN_WHITESPACE):
            break
        end = text.find("\n---", end + 1)
    return end


def check_article_kana_declaration(path: Path, header: str, suffix: str) -> None:
    """A kana-note mapping must read identically in YAML, the first app reader and the current one."""
    declared = word_declarations(header, "kana")
    try:
        root = yaml.compose(header)
    except (yaml.YAMLError, ValueError, RecursionError):
        root = None  # The normal front-matter parse reports malformed YAML.
    decoded = ([key for key, _ in root.value if isinstance(key, yaml.ScalarNode) and key.value == "kana"]
               if isinstance(root, yaml.MappingNode) else [])
    if not declared and not decoded:
        return
    # Current FrontMatter.kt skips a '---' line with trailing text and keeps searching; the first reader stopped there.
    if suffix.strip(KOTLIN_WHITESPACE):
        err(path, "kana note front matter must end with a standalone '---' line")
    check_word_list_declaration(path, header, "kana")
    if isinstance(root, yaml.MappingNode) and len(decoded) != len(declared):
        err(path, "'kana' must be a single top-level unquoted key with an inline list")


def check_article_app_entry_declaration(path: Path, header: str, suffix: str) -> None:
    """An app entry marker must read identically in YAML, the first app reader and the current one, with a supported role."""
    declared = word_declarations(header, APP_ENTRY_KEY)
    try:
        root = yaml.compose(header)
    except (yaml.YAMLError, ValueError, RecursionError):
        root = None  # The normal front-matter parse reports malformed YAML.
    decoded = ([key for key, _ in root.value if isinstance(key, yaml.ScalarNode) and key.value == APP_ENTRY_KEY]
               if isinstance(root, yaml.MappingNode) else [])
    if not declared and not decoded:
        return
    # Current FrontMatter.kt skips a '---' line with trailing text and keeps searching; the first reader stopped there.
    if suffix.strip(KOTLIN_WHITESPACE):
        err(path, "app entry front matter must end with a standalone '---' line")
    if (len(declared) != 1 or declared[0][0] != APP_ENTRY_KEY or declared[0][2]
            or (isinstance(root, yaml.MappingNode) and len(decoded) != len(declared))):
        err(path, f"'{APP_ENTRY_KEY}' must be a single top-level unquoted key")
        return
    role = declared[0][1]
    if not ENTRY_TOKEN.fullmatch(role):
        err(path, f"'{APP_ENTRY_KEY}' must be one bare lowercase kebab-case value "
            "without quotes, brackets, comments or spaces")
    elif role not in APP_ENTRIES:
        err(path, f"'{APP_ENTRY_KEY}: {role}' is not a supported app entry "
            f"(supported: {', '.join(sorted(APP_ENTRIES))})")


def check_android_front_matter(path: Path, fields: dict | None, meta: dict) -> None:
    if fields is None:
        err(path, "Android front matter requires 'key: value' on each non-comment header line")
        return
    if path.parent.name == "kanji":
        known = KANJI_REQUIRED + ["phonetic", "distractors", "quizOnyomi", "quizKunyomi", "quiz_exclusions"]
    elif path.parent.name == "words":
        known = WORD_REQUIRED + ["jlpt", "quiz_exclusions", "quiz_distractors", "image", "image_scene",
                                 "typing_hint", "typing_alternatives"]
    else:
        known = ["title", "kana", APP_ENTRY_KEY]
    for key in known:
        if key not in meta and key not in fields:
            continue
        yaml_value = meta.get(key)
        expected = yaml_value if isinstance(yaml_value, list) else str(yaml_value)
        if key not in meta or key not in fields or fields[key] != expected:
            err(path, f"'{key}' is interpreted differently by YAML and Android; "
                "use flat scalars or inline lists without YAML escapes, inline comments, "
                "or commas inside list values")


def check_metadata(path: Path, meta: dict, required: list[str],
                   lists: tuple[str, ...], integers: tuple[str, ...] = (),
                   optional: tuple[str, ...] = ()) -> bool:
    if not isinstance(meta, dict):
        err(path, "front matter must be a mapping of field names to values")
        return False
    before = len(errors)
    for key in required:
        if key not in meta:
            err(path, f"missing field '{key}'")
    for key in dict.fromkeys([*required, *lists, *optional]):
        if key not in meta:
            continue
        value = meta[key]
        if key in lists:
            if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
                err(path, f"'{key}' must be a list of strings")
        elif key in integers:
            if type(value) is not int:
                err(path, f"'{key}' must be a YAML integer (not a boolean or quoted string)")
        elif not isinstance(value, str) or not value.strip():
            err(path, f"'{key}' must be a nonempty string")
    return len(errors) == before


def has_ideographic(text: str) -> bool:
    return any(start <= ord(char) <= end for char in text for start, end in IDEOGRAPHIC_RANGES)


def check_body(path: Path, meta: dict, body: str) -> None:
    visible = []
    fence = ""
    for number, line in enumerate(body.splitlines()):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + r"{" + str(len(fence)) + r",}\s*", line):
                fence = ""
            continue
        if marker:
            fence = marker.group(1)
            continue
        visible.append((number, line))
    headings = []
    for number, line in visible:
        match = re.match(r"^ {0,3}(#{1,6})[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$", line)
        if match:
            headings.append((number, len(match.group(1)), match.group(2)))
    language = read_language(ROOT)["baseLanguage"]
    localized = HEADINGS[language]
    sections = localized["kanji"] if path.parent.name == "kanji" else localized["words"]
    combine_section = localized["words"][1]
    if path.parent.name == "words" and meta.get("kanji") == []:
        # Kana-only words have no kanji to decompose, so this section may be omitted.
        kana_only = [s for s in sections if s != combine_section]
        actual = [title for _, level, title in headings if level == 2 and title in sections]
        if actual not in (sections, kana_only):
            err(path, "body must contain these ## sections once each, in order: " + "; ".join(kana_only)
                + f' ("{combine_section}" is optional for kana-only words, after {localized["words"][0]})')
        sections = actual
    actual = [title for _, level, title in headings if level == 2 and title in sections]
    if actual != sections:
        err(path, "body must contain these ## sections once each, in order: " + "; ".join(sections))
    if path.parent.name == "words":
        word = meta.get("word")
        if isinstance(word, str) and word and word == meta.get("reading") and not has_ideographic(word):
            repeated = re.compile(re.escape(word) + r"[ \t]+\(" + re.escape(word) + r"\)(?:[ \t]|$)")
            if any(level == 1 and repeated.match(title) for _, level, title in headings):
                err(path, f"H1 repeats the identical reading; use '# {word} \u2014 ...' and keep 'reading' metadata")
    if path.parent.name != "kanji":
        return
    if isinstance(meta.get("kanji"), str) and isinstance(meta.get("title"), str):
        title = f"{meta['kanji']} \u2014 {meta['title']}"
        if (not headings or headings[0][1:] != (1, title)
                or sum(level == 1 for _, level, _ in headings) != 1):
            err(path, f"body must start with a single H1 matching metadata: # {title}")
    start = headings[0][0] if headings else -1
    end = next((number for number, level, _ in headings if level == 2), len(body.splitlines()))
    labels = localized["facts"]
    if not any(all(re.search(label, line.replace("**", ""), re.I) for label in labels)
               for number, line in visible if start < number < end):
        err(path, "kanji body needs a facts line (Strokes, Key (radical), JLPT; Phonetic only when known) "
            "between the H1 and the first ## section")
    for number, line in visible:
        if start < number < end and re.search(r"\bPhonetic:\**\s*(none|none established|none given|not identified here)\s*(·|$)", line, re.I):
            err(path, "omit the Phonetic item from the facts line when no phonetic component is known")
    # Ratchet: N3 cards still have unexplained kunyomi; extend this to them once they are fixed.
    if meta.get("jlpt") in (4, 5) and isinstance(meta.get("kunyomi"), list):
        text = body.replace(".", "")
        for reading in meta["kunyomi"]:
            okurigana = reading.partition(".")[2]
            if reading.replace(".", "").replace("-", "") not in text and not (
                    okurigana and meta["kanji"] + okurigana in text):
                err(path, f"kunyomi '{reading}' is not explained in the body (add a row to ## Readings)")
    reading_start = next((number for number, level, title in headings
                          if level == 2 and title == localized["kanji"][1]), -1)
    reading_end = next((number for number, level, _ in headings if number > reading_start and level <= 2), len(body.splitlines()))
    rows = [line.strip().strip("|").split("|") for number, line in visible
            if reading_start < number < reading_end and line.strip().startswith("|")]
    for key in ("quizOnyomi", "quizKunyomi"):
        readings = meta.get(key)
        if not isinstance(readings, list):
            continue
        for reading in readings:
            if not isinstance(reading, str):
                continue
            examples = [row for row in rows if row[0].strip(" *`") == reading]
            linked = []
            for row in examples:
                for target in LINK.findall("|".join(row[2:])):
                    if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                        continue
                    file_part = unquote(target.split("#", 1)[0])
                    candidate = (path.parent / file_part).resolve()
                    if candidate.parent == (ROOT / "words").resolve() and candidate.suffix == ".md" and candidate.is_file():
                        linked.append(candidate)
            if not linked:
                err(path, f"{key} '{reading}' needs its own ## Readings table row linking a word example")


def check_links(path: Path, body: str) -> None:
    imported_dirs = {(ROOT / folder).resolve() for folder in ("kanji", "words", "articles")}
    if RAW_HTML.search(body):
        err(path, "raw HTML is not allowed")
    for target in LINK.findall(body):
        if re.match(r"https://", target) or target.startswith("#"):
            continue
        if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
            err(path, f"unsupported link scheme: {target}")
            continue
        problem = relative_link_problem(path, target, unquote(target.split("#", 1)[0]), imported_dirs)
        if problem:
            err(path, problem)
    if APP_PAREN_HINT.search(body):
        for target in app_link_targets(body):
            if "(" in target:
                err(path, f"link target contains '(': the app ends a link at the first ')', "
                    f"so percent-encode parentheses as %28 and %29: {target}")
    check_link_fragments(path, body, imported_dirs)


def relative_link_problem(path: Path, target: str, file_part: str, imported_dirs: set[Path]) -> str | None:
    if not file_part.endswith(".md"):
        return f"link must target a .md file: {target}"
    target_path = (path.parent / file_part).resolve()
    if path.parent.resolve() in imported_dirs and target_path.parent not in imported_dirs:
        return (f"relative link targets non-imported content: {target}; "
                "use a kanji/, words/, or articles/ page, or an HTTPS source")
    if not target_path.is_file():
        return f"broken link: {target}"
    return None


def kotlin_trim(text: str) -> str:
    return text.strip(KOTLIN_WHITESPACE)


def app_link_targets(text: str) -> list[str]:
    """Link destinations as the app's Markdown.kt reads them: outside its ``` fences and code spans, cut at the first ')'."""
    targets: list[str] = []
    app_blocks(text.split("\n"), 0, targets)
    return targets


def app_rule(trimmed: str) -> bool:
    return len(trimmed) >= 3 and set(trimmed) == {"-"}


def app_continues_item(line: str) -> bool:
    trimmed = kotlin_trim(line)
    return bool(trimmed) and not (APP_BULLET.fullmatch(line) or APP_NUMBERED.fullmatch(line)
                                  or trimmed.startswith(("|", ">", "```")) or APP_HEADING.fullmatch(trimmed)
                                  or app_rule(trimmed))


def app_cells(row: str) -> list[str]:
    cells, current, index = [], [], 0
    text = kotlin_trim(row).removeprefix("|").removesuffix("|")
    while index < len(text):
        if text.startswith("\\|", index):
            current.append("|")
            index += 2
            continue
        if text[index] == "|":
            cells.append(kotlin_trim("".join(current)))
            current = []
        else:
            current.append(text[index])
        index += 1
    return cells + [kotlin_trim("".join(current))]


def app_blocks(lines: list[str], depth: int, targets: list[str]) -> None:
    paragraph: list[str] = []

    def flush() -> None:
        if paragraph:
            app_inline(" ".join(kotlin_trim(line) for line in paragraph), 0, targets)
        paragraph.clear()

    index = 0
    while index < len(lines):
        line = lines[index]
        trimmed = kotlin_trim(line)
        heading = APP_HEADING.fullmatch(trimmed)
        bullet, numbered = APP_BULLET.fullmatch(line), APP_NUMBERED.fullmatch(line)
        item = bullet.group(2) if bullet else numbered.group(3) if numbered else None
        if not trimmed:
            flush()
            index += 1
        elif trimmed.startswith("```"):
            flush()
            index += 1
            while index < len(lines) and not kotlin_trim(lines[index]).startswith("```"):
                index += 1
            index += 1
        elif app_rule(trimmed):
            flush()
            index += 1
        elif heading:
            flush()
            app_inline(heading.group(2), 0, targets)
            index += 1
        elif trimmed.startswith(">") and depth < APP_MAX_DEPTH:
            flush()
            inner = []
            while index < len(lines) and kotlin_trim(lines[index]).startswith(">"):
                inner.append(kotlin_trim(lines[index]).removeprefix(">").removeprefix(" "))
                index += 1
            app_blocks(inner, depth + 1, targets)
        elif trimmed.startswith("|") and index + 1 < len(lines) and APP_TABLE_SEP.fullmatch(lines[index + 1]):
            flush()
            cells = app_cells(trimmed)
            index += 2
            while index < len(lines) and kotlin_trim(lines[index]).startswith("|"):
                cells += app_cells(lines[index])
                index += 1
            for cell in cells:
                app_inline(cell, 0, targets)
        elif item is not None:
            flush()
            parts = [item]
            index += 1
            while index < len(lines) and app_continues_item(lines[index]):
                parts.append(kotlin_trim(lines[index]))
                index += 1
            app_inline(" ".join(parts), 0, targets)
        else:
            paragraph.append(line)
            index += 1
    flush()


def app_closing_bracket(text: str, start: int) -> int:
    depth = 0
    for index in range(start, min(len(text), start + APP_MAX_LABEL)):
        if text[index] == "[":
            depth += 1
        elif text[index] == "]":
            depth -= 1
            if depth == 0:
                return index
    return -1


def app_inline(text: str, depth: int, targets: list[str]) -> None:
    index = 0
    while index < len(text):
        char = text[index]
        if char == "\\" and index + 1 < len(text) and text[index + 1] in APP_ESCAPABLE:
            index += 2
        elif depth < APP_MAX_DEPTH and text.startswith("**", index):
            end = text.find("**", index + 2)
            if end > index + 2:
                app_inline(text[index + 2:end], depth + 1, targets)
                index = end + 2
            else:
                index += 1
        elif (depth < APP_MAX_DEPTH and char == "*" and index + 1 < len(text)
              and text[index + 1] not in KOTLIN_WHITESPACE):
            end = index + 1
            while end < len(text) and not (text[end] == "*" and text[end - 1] not in KOTLIN_WHITESPACE
                                           and not text.startswith("**", end)):
                end += 1
            if end < len(text):
                app_inline(text[index + 1:end], depth + 1, targets)
                index = end + 1
            else:
                index += 1
        elif char == "`":
            end = text.find("`", index + 1)
            index = end + 1 if end > index else index + 1
        elif depth < APP_MAX_DEPTH and char == "[":
            close = app_closing_bracket(text, index)
            end = (text.find(")", close + 2)
                   if close > 0 and close + 1 < len(text) and text[close + 1] == "(" else -1)
            if end > 0:
                targets.append(text[close + 2:end])
                app_inline(text[index + 1:close], depth + 1, targets)
                index = end + 1
            else:
                index += 1
        else:
            index += 1


@functools.cache
def github_markdown():
    from markdown_it import MarkdownIt
    return MarkdownIt("commonmark", {"html": True}).enable("table")


def slug_keeps(char: str) -> bool:
    category = unicodedata.category(char)
    return (char in " -" or category[0] in "LM" or category in ("Nd", "Nl", "Pc")
            or any(start <= ord(char) <= end for start, end in ALPHABETIC_SYMBOLS))


def github_slug(text: str) -> str:
    """github-slugger's rule, as GitHub derives heading anchors: lower-case, then keep only letters,
    marks, decimal and letter numbers, connector punctuation, '-' and spaces; spaces become '-'."""
    return "".join(filter(slug_keeps, text.lower())).replace(" ", "-")


@functools.lru_cache(maxsize=None)
def heading_anchors(body: str) -> frozenset[str]:
    """GitHub's anchors for every heading (ATX or Setext, at any nesting), with -1, -2, … for repeats."""
    tokens = github_markdown().parse(body)
    anchors: set[str] = set()
    occurrences: dict[str, int] = {}
    for index, token in enumerate(tokens):
        if token.type != "heading_open":
            continue
        text = "".join(child.content if child.type in ("text", "code_inline")
                       else "\n" if child.type in ("softbreak", "hardbreak") else ""
                       for child in tokens[index + 1].children or ())
        base = anchor = github_slug(text)
        while anchor in occurrences:
            occurrences[base] += 1
            anchor = f"{base}-{occurrences[base]}"
        occurrences[anchor] = 0
        anchors.add(anchor)
    return frozenset(anchors)


def github_link_targets(body: str) -> list[str]:
    """Destinations of the links GitHub renders: not inside code, escaped brackets or image text."""
    return [child.attrGet("href") for token in github_markdown().parse(body) if token.type == "inline"
            for child in token.children or () if child.type == "link_open"]


def rendered_body(path: Path) -> str:
    """The Markdown that parse() passes on for path, without reporting its errors again."""
    count = len(errors)
    _, body = parse(path)
    del errors[count:]
    return body


def check_link_fragments(path: Path, body: str, imported_dirs: set[Path]) -> None:
    """A relative or same-page #fragment in a link GitHub renders must name a heading anchor of its target.

    Raw HTML is not allowed, so headings are the only anchors. The app drops fragments, so this proves the anchor
    exists for GitHub readers; it does not render anything or show that any reader scrolls there."""
    # Skip pages without a '#' that could start a relative fragment: one that is not an ATX heading marker or part
    # of a URL with a scheme. Escapes (\#) and references (&#35;) keep their '#'; &num; is the one that does not.
    if "&num;" not in body and "#" not in SCHEME_URL.sub("", ATX_MARKER.sub("", body)):
        return
    checked = {unquote(target) for target in LINK.findall(body)}
    for href in github_link_targets(body):
        file_part, _, fragment = href.partition("#")
        if not fragment or re.match(r"[a-z][a-z0-9+.-]*:", href, re.I):
            continue
        target = unquote(href)
        if file_part:
            file_part = unquote(file_part)
            problem = relative_link_problem(path, target, file_part, imported_dirs)
            if problem:
                # The LINK loop above reports the forms it reads; report the rest (nested labels, references).
                if target not in checked:
                    err(path, problem)
                continue
            anchors = heading_anchors(rendered_body((path.parent / file_part).resolve()))
        else:
            anchors = heading_anchors(body)
        if unquote(fragment) not in anchors:
            err(path, f"link fragment matches no heading in its target: {target}")


def is_int32(value) -> bool:
    return type(value) is int and -(2**31) <= value < 2**31


def is_finite_number(value) -> bool:
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def check_strokes(path: Path) -> int | None:
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        err(path, f"not valid UTF-8: {exc}")
        return None
    try:
        data = json.loads(text)
    except RecursionError:
        err(path, "strokes JSON nesting is too deep")
        return None
    except ValueError as exc:
        err(path, f"invalid strokes JSON: {exc}")
        return None
    if not isinstance(data, dict):
        err(path, "strokes JSON must be an object")
        return None
    if type(data.get("schemaVersion")) is not int or data["schemaVersion"] != 1:
        err(path, "'schemaVersion' must be the integer 1")
    if data.get("kanji") != path.stem:
        err(path, f"'kanji' must match the strokes file name '{path.stem}'")
    view_box = data.get("viewBox")
    if not isinstance(view_box, list) or not all(is_finite_number(value) for value in view_box):
        err(path, "'viewBox' must be a list of finite numbers")
    count = data.get("strokeCount")
    if not is_int32(count):
        err(path, "'strokeCount' must be a 32-bit integer (not a boolean)")
        count = None
    strokes = data.get("strokes")
    if not isinstance(strokes, list):
        err(path, "'strokes' must be a list")
        return count
    if count is not None and len(strokes) != count:
        err(path, "'strokeCount' does not match the number of strokes")
    variants = data.get("orderVariants", [])
    if not isinstance(variants, list):
        err(path, "'orderVariants' must be a list of stroke-order lists")
    else:
        want = list(range(1, len(strokes) + 1))
        for index, order in enumerate(variants):
            if (not isinstance(order, list) or len(order) != len(want)
                    or not all(is_int32(value) for value in order)
                    or sorted(order) != want or order == want):
                err(path, f"orderVariants[{index}] must be a different permutation of 1..{len(strokes)}")
    for index, stroke in enumerate(strokes):
        if not isinstance(stroke, dict):
            err(path, f"strokes[{index}] must be an object")
            continue
        if not is_int32(stroke.get("id")):
            err(path, f"strokes[{index}].id must be a 32-bit integer (not a boolean)")
        if "type" in stroke and not isinstance(stroke["type"], str):
            err(path, f"strokes[{index}].type must be a string when supplied")
        points = stroke.get("points")
        if (not isinstance(points, list) or len(points) < 2
                or any(not isinstance(point, list) or len(point) != 2
                       or not all(is_finite_number(value) for value in point) for point in points)):
            err(path, f"strokes[{index}].points must contain at least 2 finite 2D points")
    return count


def check_kanji(path: Path, meta: dict, titles: dict,
                stroke_counts: dict[str, int | None] | None = None) -> None:
    if not check_metadata(path, meta, KANJI_REQUIRED, KANJI_LISTS, KANJI_INTS, ("phonetic",)):
        return
    if meta["kanji"] != path.stem or len(meta["kanji"]) != 1:
        err(path, "'kanji' must be a single character equal to the file name")
    if meta["jlpt"] not in (1, 2, 3, 4, 5):
        err(path, "'jlpt' must be 1-5")
    expected_tag = f"jlpt-n{meta['jlpt']}"
    if {tag for tag in meta["tags"] if tag.startswith("jlpt-n")} != {expected_tag}:
        err(path, f"'tags' must include '{expected_tag}' and no conflicting JLPT tag")
    if not 1 <= meta["radicalNumber"] <= 214:
        err(path, "'radicalNumber' must be 1-214")
    if meta["strokes"] < 1:
        err(path, "'strokes' must be a positive integer")
    for key in ("onyomi", "kunyomi"):
        for reading in meta[key]:
            if not KANA.match(reading):
                err(path, f"{key} entry is not kana: {reading}")
    for key, full in (("quizOnyomi", "onyomi"), ("quizKunyomi", "kunyomi")):
        if key not in meta:
            continue
        selected = meta[key]
        if len(selected) != len(set(selected)) or any(
                reading not in meta[full] or not KANA.fullmatch(reading)
                or not reading.replace(".", "").replace("-", "") for reading in selected):
            err(path, f"'{key}' must contain distinct nonempty kana readings from '{full}'")
    title = meta["title"].strip().lower()
    if title in titles:
        err(path, f"duplicate title '{meta['title']}' (also {titles[title]})")
    titles[title] = path.name
    strokes_path = ROOT / "strokes" / f"{path.stem}.json"
    if not strokes_path.is_file():
        err(path, "missing strokes file (run tools/generate_strokes.py)")
    else:
        count = check_strokes(strokes_path) if stroke_counts is None else stroke_counts.get(path.stem)
        if count is not None and count != meta["strokes"]:
            err(path, f"strokes count {meta['strokes']} does not match {strokes_path.name}")
    choices = meta.get("distractors", [])
    if len(choices) != len(set(choices)):
        err(path, "'distractors' must not contain repeated entries")
    distractors = set()
    for other in choices:
        if len(other) != 1:
            err(path, f"distractor '{other}' must be a single kanji character")
        elif other == meta["kanji"]:
            err(path, "'distractors' must not include the card itself")
        elif not (ROOT / "kanji" / f"{other}.md").is_file():
            err(path, f"distractor '{other}' has no card")
        else:
            distractors.add(other)
    if len(distractors) < 2:
        err(path, "'distractors' must include at least 2 distinct existing nonself kanji")
    exclusions = meta.get("quiz_exclusions", [])
    if len(exclusions) != len(set(exclusions)):
        err(path, "'quiz_exclusions' must not contain repeated entries")
    known_kanji = {other.stem for other in (ROOT / "kanji").glob("*.md")} if exclusions else set()
    for other in exclusions:
        if (len(other) != 1 or other in "/\\" or other.isspace()
                or ord(other) < 32 or 127 <= ord(other) <= 159
                or 0xD800 <= ord(other) <= 0xDFFF or 0xFDD0 <= ord(other) <= 0xFDEF
                or ord(other) & 0xFFFF in (0xFFFE, 0xFFFF)):
            err(path, f"quiz exclusion '{other}' must be a single non-control kanji ID")
        elif other == meta["kanji"]:
            err(path, "'quiz_exclusions' must not include the card itself")
        elif other not in known_kanji:
            err(path, f"quiz exclusion '{other}' has no card with that exact ID")
        if other in distractors:
            err(path, f"distractor '{other}' is also listed in 'quiz_exclusions'")


def check_word(path: Path, meta: dict, known_words: set[str] | None = None) -> None:
    if not check_metadata(path, meta, WORD_REQUIRED, WORD_LISTS, ("jlpt",), ("jlpt", "image", "image_scene")):
        return
    check_word_image(path, meta)
    if "jlpt" in meta and meta["jlpt"] not in (1, 2, 3, 4, 5):
        err(path, "'jlpt' must be 1-5 when supplied")
    if meta["word"] != path.stem:
        err(path, "'word' must equal the file name")
    if not KANA.match(meta["reading"]):
        err(path, f"reading is not kana: {meta['reading']}")
    if meta["type"] not in WORD_TYPES:
        err(path, f"unknown type '{meta['type']}'")
    for char in meta["kanji"]:
        if len(char) != 1:
            err(path, f"kanji entry '{char}' must be a single character")
        elif char not in meta["word"]:
            err(path, f"kanji '{char}' does not occur in the word")
    written = {char for char in meta["word"]
               if char == "\u3007" or unicodedata.name(char, "").startswith(
                   ("CJK UNIFIED IDEOGRAPH-", "CJK COMPATIBILITY IDEOGRAPH-"))}
    missing = written - set(meta["kanji"])
    if missing:
        err(path, "'kanji' is missing written Han characters: " + ", ".join(sorted(missing)))
    exclusions = meta.get("quiz_exclusions", [])
    if len(exclusions) != len(set(exclusions)):
        err(path, "'quiz_exclusions' must not contain repeated entries")
    distractors = meta.get("quiz_distractors", [])
    if len(distractors) != len(set(distractors)):
        err(path, "'quiz_distractors' must not contain repeated entries")
    if len(distractors) > MAX_QUIZ_DISTRACTORS:
        err(path, f"'quiz_distractors' may list at most {MAX_QUIZ_DISTRACTORS} words")
    alternatives = meta.get("typing_alternatives", [])
    if len(alternatives) != len(set(alternatives)):
        err(path, "'typing_alternatives' must not contain repeated entries")
    if not exclusions and not distractors and not alternatives:
        return
    if known_words is None:
        known_words = {other.stem for other in (ROOT / "words").glob("*.md")}
    for other in alternatives:
        if other == meta["word"]:
            err(path, "'typing_alternatives' must not include the word itself")
        elif other not in known_words:
            err(path, f"typing alternative '{other}' has no word article with that exact ID")
    for other in exclusions:
        if other == meta["word"]:
            err(path, "'quiz_exclusions' must not include the word itself")
        elif other not in known_words:
            err(path, f"quiz exclusion '{other}' has no word article with that exact ID")
    for other in distractors:
        if other == meta["word"]:
            err(path, "'quiz_distractors' must not include the word itself")
        elif other not in known_words:
            err(path, f"quiz distractor '{other}' has no word article with that exact ID")
        elif other in exclusions:
            err(path, f"quiz distractor '{other}' is also listed in 'quiz_exclusions'")


def normalized_title(title: str) -> tuple[str, ...]:
    return tuple(sorted({" ".join(part.split()).casefold() for part in title.split(";") if part.strip()}))


def check_word_title_collisions(word_metadata: dict[str, dict]) -> None:
    """Titles that differ only in case, spacing or segment order escape the app's exact-title deduplication."""
    def excluded(meta: dict) -> list:
        value = meta.get("quiz_exclusions")
        return value if isinstance(value, list) else []

    groups: dict[tuple[str, ...], list[str]] = {}
    for word, meta in word_metadata.items():
        if isinstance(meta.get("title"), str):
            groups.setdefault(normalized_title(meta["title"]), []).append(word)
    for words in groups.values():
        words = sorted(words)
        for index, first in enumerate(words):
            for second in words[index + 1:]:
                if word_metadata[first]["title"] == word_metadata[second]["title"]:
                    continue
                if second not in excluded(word_metadata[first]) and first not in excluded(word_metadata[second]):
                    err(ROOT / "words" / f"{first}.md",
                        f"title matches '{second}'; add 'quiz_exclusions: [{second}]' or sharpen one title")


def check_word_image(path: Path, meta: dict) -> None:
    """`image` is a flat images/<name>.webp file within the size budget; `image_scene` documents it."""
    if ("image" in meta) != ("image_scene" in meta):
        err(path, "'image' and 'image_scene' must be given together")
    image = meta.get("image")
    if image is None:
        return
    if not IMAGE_PATH.fullmatch(image):
        err(path, "'image' must be a flat path like images/<name>.webp")
        return
    file = ROOT / image
    if not file.is_file():
        err(path, f"image file '{image}' does not exist")
    else:
        check_image_file(path, file)


def check_image_file(path: Path, file: Path) -> None:
    data = file.read_bytes()
    if len(data) > MAX_IMAGE_BYTES:
        err(path, f"image '{file.name}' is {len(data)} bytes; the limit is {MAX_IMAGE_BYTES}")
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        err(path, f"image '{file.name}' is not a WebP file")
    elif int.from_bytes(data[4:8], "little") + 8 != len(data):
        err(path, f"image '{file.name}' is truncated or corrupt (RIFF size mismatch)")


def check_images(words: dict[str, str], scenes: dict[str, list[str]] | None = None,
                 listening_images: set[str] | None = None) -> None:
    """A word may reference an image through legacy fields, its catalog, or both; ownership stays unique."""
    folder = ROOT / "images"
    if not folder.is_dir():
        return
    used: dict[str, str] = {}
    references = {word: {image} for word, image in words.items()}
    for word, images in (scenes or {}).items():
        references.setdefault(word, set()).update(images)
    for word, images in references.items():
        for image in sorted(images):
            if image in used:
                err(ROOT / "words" / f"{word}.md", f"image '{image}' is also used by {used[image]}")
            used[image] = word
    for file in sorted(folder.iterdir()):
        rel = f"images/{file.name}"
        if file.is_dir() or file.suffix != ".webp":
            errors.append(f"{rel}: only .webp files are allowed in images/")
        elif rel not in used and rel not in (listening_images or set()):
            errors.append(f"{rel}: orphan image, no word card or listening passage references it")
    if sum(f.stat().st_size for f in folder.glob("*.webp")) > MAX_IMAGES_TOTAL_BYTES:
        errors.append(f"images/: total size exceeds {MAX_IMAGES_TOTAL_BYTES} bytes")


def check_word_kanji_links(path: Path, meta: dict, body: str) -> None:
    """Every kanji of a word that has its own card must be linked from the word's article (kanji without a card are exempt)."""
    kanji_dir = (ROOT / "kanji").resolve()
    linked = set()
    for target in LINK.findall(body):
        target_path = (path.parent / unquote(target.split("#", 1)[0])).resolve()
        if target_path.parent == kanji_dir:
            linked.add(target_path.stem)
    for char in dict.fromkeys(meta.get("kanji", [])):
        if (kanji_dir / f"{char}.md").is_file() and char not in linked:
            err(path, f"kanji '{char}' has a card but the article does not link to it (add [{char}](../kanji/{char}.md))")


def err_count_for(path: Path) -> int:
    rel = path.relative_to(ROOT).as_posix()
    return sum(1 for e in errors if e.startswith(rel + ":"))


def main() -> int:
    errors.clear()
    try:
        read_language(ROOT)
    except ValueError as exc:
        print(exc)
        return 1
    stroke_counts = {path.stem: check_strokes(path) for path in sorted((ROOT / "strokes").glob("*.json"))}
    word_ids = {path.stem for path in (ROOT / "words").glob("*.md")}
    titles: dict[str, str] = {}
    word_images: dict[str, str] = {}
    word_metadata: dict[str, dict] = {}
    articles: list[tuple[Path, dict | None, str]] = []
    for folder in ("kanji", "words", "articles"):
        for path in sorted((ROOT / folder).glob("*.md")):
            meta, body = parse(path)
            if folder == "articles":
                check_links(path, body)
                articles.append((path, meta, body))
                continue
            if meta is None:
                if not err_count_for(path):
                    err(path, "missing front matter")
                continue
            if folder == "kanji":
                check_kanji(path, meta, titles, stroke_counts)
            else:
                word_metadata[path.stem] = meta
                check_word(path, meta, word_ids)
                if isinstance(meta.get("image"), str):
                    word_images[path.stem] = meta["image"]
                check_word_kanji_links(path, meta, body)
            check_body(path, meta, body)
            check_links(path, body)
    check_word_title_collisions(word_metadata)
    check_kana_notes(err, articles)
    check_app_entries(err, articles)
    scene_images = check_scenes(err, ROOT, word_metadata, check_image_file)
    from validate_listening import check_listening
    listening_images = check_listening(err, ROOT, check_image_file)
    from validate_reading import check_reading
    check_reading(err, ROOT)
    from validate_listening_tasks import check_listening_tasks
    check_listening_tasks(err, ROOT)
    check_images(word_images, scene_images, listening_images)
    from validate_counters import check_counters
    check_counters(err, ROOT)
    from validate_grammar import check_grammar
    check_grammar(err, ROOT)
    from listening_voices import voice_warnings
    try:
        voice_messages = list(voice_warnings(ROOT))
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
        voice_messages = [f"warning: listening voice report unavailable: {type(exc).__name__}"]
    for message in voice_messages:
        print(message)
    for message in errors:
        print(message)
    print(f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
