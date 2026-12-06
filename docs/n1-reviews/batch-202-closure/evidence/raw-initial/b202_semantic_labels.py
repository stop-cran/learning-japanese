"""Extend the complete label inspection to B202's unpaired new word and reverse targets."""
from pathlib import Path
import sys

files = Path(__file__).parent
RUN_LABEL = sys.argv[1]
GATE_LABEL = sys.argv[2] if len(sys.argv) > 2 else RUN_LABEL
source = (files / "b201-unguarded-meaning-effective.py").read_text("utf-8").replace("b201", "b202").replace("batch-201", "batch-202")
start, end = source.index("assert head =="), source.index("pairs = json.loads")
source = source[:start] + '''ledger = json.loads((root / "docs/n1-sources/batch-202-progress.json").read_bytes())
assert subprocess.check_output(["git", "merge-base", head, ledger["baseCommit"]]).decode().strip() == ledger["baseCommit"]
initial_manifest = (root / "manifest.json").read_bytes()
initial_status = subprocess.check_output(["git", "status", "--porcelain"])
input_hashes = {str(p.relative_to(root)).replace("\\\\", "/"): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted((root / "words").glob("*.md"))}
''' + source[end:]
source = source.replace('assert targets == ["麻酔"]', 'assert targets == ["心頭を滅却すれば火も亦涼し"]')
source = source.replace('"targets": rows, "drawsPerTarget": 100,',
                        '"allWordInputHashes": input_hashes, "targets": rows, "drawsPerTarget": 100,')
source = source.replace("This one new word have no direct pairs, so they are absent", "This one new word has no direct pair, so it is absent")
assert source.count('"uncommittedChangesIncluded": True') == 2
source = source.replace('"uncommittedChangesIncluded": True',
                        '"uncommittedChangesIncluded": bool(initial_status.strip())')
source = source.replace("hash-bound uncommitted draft", "hash-bound working tree")
source = source.replace('out = files / "b202-unguarded-meaning.json"', '''assert (root / "manifest.json").read_bytes() == initial_manifest
assert subprocess.check_output(["git", "status", "--porcelain"]) == initial_status
assert all(hashlib.sha256(root.joinpath(*name.split("/")).read_bytes()).hexdigest() == digest
           for name, digest in input_hashes.items())
out = files / "b202-unguarded-meaning.json"''')
source = source.replace('out = files / "b202-unguarded-meaning.json"',
                        f'out = files / "b202-unguarded-meaning-{RUN_LABEL}.json"')
effective = files / "b202-unguarded-meaning-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))

source = (files / "b201_inspect_labels.py").read_text("utf-8").replace("b201", "b202").replace("batch-201", "batch-202")
source = source.replace("b202-gates-curation", "b202-gates-" + GATE_LABEL)
source = source.replace("assert len(reverse_pairs) == declared_count == 903", "assert len(reverse_pairs) == declared_count")
source = source.replace('effective = F / "b202-inspect-labels-effective.py"',
                        f'source = source.replace("b202-unguarded-meaning.json", "b202-unguarded-meaning-{RUN_LABEL}.json")\n'
                        'effective = F / "b202-inspect-labels-effective.py"')
sys.argv = [str(files / "b202_inspect_labels.py"), RUN_LABEL]
effective = files / "b202-inspect-labels-adapter.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
