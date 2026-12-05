"""Record the inspected revised documents without relabelling earlier rounds."""
import copy
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
OUT = F / "b202-document-round-3"
assert not OUT.exists()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda name: json.loads((F / name).read_bytes())
old = load("b202-document-round-2/scorecard.json")
record = copy.deepcopy(old)
record.update(round=3, snapshot=subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
              contentVersion="d120cecf5f4d0fdc", assessedAt=datetime.now(timezone.utc).isoformat())
assert record["snapshot"] == "02e92033219e8703616b1aa7d8e0fde3e32565da"
assert not subprocess.check_output(["git", "status", "--porcelain"])
previous = load("b202-preview/inventory.json")
current = load("b202-confirm-preview/inventory.json")
before = {row["article"]: row for row in previous["articles"]}
after = {row["article"]: row for row in current["articles"]}
changed = {name for name in after if after[name]["rawSha256"] != before[name]["rawSha256"]}
assert changed == {"kanji/也.md", "words/一之宮.md", "words/也.md",
                   "words/にわたって.md", "words/心頭を滅却すれば火も亦涼し.md"}
for name in after:
    if name not in changed:
        assert before[name]["gfmSha256"] == after[name]["gfmSha256"]
old_css, = re.findall(r"<style>(.*?)</style>", (F / "b202-preview" / "02.html").read_text("utf-8"), re.S)
new_css, = re.findall(r"<style>(.*?)</style>", (F / "b202-confirm-preview" / "02.html").read_text("utf-8"), re.S)
assert old_css == new_css
readability = load("b202-readability-confirmation.json")
assert len(readability["articles"]) == 10 and all(row["exitCode"] == 0 for row in readability["articles"])
OUT.mkdir()
for row in record["files"]:
    raw = ROOT.joinpath(*row["path"].split("/")).read_bytes()
    assert sha(raw) == after[row["path"]]["rawSha256"]
    row.update(bytes=len(raw), sha256=sha(raw))
    target = OUT.joinpath(*row["path"].split("/"))
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(raw)
assert {row["article"]: row["sha256"] for row in readability["articles"]} == {
    row["path"]: row["sha256"] for row in record["files"]}

scores = {
    "Correctness": (4.7, "The shrine examples now distinguish rank from a bare place-name sign; amount-completion and separate-occasion statements are scoped, and the classical general-condition explanation has an explicit source. This remains an author judgment."),
    "Readability": (4.5, "All ten complete current files pass the bound readability checks. The added kana and formal-numeral gloss make the kanji receipt formula readable without leaving its card."),
    "Time to first success": (4.7, "The standalone receipt row now supplies both its pronunciation and the numeral explanation. All five words have two translated sentences; the proverb's second is recognition practice, not independent transfer."),
    "Completeness": (4.6, "All22 frozen readings and17 reciprocal requirements remain accounted for; the formerly implicit receipt reading is now explicit, and the two shrine examples identify their intended referent."),
    "Scannability and visuals": (4.5, "Freshly inspected all five changed articles at1280px and390px plus both changed table ends. The18 unchanged article bodies and GFM hashes match round2; earlier actual inspections are carried forward explicitly."),
    "Maintainability": (4.5, "Exact article, source-follow-up and rendering bindings are retained. Historical scores and snapshots are not revised to match later findings."),
    "Consistency and accessibility": (4.5, "No overlap or clipped prose observed in the12 current images inspected. Both changed tables retain aligned rows and reachable right edges. No Android, phone, font or assistive-technology certification is claimed."),
}
for row in record["scores"]:
    if row["dimension"] in scores:
        row["score"], row["evidence"] = scores[row["dimension"]]
assert all(now["score"] >= prior["score"] for now, prior in zip(record["scores"], old["scores"]))
record["average"] = round(sum(row["score"] for row in record["scores"]) / 10, 3)
assert record["average"] > old["average"]
record.update(
    status="author-checked; remaining independent confirmations and publication pending",
    attempt="Keep five focused review corrections: one direct shrine exclusion, explicit shrine examples, scoped amount/range/condition wording, and kana plus formal-numeral explanation in kanji/也.",
    sampleChange="Same ten-file sample as round2; five revised articles and five byte-unchanged articles.",
    chronology="Grouped post-review author round, scored after the actual current desktop/mobile inspections; no retroactive per-edit scores.",
    readability="b202-readability-confirmation.json",
    review="Author scoring is not an independent review verdict. Original-reviewer confirmations and their actual execution receipts are maintained separately.",
    previousScorecardSha256=sha((F / "b202-document-round-2/scorecard.json").read_bytes()),
    stoppingReason="Target met at4.6, all dimensions at least4.5; no further optional expansion.",
)
full = load("b202-confirm-render-final/results.json")
scroll = load("b202-confirm-scroll-final/results.json")
indices = ("02", "17", "19", "20", "22")
viewed = {f"{width}-{index}.png" for width in ("desktop", "mobile") for index in indices}
bindings = []
for row in full["captures"]:
    if row["screenshot"] in viewed:
        path = F / "b202-confirm-render-final" / row["screenshot"]
        assert sha(path.read_bytes()) == row["screenshotSha256"]
        bindings.append({"file": str(path.relative_to(F)), "sha256": row["screenshotSha256"]})
for row in scroll["records"]:
    if row["screenshot"] in {"mobile-02-right.png", "mobile-22-right.png"}:
        path = F / "b202-confirm-scroll-final" / row["screenshot"]
        assert sha(path.read_bytes()) == row["screenshotSha256"]
        assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
        bindings.append({"file": str(path.relative_to(F)), "sha256": row["screenshotSha256"]})
assert len(bindings) == 12
record["render"] = {
    "renderer": current["renderer"], "browser": full["browser"],
    "desktop": "All five revised articles actually inspected at1280px.",
    "mobile": "All five revised articles actually inspected at390px, plus both revised table ends.",
    "actualCurrentInspections": bindings,
    "unchangedArticlesCarriedForward": sorted(set(after) - changed),
    "carryoverBasis": "Identical raw article and GFM body hashes, identical local CSS, and round2's retained actual inspections. Other new captures are not represented as newly viewed.",
    "cssSha256": sha(new_css.encode("utf-8")), "observedFailures": [],
    "limits": "Browser evidence only, not Android, physical phone, font coverage, touch discovery or accessibility certification.",
}
(OUT / "scorecard.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                                    "utf-8", newline="\n")
print(json.dumps({"round": 3, "before": old["average"], "after": record["average"],
                  "freshInspections": len(bindings), "carriedForward": len(after) - len(changed)}))
