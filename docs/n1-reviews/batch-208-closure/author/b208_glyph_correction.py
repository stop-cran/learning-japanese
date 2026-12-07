"""Record the source-verified glyph correction without rewriting earlier reviews."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
BEFORE = "1c4b43ec20bf4cf672aff57f9086c703fcd7511e"
BASE = "b92566a40be1f223926e4826bd22bdc2ac0b3c2a"
git = ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false"]
sha = lambda data: hashlib.sha256(data).hexdigest()
dump = lambda data: json.dumps(data, ensure_ascii=False, indent=2) + "\n"
assert subprocess.check_output(git + ["rev-parse", "HEAD"]).decode().strip() == BEFORE
assert set(subprocess.check_output(git + ["diff", "--name-only"]).decode().splitlines()) == {"kanji/巴.md", "kanji/包.md"}
OUT = F / "b208-draft-v6"
OUT.mkdir(exist_ok=False)
ledger_path = ROOT / "docs" / "n1-sources" / "batch-208-progress.json"
ledger = json.loads(ledger_path.read_bytes())
before = subprocess.check_output(git + ["show", BASE + ":kanji/包.md"]).decode("utf-8")
after = (ROOT / "kanji" / "包.md").read_text("utf-8")
assert before.split("---", 2)[1] == after.split("---", 2)[1]
assert not any(row["article"] == "kanji/包.md" for row in ledger["changedReusedPassages"])
ledger["changedReusedPassages"].append({
    "article": "kanji/包.md", "before": before, "after": after,
    "reason": "Correct the tightly coupled modern-shape mnemonic to the usual Japanese 己-like interior and cite the official table. No etymology, reading, title, level, identity or quiz metadata change.",
    "baseGitSha256": sha(before.encode()), "draftNormalizedSha256": sha(after.encode()),
})
probe = json.loads((F / "b208-glyph-adjudication" / "receipt.json").read_bytes())
official = json.loads((F / "b208-glyph-adjudication" / "official-pdf-source.json").read_bytes())
assert official["storedPdfMatchesFreshOfficialDownload"]
assert official["sha256"] == probe["pdf"]["sha256"] and official["inspectedPdfPage"] == 140
record = {
    "fromSnapshot": BEFORE,
    "state": "Implemented from primary glyph and actual-font evidence; validation and original-reviewer confirmation pending.",
    "changedArticles": ["kanji/包.md", "kanji/巴.md"],
    "confirmationFinding": {
        "id": "C1-F2", "severity": "minor", "facet": "correctness",
        "claim": "The first correction describes 包's Japanese interior as a closed 巳 form.",
        "disposition": "partially resolved",
        "change": "Restore a qualified usual-modern-Japanese 己-like comparison and correct the tightly coupled retained 包 mnemonic.",
    },
    "initialFindingReassessment": {
        "id": "C3-F1", "writerDisposition": "withdrawn",
        "reason": "The initial open 己 comparison was supported. The claimed closed loop in the supplied Japanese-font screenshot was a mistaken visual reading, not a demonstrated font fallback.",
        "reviewerReconciliation": "Pending original comprehension reviewer confirmation.",
    },
    "primaryEvidence": official,
    "primaryObservation": "Actually inspected the official PDF p140 glyph crop: the inner left stroke begins at the middle horizontal, leaving the top-left open, unlike standalone 巳.",
    "nativeStrokeCrossCheck": "The unchanged KanjiVG-derived strokes/包.json likewise begins stroke5 at y63.5, below the upper inner horizontal around y44. This is corroboration, not another glyph authority.",
    "actualPreviewEvidence": {
        "receiptSha256": sha((F / "b208-glyph-adjudication" / "receipt.json").read_bytes()),
        "platformFonts": probe["preview"]["defaultPlatformFonts"],
        "observation": "Actually inspected the default paragraph and the same-font 64px enlargement. 包 is open in both. CDP identifies Yu Gothic for the seven Japanese glyphs and Segoe UI for Latin text; no Chinese-font fallback was observed.",
        "limits": "Local preview only, not Android or physical-device font behavior. Enlarged capture changed viewport/font size, not font family or language.",
    },
    "otherEvidence": [
        {"url": "https://www.kanjipedia.jp/kanji/0006336600",
         "observation": "Fresh headed entry confirms the five-stroke common-use character and warns that displayed shapes depend on the device. The modern heading is text, not an invariant glyph image; its old-form image was not inspected."},
        {"url": "https://en.wiktionary.org/wiki/%E5%8C%85",
         "observation": "Fresh secondary text distinguishes the open Japanese and closed Chinese forms. The correction is grounded in the inspected official glyph rather than this secondary claim alone."},
    ],
    "sourceIntegrity": "Fresh official PDF bytes equal the stored pin. Earlier reports, scorecards, corrections, screenshots and model receipts remain unchanged.",
    "scope": "Two small shape passages and source links only. No global glyph-origin rewrite, native-engine change, font repair, new reading, support pair or selected key.",
}
ledger["sources"]["glyphCorrection"] = record
ledger["draftOnlyAccounting"].update(changedRetainedKanjiArticles=8, learnerArticleScopes=21)
ledger["status"] = "local-glyph-correction-awaiting-confirmation"
ledger["limits"][0] = "Three blind initial reviews completed. First correctness confirmation found an introduced glyph error; the primary-source correction awaits original-reviewer confirmation. Draft accounting is not delivered progress."
ledger_path.write_text(dump(ledger), "utf-8", newline="\n")
canonical = {}
for name, script in (("validate", "validate.py"), ("manifest", "build_manifest.py")):
    command = [sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / script)]
    result = subprocess.run(command, capture_output=True, timeout=600)
    raw = result.stdout + result.stderr
    (OUT / (name + ".txt")).write_bytes(raw)
    canonical[name] = {"command": command, "exitCode": result.returncode, "sha256": sha(raw)}
    print(name, result.returncode, raw.decode("utf-8").strip(), flush=True)
    assert result.returncode == 0
(OUT / "canonical.json").write_text(dump(canonical), "utf-8", newline="\n")
manifest_raw = (ROOT / "manifest.json").read_bytes()
manifest = json.loads(manifest_raw)
record["contentVersion"] = manifest["contentVersion"]
record["manifestSha256"] = sha(manifest_raw)
record["changedSinceInitial"] = sorted(set(
    ledger["sources"]["reviewCorrection"]["changedArticles"] + ["kanji/包.md"]))
assert len(record["changedSinceInitial"]) == 13
ledger_path.write_text(dump(ledger), "utf-8", newline="\n")
(OUT / "glyph-correction.json").write_text(dump(record), "utf-8", newline="\n")
(F / "b208-glyph-adjudication" / "decision.json").write_text(dump(record), "utf-8", newline="\n")
runtime = sorted(set(ledger["sources"]["reviewCorrection"]["changedArticles"]) |
                 {f"kanji/{c}.md" for c in ledger["members"]} |
                 {r["article"] for r in ledger["supportMappings"]} |
                 {r["article"] for r in ledger["changedReusedPassages"]} |
                 {f"strokes/{c}.json" for c in ledger["members"]})
assert len(runtime) == 27
for name in runtime + ["manifest.json"]:
    raw = ROOT.joinpath(*name.split("/")).read_bytes().replace(b"\r\n", b"\n")
    target = OUT.joinpath(*name.split("/"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
diff = subprocess.check_output(git + ["diff", BEFORE, "--", "kanji", "words"])
(OUT / "glyph-correction.diff").write_bytes(diff)
inventory = {}
for path in sorted(OUT.rglob("*")):
    if path.is_file():
        raw = path.read_bytes()
        inventory[path.relative_to(OUT).as_posix()] = {
            "sha256": sha(raw), "bytes": len(raw), "lines": len(raw.decode("utf-8").splitlines())}
(OUT / "inventory.json").write_text(dump(inventory), "utf-8", newline="\n")
print(json.dumps({"contentVersion": manifest["contentVersion"], "manifestSha256": sha(manifest_raw),
                  "articleScopes": 21, "runtimePaths": 27, "published": False}, ensure_ascii=False))
