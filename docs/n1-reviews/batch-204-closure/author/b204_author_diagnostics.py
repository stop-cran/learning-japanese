"""Reproduce B204's baseline and account for every retained raw diagnostic."""
from pathlib import Path
import xml.etree.ElementTree as ET

F = Path(__file__).parent
source = (F / "b202_author_diagnostics.py").read_text("utf-8")
source = source[:source.index('alias = "kanji/亘.md:')]
source = source.replace("b202", "b204").replace("batch-202", "batch-204")
exec(compile(source, str(F / "b204-baseline-diagnostic-replay.py"), "exec"))

expected_errors = []
for c in members:
    if c in "佑倖倭偲":
        expected_errors.append(f"kanji/{c}.md: unknown keys ['phonetic']")
    formation = "compound" if c == "叡" else "phonetic-compound"
    expected_errors.append(
        f"kanji/{c}.md: tags ['jlpt-n1', 'grade-9', '{formation}'], "
        "expected prefix ['jlpt-n1', 'grade-9', 'structure-unclassified']"
    )
assert new_errors == Counter(expected_errors)
assert not new_warnings
assert reports["baseline"]["errors"] == [
    "kanji/人.md: metadata reading -と has no Readings row"
]
assert len(reports["current"]["errors"]) == 11
assert len(reports["current"]["warnings"]) == 32
assert len(reports["baseline"]["warnings"]) == 33
removed_warnings = Counter(reports["baseline"]["warnings"]) - Counter(reports["current"]["warnings"])
assert removed_warnings == Counter({"kanji/知.md: no Metadata: line": 1})
for name in sorted(reused):
    old_meta = n1lib.parse(old_texts[name])[0]
    new_meta = n1lib.parse(root.joinpath(*name.split("/")).read_text("utf-8"))[0]
    assert old_meta == new_meta, name
contract_path = root / ".github/instructions/content-structure.instructions.md"
contract = contract_path.read_text("utf-8")
assert "optional `phonetic`" in contract and "`phonetic-compound`" in contract
assert "phonetic" not in lint.KANJI_KEYS
families = {e.findtext("ent_seq"): e for e in ET.fromstring(
    (root / "docs/n1-sources/batch-204-jmdict.xml").read_bytes()
)}
assert len(families) == 127

signals = []
for line in (raw_dir / "meta_scan.txt").read_text("utf-8").splitlines():
    match = re.match(r"\s*(.+\.md):(\d+): (.+)", line)
    if not match:
        continue
    filename, number, detail = match.groups()
    name = "kanji/" + filename
    text = root.joinpath(*name.split("/")).read_text("utf-8")
    actual = text.splitlines()[int(number) - 1]
    if name in old_texts and actual in old_texts[name].splitlines():
        disposition = "unchanged-baseline-line"
    elif name == "kanji/匡.md" and detail == "字通 5743792 not listed":
        assert actual == "The dictionary 字通 classifies 匡 as a phonetic formation."
        assert "[字通, 匡](https://kotobank.jp/word/匡-477597)" in text
        disposition = "named-dictionary-not-a-word-example"
    elif name == "kanji/佑.md" and detail == "助け 1344390 not listed part of 助ける":
        assert "[助ける](../words/助ける.md)" in actual
        assert "1344410" in text.split("Metadata:", 1)[1]
        assert "助ける" in [e.text for e in families["1344410"].findall("k_ele/keb")]
        disposition = "noun-substring-not-the-declared-verb-family"
    elif (name, detail) in {
        ("kanji/倖.md", "射倖 1664290 not listed part of 射倖心"),
        ("kanji/倖.md", "射幸 1664290 not listed part of 射幸心"),
        ("kanji/射.md", "射倖 1664290 not listed part of 射倖心"),
        ("kanji/心.md", "射倖 1664290 not listed part of 射倖心"),
    }:
        whole = detail.rsplit(" ", 1)[1]
        assert whole in actual and "1646370" in text.split("Metadata:", 1)[1]
        assert whole in [e.text for e in families["1646370"].findall("k_ele/keb")]
        assert "1664290" in families
        disposition = "component-substring-of-declared-whole-word-family"
    else:
        raise AssertionError(("Unreconciled metadata signal", line))
    signals.append({"raw": line, "sourceLine": actual, "disposition": disposition})
counts = Counter(row["disposition"] for row in signals)
assert counts == {
    "unchanged-baseline-line": 43, "named-dictionary-not-a-word-example": 1,
    "noun-substring-not-the-declared-verb-family": 1,
    "component-substring-of-declared-whole-word-family": 4,
}

notes = []
for line in (raw_dir / "quiz_safety.txt").read_text("utf-8").splitlines():
    if not line.startswith("WARN  "):
        continue
    match = re.fullmatch(r"WARN  (.) \(.+\): exclusion (.) (.+)", line)
    assert match, line
    c, other, detail = match.groups()
    assert other in current_k[c][0]["quiz_exclusions"]
    if detail == "is mirrored on both cards (convention: one side only)":
        assert {c, other} == {"佑", "匡"}
        assert c in current_k[other][0]["quiz_exclusions"]
        disposition = "redundant-symmetric-declaration-permitted-by-current-contract"
    else:
        assert detail == "is not mentioned in Notes"
        disposition = "notes-location-advisory-not-an-exclusion-validity-or-semantic-verdict"
    notes.append({"raw": line, "targetLabel": current_k[c][0]["title"],
                  "excludedLabel": current_k[other][0]["title"], "disposition": disposition})
assert Counter(row["disposition"] for row in notes) == {
    "redundant-symmetric-declaration-permitted-by-current-contract": 2,
    "notes-location-advisory-not-an-exclusion-validity-or-semantic-verdict": 48,
}
format_path = root / "docs/content-format.md"
assert "Exclusions are symmetric but not transitive" in format_path.read_text("utf-8")

external_path = Path(
    r"C:\Users\romanko\.copilot\session-state\08539ac5-45ce-40ef-908f-2cd9a0b6eda3"
) / "files/b204-tada-independent-native-v1/receipt.json"
external_raw = external_path.read_bytes()
assert sha(external_raw) == "4c05bb4c9fae058cd14ca58b1051b9a6c2c4e5e9a34a56d26cf4fc887131d0d4"
external = json.loads(external_raw)
retained = json.loads((files / "b204-native-tada-probe/initial/report.json").read_bytes())
assert external["compilerExit"] == 0 and external["runtimeExit"] == retained["exitCode"] == 1
for field in ("inputSha256", "stdoutSha256", "stderrSha256"):
    assert external[field] == retained[field], field
assert external["draws"] == 768 and external["wrongAttestedReadingDraws"] == 17
assert external["positiveCases"] == {
    "但/ただ.し/Starter-with-only-只": 12, "徒/あだ/Starter-with-only-只": 5
}
assert not (root / "kanji/只.md").exists() and not (root / "words/只今.md").exists()
assert (root / "kanji/今.md").read_bytes().replace(b"\r\n", b"\n") == subprocess.check_output(
    ["git", "show", f"{base}:kanji/今.md"]).replace(b"\r\n", b"\n")
record = {
    "baseCommit": base,
    "contentVersion": json.loads((root / "manifest.json").read_bytes())["contentVersion"],
    "reusedBindings": bindings, "baselineReproduction": reports,
    "lintReconciliation": {
        "rawErrors": 11, "rawWarnings": 32, "reproducedBaselineErrors": 1,
        "reproducedBaselineWarnings": 33, "remainingInheritedWarnings": 32,
        "removedWarnings": dict(removed_warnings), "newLegacyContractMismatches": expected_errors,
        "contractSha256": sha(contract_path.read_bytes()),
        "formationEvidence": ledger["sources"]["formationNotes"],
        "limits": "Formation sources still require independent linguistic review; the raw legacy lint remains exit1, not a clean lint run.",
    },
    "metadataSignals": signals, "metadataCounts": dict(counts),
    "quizSafetyWarnings": notes, "quizContractSha256": sha(format_path.read_bytes()),
    "independentParkedTadaReceipt": {
        "sha256": sha(external_raw), "coordinatorClaim": external["status"],
        "crossCheck": "Same exact retained input/output hashes and17/768 result; later independent compilation is distinct from the earlier custody-only receipt.",
        "limits": external["limits"],
    },
    "rawHashes": {name: sha((raw_dir / name).read_bytes()) for name in (
        "lint.txt", "meta_scan.txt", "quiz_safety.txt", "reading_exposure.txt",
        "reading_options.txt", "word_quiz.txt", "budget.txt", "grammar.txt"
    )},
    "adapterCorrection": "The initial adapter assumed all33 baseline warnings remained. The exact replay instead shows32 retained warnings and removal of知's missing-Metadata warning by its recorded support-word footer addition. Original adapter preserved as b204-author-diagnostics-before-warning-count.py; no raw output or learner content changed.",
    "limits": "Exact baseline/diagnostic reconciliation only, not a fresh linguistic review of the unchanged corpus or an Android/device acceptance.",
}
out = files / f"b204-{run_label}-diagnostics.json"
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({
    "rawLintErrors": 11, "inheritedErrors": 1, "newLegacyContractMismatches": 10,
    "inheritedWarnings": 32, "removedBaselineWarnings": dict(removed_warnings),
    "metadataSignals": len(signals), "metadataDispositions": dict(counts),
    "notesLocationWarnings": 48, "mirroredDeclarationWarnings": 2,
    "parkedTadaIndependentResult": "17/768, same input and output hashes",
}, ensure_ascii=False))
