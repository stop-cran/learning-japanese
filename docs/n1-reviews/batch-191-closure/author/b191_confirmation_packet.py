"""Bind the two review corrections and fresh rendering to their signed commit."""
from pathlib import Path
import hashlib
import json
import subprocess

import yaml

files = Path(__file__).parent
initial = "fca8ad2e48d4a892fa5272d3510eb670d62a1e45"
current = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert current == "6addb7535f4eed4299e389316620d6cf31bc8fec"
assert not subprocess.check_output(["git", "status", "--porcelain"]).strip()
out = files / ("b191-confirmation-" + current[:12])
assert not out.exists(), out


def blob(ref, name):
    return subprocess.check_output(["git", "show", ref + ":" + name])


def sha(data):
    return hashlib.sha256(data).hexdigest()


before = json.loads(blob(initial, "manifest.json"))
after = json.loads(blob(current, "manifest.json"))
changed = [path for path in after["files"] if after["files"][path] != before["files"].get(path)]
assert set(changed) == {"kanji/朗.md", "words/託す.md"}
for field in set(before) | set(after):
    if field not in {"files", "contentVersion"}:
        assert before[field] == after[field], field
assert set(before["files"]) == set(after["files"])
payloads, bindings = {}, {}
for name in changed:
    old, new = blob(initial, name), blob(current, name)
    old_text = old.decode("utf-8").replace("\r\n", "\n")
    new_text = new.decode("utf-8").replace("\r\n", "\n")
    old_meta, new_meta = (yaml.safe_load(text.split("---", 2)[1]) for text in (old_text, new_text))
    if name.startswith("kanji/"):
        assert old_meta == new_meta
    else:
        assert new_meta["quiz_exclusions"] == old_meta["quiz_exclusions"] + ["送る"]
        assert {k: v for k, v in old_meta.items() if k != "quiz_exclusions"} == {
            k: v for k, v in new_meta.items() if k != "quiz_exclusions"
        }
        assert old_text.split("---", 2)[2] == new_text.split("---", 2)[2]
    assert sha(new_text.encode("utf-8")) == after["files"][name]
    bindings[name] = {
        "before": before["files"][name], "after": after["files"][name],
        "currentRawGitBlobSha256": sha(new),
    }
    payloads[name.replace("/", "-")] = "FILE " + name + "\n" + new_text
payloads["actual-diff.txt"] = subprocess.check_output([
    "git", "-c", "core.quotepath=false", "diff", "--unified=3", initial, current
]).decode("utf-8")
payloads["hash-bindings.json"] = json.dumps({
    "initialSnapshot": initial, "currentSnapshot": current,
    "beforeContentVersion": before["contentVersion"], "contentVersion": after["contentVersion"],
    "manifestSha256": sha(blob(current, "manifest.json")), "changedRuntimeArticles": bindings,
    "allOtherRuntimeHashEntriesUnchanged": True,
    "kanjiReadingAndPracticeMetadataUnchanged": True,
    "wordBodyUnchanged": True,
}, ensure_ascii=False, indent=2) + "\n"
payloads["grok-original-report.md"] = (files / "b191-review-runs/grok-initial-1.md").read_text("utf-8")
scroll = json.loads((files / "b191-scroll-review-correction/results.json").read_bytes())
assert scroll["contentVersion"] == after["contentVersion"]
scroll_rows = []
for row in scroll["records"]:
    assert row["returnedToStart"] and all(cell["fits"] for cell in row["after"]["lastColumn"])
    scroll_rows.append({
        "article": row["article"], "beforeLeft": row["before"]["left"],
        "afterLeft": row["after"]["left"], "maximum": row["after"]["max"],
        "allLastCellsFit": True, "returnedToStart": row["returnedToStart"],
        "screenshot": row["screenshot"], "sha256": row["screenshotSha256"],
    })
payloads["scroll-checks.json"] = json.dumps({
    "snapshot": current, "contentVersion": after["contentVersion"],
    "operation": scroll["operation"], "records": scroll_rows, "limits": scroll["limits"],
}, ensure_ascii=False, indent=1) + "\n"
preview = json.loads((files / "b191-preview/inventory.json").read_bytes())
lang_page = Path(next(row["page"] for row in preview["articles"] if row["article"] == "kanji/朗.md")).stem
payloads["snapshot.txt"] = (
    f"Initial reviewed snapshot: {initial}\nCurrent signed snapshot: {current}\n"
    f"Content version: {after['contentVersion']}\n"
    "Scope: same-facet confirmation of the complete two changed articles and actual four-file diff.\n"
    "The 27 new / 18 reused common sample in the initial packet remains the initial review record.\n"
    "Only kanji/朗.md and words/託す.md change runtime article hashes; manifest and source ledger are updated.\n"
    "朗's reading/practice metadata is unchanged. 託す gains only the direct 送る exclusion; its body is unchanged.\n"
    "grok-original-report.md preserves the original same-facet report. No other reviewer's report is included.\n"
    f"Current complete desktop/mobile captures: sibling b191-render-review-correction, including desktop-{lang_page}.png/mobile-{lang_page}.png for 朗.\n"
    "All 25 kanji tables were separately exercised with actual horizontal mouse-wheel input at 390px. "
    "Right edges and return to start are recorded in scroll-checks.json; real right-edge captures are in "
    "sibling b191-scroll-review-correction. This is browser-width evidence, not phone or touch-discovery acceptance.\n"
    "No new source reading, sense, dictionary-family count, JLPT placement or word identity is introduced by this correction.\n"
    "This packet is evidence for review, not a claim that the remaining semantic review or publication is complete.\n"
)
assert all(len(value.encode("utf-8")) <= 17000 for value in payloads.values())
out.mkdir()
for name, text in payloads.items():
    (out / name).write_text(text, "utf-8", newline="\n")
inventory = {
    name: {"bytes": len(text.encode("utf-8")), "lines": len(text.splitlines()),
           "sha256": sha(text.encode("utf-8"))}
    for name, text in payloads.items()
}
(out / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"snapshot": current, "payloads": len(payloads), "runtimeArticlesChanged": changed},
                 ensure_ascii=False))
