"""Adapt the inspected bounded proof helpers to B183 without historical exceptions."""
import sys
from pathlib import Path

files = Path(__file__).parent
kind = sys.argv.pop(1)
if kind == "gates":
    source = (files / "b183_gates.py").read_text("utf-8")
elif kind == "local":
    source = (files / "b173_local_proofs.py").read_text("utf-8").replace("b173", "b183").replace("batch-173", "batch-183")
    source = source.replace(
        'reused_k = list(dict.fromkeys(r["kanji"] for r in ledger["supplementaryMappings"]))',
        'reused_k = list(dict.fromkeys(r["article"][6:-3] for r in ledger["changedReusedPassages"] if r["article"].startswith("kanji/")))')
    start = source.index("assert removed_warnings ==")
    end = source.index("\npin =", start)
    source = source[:start] + source[end:]
    start = source.index("for ch, forbidden, holders in ")
    end = source.index("\nrecord =", start)
    source = source[:start] + source[end:]
    source = source.replace(
        '"unchangedBaselineErrors": 15, "unchangedBaselineWarnings": 31,',
        '"unchangedBaselineErrors": len(baseline_reports["draft"]["errors"]), "remainingBaselineWarnings": len(baseline_reports["draft"]["warnings"]),')
elif kind == "word-reading":
    import subprocess
    assert not subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "status", "--porcelain"]).strip(), (
            "Run word-reading only after committing the exact candidate.")
    source = (files / "b181_word_reading_proof.py").read_text("utf-8").replace("b181", "b183").replace("B181", "B183").replace("batch-181", "batch-183")
    source = source.replace('("犠牲", "狩場", "珠算")', '("眼", "開眼", "皇子")')
elif kind == "word-meaning":
    source = (files / "b181_meaning_regressions.py").read_text("utf-8").replace("b181", "b183").replace("B181", "B183").replace("batch-181", "batch-183")
    source = source.replace("fifteen new words", "eighteen new words")
elif kind == "kanji-meaning":
    source = (files / "b181_kanji_meaning_proof.py").read_text("utf-8").replace("b181", "b183").replace("B181", "B183").replace("batch-181", "batch-183").replace('"batch": 181', '"batch": 183')
elif kind == "reverse":
    source = (files / "b180_reverse_kanji.py").read_text("utf-8").replace("b180", "b183").replace("B180", "B183").replace("batch-180", "batch-183")
elif kind == "freeze":
    source = (files / "b180_freeze.py").read_text("utf-8").replace("B180", "B183").replace("batch-180", "batch-183")
    assert source.count("== 64") == source.count("all 64") == 1
    source = source.replace("== 64", "== 69").replace("all 64", "all 69")
elif kind == "manifest":
    source = (files / "b181_manifest_evidence.py").read_text("utf-8").replace("B181", "B183").replace("batch-181", "batch-183").replace("b181", "b183")
else:
    raise ValueError(kind)
source = source.replace('["git",', '["git", "-c", "core.longpaths=true",')
exec(compile(source, str(files / f"b183-{kind}-adapter.py"), "exec"))
if kind == "word-reading":
    import hashlib
    import json
    head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
    result_path = files / "b183-word-reading-proof.json"
    result = json.loads(result_path.read_bytes())
    verified = json.loads((files / ("b183-manifest-" + head[:12] + ".json")).read_bytes())
    manifest_bytes = (Path.cwd() / "manifest.json").read_bytes()
    manifest = json.loads(manifest_bytes)
    assert result["snapshot"] == verified["snapshot"] == head
    assert verified["manifestSha256"] == hashlib.sha256(manifest_bytes).hexdigest()
    assert not verified["missingOrMismatchedRuntimePaths"]
    corpus = {name: digest for name, digest in manifest["files"].items()
              if name.startswith("words/") and name.endswith(".md")}
    result.update(
        baseCommit=verified["baseCommit"], candidateCommit=head,
        candidateManifestSha256=verified["manifestSha256"],
        candidateContentVersion=manifest["contentVersion"],
        verifiedWordCorpusFiles=len(corpus),
        wordCorpusDigest=hashlib.sha256(
            json.dumps(corpus, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
        inputBinding="Clean committed candidate; every runtime hash verified against that exact Git archive before this run. Base and candidate are distinct fields.",
    )
    result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                           "utf-8", newline="\n")
    print(json.dumps({"candidateCommit": head, "verifiedWordCorpusFiles": len(corpus),
                      "candidateManifestSha256": verified["manifestSha256"]}))
