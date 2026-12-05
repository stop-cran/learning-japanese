@'
import ast, hashlib, json, re, unicodedata
from pathlib import Path
from unittest.mock import patch
import yaml
p = Path(r'C:\Users\romanko\.copilot\session-state\6dd1a118-a06c-4937-9d2f-e1a66c7271cb\files\issue73-supported-review-1a6dd734e8ab\source\tools\validate.py')
raw = p.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'b49bc80d8043b68dabafd50aef65d5eebc5835917b95283c8a1f032e26ca1fff'
tree = ast.parse(raw)
# Execute the unchanged parser/declaration functions and constants only, with file I/O mocked.
names = {'err', 'parse', 'parse_android_header', 'check_word_header_keys', 'word_declarations', 'check_word_jlpt_declaration', 'check_word_typing_hint_declaration', 'check_word_list_declaration', 'check_word_quiz_exclusions_declaration', 'check_android_front_matter'}
constants = {'KOTLIN_WHITESPACE', 'WORD_REQUIRED', 'KANJI_REQUIRED', 'MAX_TYPING_HINT_CODE_POINTS', 'TYPING_HINT_FORBIDDEN'}
nodes = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in names) or (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in constants for t in n.targets))]
ns = dict(Path=Path, json=json, re=re, unicodedata=unicodedata, yaml=yaml, ROOT=Path.cwd(), errors=[])
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(p), 'exec'), ns)
header = 'word: 土地\nreading: とち\ntitle: land; plot\ntype: kango\nkanji: [土, 地]\ntags: [kango]'
path = Path.cwd() / 'words' / '土地.md'
def parse(extra, ending='---', bom=False, crlf=False):
    text = '---\n' + header + ('\n' + extra if extra else '') + '\n' + ending + '\n# Body\n'
    if crlf: text = text.replace('\n', '\r\n')
    if bom: text = '\ufeff' + text
    ns['errors'].clear()
    with patch.object(Path, 'read_bytes', return_value=text.encode('utf-8')):
        meta, body = ns['parse'](path)
    return meta, list(ns['errors'])
accepted = ['扌', '糸', 'radical 扌 (hand)', 'true', 'false', 'yes', 'off', '42', '0x10', '1e3', '2026-12-05', '-1', '?', '-', 'a,b', '𠮷' * 32, '扌' * 32]
count_ok = 0
for value in accepted:
    meta, errors = parse('typing_hint: ' + value)
    assert not errors and meta['typing_hint'] == value, (value, meta, errors)
    count_ok += 1
for extra in ['typing_hint : 扌', 'typing_hint\t: 扌', 'typing_hint: \t扌 \t', 'typing_hint: \u00a0扌\u3000', '# typing_hint: 糸\ntyping_hint: 扌', "note: 'typing_hint: 糸'\ntyping_hint: 扌"]:
    meta, errors = parse(extra, ending='--- # closing', bom=True, crlf=True)
    assert not errors and meta['typing_hint'] == '扌', (extra, meta, errors)
    count_ok += 1
for extra in ['', '# typing_hint: 糸', "note: 'typing_hint: 糸'"]:
    meta, errors = parse(extra)
    assert not errors and 'typing_hint' not in meta, (extra, meta, errors)
    count_ok += 1
bad_values = ['', ' ', '~', 'null', 'Null', 'NULL', '- hand', '? hand', '𠮷' * 33, '扌' * 33]
bad_values += ['a' + c + 'b' for c in "[]{}'\"#:&*!|>%@`\\"]
bad_values += ['a' + chr(c) + 'b' for c in list(range(32)) + list(range(127,160))]
count_bad = 0
for value in bad_values:
    meta, errors = parse('typing_hint: ' + value)
    assert errors, (repr(value), meta)
    count_bad += 1
bad_declarations = ['typing_hint: 扌\ntyping_hint: 扌', 'typing_hint: 糸\ntyping_hint: 扌', "'typing_hint': 扌", '"typing_hint": 扌', ' typing_hint: 扌', '\ttyping_hint: 扌', '\u00a0typing_hint: 扌', 'typing_hint: |\n  扌', 'typing_hint: >-\n  扌', 'typing_hint:\n  扌', 'notes: |\n  typing_hint: 扌', r'"\u0074yping_hint": 糸' + '\ntyping_hint: 扌', '!!str typing_hint: 糸\ntyping_hint: 扌', '&key typing_hint: 糸\ntyping_hint: 扌', 'typing_hint: 扌\nbroken header line', 'typing_hint: 扌\n---notes\ninvalid key: text']
for extra in bad_declarations:
    meta, errors = parse(extra)
    assert errors, (extra, meta)
    count_bad += 1
print('Validator source SHA256 verified: ' + hashlib.sha256(raw).hexdigest())
print(f'In-memory parser probes: {count_ok} accepted, {count_bad} rejected as expected; 0 failures.')
print('No files written; no checkout, imports of repository modules, or native suite executed.')
'@ | python -B -X utf8 -