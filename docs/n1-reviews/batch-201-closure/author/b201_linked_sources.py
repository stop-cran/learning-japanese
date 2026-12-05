"""Capture the two linked Kanjipedia word entries used for recognition."""
import hashlib
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

F = Path(__file__).parent
out = F / "b201-evidence" / "linked-words"
out.mkdir(exist_ok=True)
for form, number in [("騰がる", "0005250100"), ("騰る", "0005250500")]:
    path = out / f"{form}.html"
    receipt_path = out / f"{form}-receipt.json"
    url = f"https://www.kanjipedia.jp/kotoba/{number}"
    if path.exists() or receipt_path.exists():
        assert path.is_file() and receipt_path.is_file(), form
        receipt = json.loads(receipt_path.read_bytes())
        assert receipt["requestedUrl"] == url
        assert hashlib.sha256(path.read_bytes()).hexdigest() == receipt["sha256"]
        print(f"Verified existing capture: {form}")
        continue
    print(f"Fetching {form}: {url}", flush=True)
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        raw, resolved = response.read(), response.url
    assert form in raw.decode("utf-8"), form
    receipt = {
        "requestedUrl": url, "url": resolved, "form": form,
        "retrievedAt": datetime.now(timezone.utc).isoformat(),
        "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw),
        "inspection": "Captured; actual headed entry still to be read.",
        "rawPagePublished": False,
    }
    path.write_bytes(raw)
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
                            encoding="utf-8", newline="\n")
print("Two linked word-entry captures available; capture is not inspection.")
