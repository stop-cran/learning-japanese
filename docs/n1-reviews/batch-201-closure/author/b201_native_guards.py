"""Use the unchanged pinned JVM harness for B201's 27 authored word edges."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b200_native_guards.py").read_text("utf-8")
changes = [
    ('"""Replay B200', '"""Replay B201'),
    ('OUT = F / "b200-native-guards"', 'OUT = F / "b201-native-guards"'),
    ('    compiler = OUT / "compiler"', '''    compiler = F / "b200-native-guards" / "compiler"
    assert (compiler / "command.json").exists(), "Reuse the already provisioned pinned harness"'''),
    ('    parser.add_argument("--private-jre", action="store_true")',
     '''    parser.add_argument("--private-jre", action="store_true")
    parser.add_argument("--red-fixture", action="store_true")'''),
    ('''    declarations = json.loads((F / "b200-followup-decisions.json").read_bytes())
    pairs = [(target, other) for target, others in declarations["directGuards"].items() for other in others]
    assert len(pairs) == 30''', '''    declarations_path = ROOT / "docs" / "n1-sources" / "batch-201-progress.json"
    ledger = json.loads(declarations_path.read_bytes())
    declarations = {row["word"]: row["exclude"] for row in ledger["wordQuizAudit"]["directExclusions"]}
    pairs = sorted((target, other) for target, others in declarations.items() for other in others)
    assert len(pairs) == len(set(pairs)) == 27
    effective_inputs = {}'''),
    ('''            inputs[name] = digest
            for field in (name[6:-3].encode("utf-8"), raw):''', '''            inputs[name] = digest
            if args.red_fixture and name[6:-3] in declarations:
                text = raw.decode("utf-8")
                front, body = text[4:].split("\\n---\\n", 1)
                lines = front.splitlines()
                assert sum(line.startswith("quiz_exclusions:") for line in lines) == 1
                lines = ["quiz_exclusions: []" if line.startswith("quiz_exclusions:") else line for line in lines]
                raw = ("---\\n" + "\\n".join(lines) + "\\n---\\n" + body).encode("utf-8")
            effective_inputs[name] = sha(raw)
            for field in (name[6:-3].encode("utf-8"), raw):'''),
    ('"expectedCasesSha256": sha((F / "b200-followup-decisions.json").read_bytes()),',
     '''"expectedCasesSha256": sha(declarations_path.read_bytes()),
        "counterfactualFixture": args.red_fixture,
        "counterfactualChange": "Remove only the eight new words' explicit exclusion declarations in binary test inputs; do not edit the checkout." if args.red_fixture else None,
        "effectiveWordHashes": effective_inputs,
        "unchangedCheckout": True,'''),
    ('    report = {', '''    assert (ROOT / "manifest.json").read_bytes() == manifest_bytes
    for name, digest in inputs.items():
        assert sha(ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\\r\\n", b"\\n")) == digest, name
    report = {'''),
    ('"Thirty hand-authored pair cases, both target orders and meaning directions, sixteen seeds each in four-card pools and the current full word corpus.",',
     '''"Twenty-seven authored pair cases, both target orders and meaning directions, sixteen seeds each in four-card pools and the current full word corpus.",
            "The reused harness's b200-witness string is a test entity marker, not the content version; the actual current manifest and input hashes are bound separately.",
            "The optional RED run is a controlled unguarded fixture, not a historical unmodified B201 snapshot.",'''),
]
for before, after in changes:
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b201-native-guards-effective.py"
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
