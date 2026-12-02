"""Record the final note-scope correction and exact quotation evidence."""
import json
import subprocess
from pathlib import Path

root = Path.cwd()
files = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == "22c364d02b20ad1476d2ae94d267be1e5bd772d6"
for name in ("claude", "gpt", "grok"):
    trace = json.loads((files / "b180-review-runs" / (name + "-followup-trace.json")).read_bytes())
    assert trace["snapshot"] == head and not trace["confirmationFilesWithoutExactFullReturn"]
    assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
source = json.loads((files / "b180-followup-source-recheck.json").read_bytes())
source_dir = root / "docs" / "n1-sources"
external_path = source_dir / "batch-180-external-evidence.json"
external = json.loads(external_path.read_bytes())
assert "confirmationQuotationRecheck" not in external
external["confirmationQuotationRecheck"] = source
ledger_path = source_dir / "batch-180-progress.json"
ledger = json.loads(ledger_path.read_bytes())
assert not ledger["runtimePublished"] and "finalCorrection" not in ledger
row = [row for row in ledger["supportMappings"] if row["article"] == "words/漏らす.md"]
assert len(row) == 1 and row[0]["senseNumbers"] == [1, 2, 3, 4, 5, 6]
ledger["finalCorrection"] = {
    "previousSnapshot": head,
    "article": "words/漏る.md",
    "changes": [
        "Name the first example when explaining から, because the second no longer contains that marker.",
        "Use Since rather than After to preserve the second example's causal ので explicitly.",
    ],
    "metadataChanged": False,
    "sourceEvidence": "The exact short 煩う quotation and Soseki/Sorekara attribution were re-fetched successfully and retained in external evidence. The literal 漏らす mapping already contains senses 1-6; final confirmation will expose that row rather than only a change summary.",
    "status": "Bounded final confirmations pending; no publication asserted.",
}
for path, value in ((external_path, external), (ledger_path, ledger)):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Recorded one prose-only correction, exact quotation evidence, and unchanged literal sense mapping.")
