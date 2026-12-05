"""Include the new 麻酔 target, which has no authored exclusion edge."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b196_unguarded_meaning.py").read_text("utf-8")
source = source.replace("b196", "b201").replace("batch-196", "batch-201")
changes = [
    ('assert head == "e153f59b6357bb07226ff50cff7ff4c9e723d236"',
     'assert head == "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"'),
    ('assert not subprocess.check_output(["git", "-c", "core.longpaths=true", "status", "--porcelain"])',
     '''capture = json.loads((files / "b201-author-draft-curation.json").read_bytes())
for name, digest in capture["files"].items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name'''),
    ('assert targets == ["発酵", "邦人", "酵素"]', 'assert targets == ["麻酔"]'),
    ('"snapshot": head,', '"observedHead": head, "uncommittedChangesIncluded": True,'),
    ('"totalDraws": 300', '"totalDraws": 100'),
    ('"draws": 300', '"draws": 100'),
    ('on the committed snapshot', 'on the hash-bound uncommitted draft'),
    ('These three new words', 'This one new word'),
]
for before, after in changes:
    assert before in source, before
    source = source.replace(before, after)
effective = F / "b201-unguarded-meaning-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
