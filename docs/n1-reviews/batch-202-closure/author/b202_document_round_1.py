"""Score the actual intermediate draft before replacing its unsupported publisher choice."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import subprocess
import sys

root, files = Path.cwd(), Path(__file__).parent
checker = Path(sys.argv[1])
subprocess.run([sys.executable, "-B", "-X", "utf8", str(files / "b202_readability.py"),
                str(checker), "pre-proverb"], check=True)
previous = json.loads((files / "b202-document-round-0" / "scorecard.json").read_bytes())
out = files / "b202-document-round-1"
out.mkdir(exist_ok=False)
bindings = []
for item in previous["files"]:
    name = item["path"]
    raw = root.joinpath(*name.split("/")).read_bytes()
    dest = out.joinpath(*name.split("/"))
    dest.parent.mkdir(exist_ok=True)
    dest.write_bytes(raw)
    bindings.append({"path": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
judgments = [
    (3, "The raw source/quiz diagnostics have bounded dispositions and real red-green witnesses; the named-publisher gap for the currently drafted 如露亦如電 article is still open."),
    (4.5, "The five bounded recognition uses and everyday-writing distinctions remain explicit."),
    (4.5, "Fresh complete-file readability checks pass. The retained prose edits remove filler and simplify the 亨通 explanation."),
    (5, "The required ordered sections and individual frozen-reading dispositions remain intact."),
    (4.5, "Two translated examples per new word and explicit attachment/attributive guidance support the stated recognition tasks, not unrestricted production."),
    (4, "All22 frozen readings and five selected keys are accounted for; source-publisher policy still prevents author acceptance."),
    (3, "All40 desktop/mobile full captures and14 table right edges at fd6c5c1e79032158 were viewed. The newly appended にわたって citation at e8f5260b85743f09 has not yet been rendered."),
    (4.5, "The retained simplifications remove process narration and filler without deleting the spelling, reading and register distinctions."),
    (4.5, "Pinned source records, baseline diagnostics and literal native cases are preserved; their final revised bindings remain to be refreshed."),
    (3, "The inspected earlier capture set is legible at both widths; final-version citation rendering and the primary-support revision remain pending."),
]
scores = [{"dimension": item["dimension"], "score": value, "evidence": evidence}
          for item, (value, evidence) in zip(previous["scores"], judgments)]
assert all(new["score"] >= old["score"] for new, old in zip(scores, previous["scores"]))
average = sum(row["score"] for row in scores) / len(scores)
assert average > previous["average"]
manifest = json.loads((root / "manifest.json").read_bytes())
assert manifest["contentVersion"] == "e8f5260b85743f09"
record = {
    **{key: previous[key] for key in ("schemaVersion", "batch", "baseCommit", "audience",
                                    "targetAverage", "minimumDimension")},
    "round": 1, "assessedAt": datetime.now(timezone.utc).isoformat(),
    "contentVersion": manifest["contentVersion"], "files": bindings,
    "scores": scores, "average": average, "decision": "keep; continue",
    "attempt": "Grouped author corrections since retained round0: simplify two word passages, add literal quiz safeguards and the exact Daijisen range/duration citation, and verify the earlier full render set.",
    "chronology": "Scored now from preserved round0 and the actual current files. No claim that intermediate individual edits had contemporaneous scorecards.",
    "status": "incomplete-draft",
    "render": {
        "inspectedContentVersion": "fd6c5c1e79032158",
        "desktop": "All20 full-page GitHub Markdown API/local-CSS Edge captures inspected at1280px.",
        "mobile": "All20 full-page390px captures and14 right-edge table captures inspected; no observed clipping, glyph or unreachable-column failure.",
        "currentVersionLimit": "One appended source citation still needs fresh rendering; header-only word exclusions do not alter the other rendered bodies.",
        "notClaimed": "Native Android, physical handset, font inventory or touch-gesture discovery.",
    },
    "readability": "b202-readability-pre-proverb.json",
    "review": "Author judgment only; no independent B202 reviewer has run.",
}
(out / "scorecard.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"round": 1, "average": average, "status": record["status"]}))
