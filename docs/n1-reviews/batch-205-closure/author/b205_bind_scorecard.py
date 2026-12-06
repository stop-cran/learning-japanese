from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess
import zipfile

F, ROOT = Path(__file__).parent, Path.cwd()
data = json.loads((F / "b205-author-scorecard-round0-input.json").read_bytes())
preview = json.loads((F / "b205-author-v3-preview" / "inventory.json").read_bytes())
manifest = json.loads((ROOT / "manifest.json").read_bytes())
assert manifest["contentVersion"] == preview["contentVersion"] == "e43c81ed1ef15980"
out = F / "b205-author-scorecard-round0.json"
archive = F / "b205-formal-round0-articles.zip"
assert not out.exists() and not archive.exists()
articles = {r["article"]: r for r in preview["articles"]}
with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as z:
    for row in data["articles"]:
        name = row["article"]
        raw = ROOT.joinpath(*name.split("/")).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        assert digest == articles[name]["rawSha256"]
        row.update({"rawSha256": digest, "runtimeSha256": manifest["files"][name],
                    "average": sum(row["scores"]) / 10, "minimum": min(row["scores"])})
        z.writestr(name, raw)
data.update({"recordedAt": datetime.now(timezone.utc).isoformat(),
             "head": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
             "uncommittedCandidateIncluded": True, "contentVersion": manifest["contentVersion"],
             "manifestSha256": hashlib.sha256((ROOT / "manifest.json").read_bytes()).hexdigest(),
             "articleArchiveSha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
             "previewInventorySha256": hashlib.sha256((F / "b205-author-v3-preview" / "inventory.json").read_bytes()).hexdigest(),
             "renderResultsSha256": hashlib.sha256((F / "b205-author-v3-render" / "results.json").read_bytes()).hexdigest(),
             "rightEdgeResultsSha256": hashlib.sha256((F / "b205-author-v3-table-edges" / "results.json").read_bytes()).hexdigest(),
             "detailCropInventorySha256": hashlib.sha256((F / "b205-author-v3-render-detail" / "inventory.json").read_bytes()).hexdigest()})
out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"articles": len(data["articles"]), "belowTarget": sum(r["minimum"] < 4 for r in data["articles"]),
                  "contentVersion": data["contentVersion"], "scorecardSha256": hashlib.sha256(out.read_bytes()).hexdigest()}))
