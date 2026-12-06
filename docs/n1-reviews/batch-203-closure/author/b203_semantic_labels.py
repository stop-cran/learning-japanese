"""Bind retained label enumeration to B203's exact word inputs and two unpaired words."""
from pathlib import Path
import re
import sys

F = Path(__file__).parent
RUN_LABEL, GATE_LABEL = sys.argv[1:3]
assert all(re.fullmatch(r"[a-z0-9-]+", value) for value in (RUN_LABEL, GATE_LABEL))
source = (F / "b201-unguarded-meaning-effective.py").read_text("utf-8")
source = source.replace("b201", "b203").replace("batch-201", "batch-203")
start, end = source.index("assert head =="), source.index("pairs = json.loads")
source = source[:start] + '''ledger = json.loads((root / "docs/n1-sources/batch-203-progress.json").read_bytes())
assert subprocess.check_output(["git", "merge-base", head, ledger["baseCommit"]]).decode().strip() == ledger["baseCommit"]
initial_manifest = (root / "manifest.json").read_bytes()
initial_status = subprocess.check_output(["git", "status", "--porcelain"])
input_hashes = {str(p.relative_to(root)).replace("\\\\", "/"): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted((root / "words").glob("*.md"))}
''' + source[end:]
assert source.count('assert targets == ["麻酔"]') == 1
source = source.replace('assert targets == ["麻酔"]', 'assert targets == ["伊", "伶人"]')
source = source.replace("b203-meaning-regressions.json",
                        f"b203-{RUN_LABEL}-meaning-regressions.json")
source = source.replace('"targets": rows, "drawsPerTarget": 100,',
                        '"allWordInputHashes": input_hashes, "targets": rows, "drawsPerTarget": 100,')
source = source.replace('"totalDraws": 100', '"totalDraws": 100 * len(targets)')
source = source.replace('"draws": 100', '"draws": 100 * len(targets)')
source = source.replace("This one new word have no direct pairs, so they are absent",
                        "These two new words have no direct pairs, so they are absent")
source = source.replace('"uncommittedChangesIncluded": True',
                        '"uncommittedChangesIncluded": bool(initial_status.strip())')
source = source.replace("hash-bound uncommitted draft", "hash-bound working tree")
source = source.replace('out = files / "b203-unguarded-meaning.json"', f'''assert (root / "manifest.json").read_bytes() == initial_manifest
assert subprocess.check_output(["git", "status", "--porcelain"]) == initial_status
assert all(hashlib.sha256(root.joinpath(*name.split("/")).read_bytes()).hexdigest() == digest
           for name, digest in input_hashes.items())
out = files / "b203-{RUN_LABEL}-unguarded-meaning.json"''')
effective = F / f"b203-{RUN_LABEL}-unguarded-meaning-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))

source = (F / "b201_inspect_labels.py").read_text("utf-8")
source = source.replace("b201", "b203").replace("batch-201", "batch-203")
source = source.replace("b203-gates-curation", "b203-gates-" + GATE_LABEL)
source = source.replace("assert len(reverse_pairs) == declared_count == 903",
                        "assert len(reverse_pairs) == declared_count")
source = source.replace('effective = F / "b203-inspect-labels-effective.py"', f'''
source = source.replace("b203-meaning-regressions.json", "b203-{RUN_LABEL}-meaning-regressions.json")
source = source.replace("b203-unguarded-meaning.json", "b203-{RUN_LABEL}-unguarded-meaning.json")
source = source.replace("b203-kanji-meaning-proof.json", "b203-{RUN_LABEL}-kanji-meaning-proof.json")
effective = F / "b203-{RUN_LABEL}-inspect-labels-effective.py"
assert not effective.exists()
''')
sys.argv = [str(F / "b203_semantic_labels.py"), RUN_LABEL]
effective = F / f"b203-{RUN_LABEL}-inspect-labels-adapter.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
