import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

import yaml


FILES = Path(__file__).parent
ROOT = Path.cwd()
OUT = FILES / "partner-notes-maintenance-e7c9cc7f"
SNAPSHOT = "03538fefe270c6328936dd84bc5e7b77213a0a9f"
BASE = "e7c9cc7f8b3d4b4bc819bec67b17c82b92bbe7d7"
CASES = {"価": "廉", "厳": "謹", "慮": "憂", "模": "擬", "独": "孤"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(path, revision=SNAPSHOT):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"])


def header(data):
    return yaml.safe_load(data.decode("utf-8").replace("\r\n", "\n").split("---\n", 2)[1])


def main():
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() == SNAPSHOT
    with (FILES.parent / "events.jsonl").open("rb") as stream:
        size = stream.seek(0, os.SEEK_END)
        start = max(0, size - 16 * 1024 * 1024)
        stream.seek(start)
        data = stream.read()
    lines = data.splitlines()[1:] if start else data.splitlines()
    matching = [
        json.loads(line) for line in lines
        if b'"e91391c2-ac76-4614-ae7e-c6141f41da5f"' in line
    ]
    exact = [event for event in matching if event.get("id") == "e91391c2-ac76-4614-ae7e-c6141f41da5f"]
    assert len(exact) == 1
    event = exact[0]
    assert event["type"] == "tool.execution_complete" and event["data"]["success"]
    content = event["data"]["result"]["content"]
    desktop = json.loads(content)
    assert len(desktop) == 5 and all(row["viewport"] == "desktop" for row in desktop)
    (OUT / "desktop-tool-results.json").write_text(content, encoding="utf-8", newline="\n")
    (OUT / "desktop-event-provenance.json").write_text(
        json.dumps({
            "eventId": event["id"], "timestamp": event["timestamp"],
            "toolCallId": event["data"]["toolCallId"],
            "contentSha256": sha(content.encode("utf-8")),
            "contentBytes": len(content.encode("utf-8")),
            "binaryResultsCount": len(event["data"]["result"]["binaryResultsForLlm"]),
        }, indent=2) + "\n", encoding="utf-8", newline="\n",
    )
    private = OUT / "desktop-tool-event-private.json"
    if private.exists():
        private.unlink()
    packet = OUT / "review-packet"
    packet.mkdir()
    documents = {}
    headers = {}
    for own, partner in CASES.items():
        path = f"kanji/{own}.md"
        article = git_blob(path)
        documents[path] = article
        documents[f"kanji/{partner}.md"] = git_blob(f"kanji/{partner}.md")
        common = article.decode("utf-8").split("\n## Common words\n", 1)[1].split("\n## ", 1)[0]
        for name in re.findall(r"\[[^\]]+\]\(\.\./words/([^()/]+\.md)\)", common):
            word_path = f"words/{name}"
            word_data = git_blob(word_path)
            fields = header(word_data)
            headers[word_path] = {"path": word_path, "sha256": sha(word_data), "metadata": fields}
            for char in set(fields["kanji"]) - {own}:
                partner_path = f"kanji/{char}.md"
                partner_data = git_blob(partner_path)
                headers[partner_path] = {
                    "path": partner_path, "sha256": sha(partner_data), "metadata": header(partner_data),
                }
            if partner in fields["kanji"]:
                documents[word_path] = word_data
    assert len(documents) == 15
    assert len(headers) == 43
    inventory = []
    for path, data in documents.items():
        target = packet.joinpath(*path.split("/"))
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)
        inventory.append({"path": path, "sha256": sha(data), "bytes": len(data)})
    (packet / "source-bindings.json").write_text(
        json.dumps({"snapshot": SNAPSHOT, "entries": list(headers.values())}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n",
    )
    diff = subprocess.check_output([
        "git", "-c", "core.quotepath=false", "diff", BASE, SNAPSHOT, "--",
        *[f"kanji/{char}.md" for char in CASES],
    ])
    (packet / "learner.diff").write_bytes(diff)
    manifest_diff = subprocess.check_output(["git", "diff", BASE, SNAPSHOT, "--", "manifest.json"])
    (packet / "manifest.diff").write_bytes(manifest_diff)
    for name in ["staged-binding.json", "render-inputs.json", "image-bindings.json"]:
        (packet / name).write_bytes((OUT / name).read_bytes())
    inventory += [
        {"path": p.name, "sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}
        for p in sorted(packet.iterdir()) if p.is_file()
    ]
    (packet / "inventory.json").write_text(
        json.dumps({
            "snapshot": SNAPSHOT, "base": BASE, "contentVersion": "bfa139fe001198bc",
            "scope": [f"kanji/{char}.md" for char in CASES],
            "fullDocuments": 15, "headerRecords": 43, "files": inventory,
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n",
    )
    print(json.dumps({
        "snapshot": SNAPSHOT, "fullDocuments": len(documents), "headerRecords": len(headers),
        "inventorySha256": sha((packet / "inventory.json").read_bytes()),
        "desktopEvent": event["id"],
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
