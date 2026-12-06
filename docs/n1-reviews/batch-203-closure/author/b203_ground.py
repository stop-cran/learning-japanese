"""Capture B203 research inputs; no teaching selection or repository edits."""
from pathlib import Path
import gzip
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b203-research"
BASE = "32498175e80dfa17a5c3846d5a3c058bcd053bcd"
OLD = "e7c9cc7f8b3d4b4bc819bec67b17c82b92bbe7d7"
MEMBERS = "亮伊伍伶伽"
LOOKUP = Path(
    r"C:\Users\romanko\.copilot\session-state\08539ac5-45ce-40ef-908f-2cd9a0b6eda3"
    r"\files\name-use-lookup-b201-row-9"
)


def git(*args):
    return subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *args],
        cwd=ROOT,
    )


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(name, value):
    with (OUT / name).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


assert git("rev-parse", "HEAD").decode().strip() == BASE
assert git("rev-parse", "origin/main").decode().strip() == BASE
assert not git("status", "--porcelain").strip()
mode = sys.argv[1]

if mode == "init":
    assert not OUT.exists(), "Preserve an existing capture."
    expected = {
        "lookup-summary.json": "2fd25cdffb7fee886e4bde4e7e459586cd7f20bf162ef714c5ec46bfdf3cfae5",
        "name-use-lookup-from-row-9-candidates.json": "b0615189d444b341373295b6fb137f671d7b70a1b6bc0914ceadb60f29bc9557",
        "name-use-lookup-from-row-9-family-reuse-candidates.json": "ba8985b084113ad264a5e05bdd7778c003e8355ff5cfc699298ff2cb0ff92b4e",
        "name-use-lookup-from-row-9-selection-candidates.json": "8d5d603e28104892e33188350b28a5d4619472d37be990cc27fd5d15c4e42af7",
    }
    for name, digest in expected.items():
        assert sha((LOOKUP / name).read_bytes()) == digest, name
    lookup = json.loads((LOOKUP / "name-use-lookup-from-row-9-candidates.json").read_bytes())
    reuse = json.loads((LOOKUP / "name-use-lookup-from-row-9-family-reuse-candidates.json").read_bytes())
    assert lookup["baseCommit"] == reuse["baseCommit"] == OLD
    fixed = [
        "docs/n1-sources/source-index.json",
        "docs/n1-sources/baseline-word-candidates.json",
        "docs/n1-sources/kanjidic2-selected.xml",
        "docs/n1-sources/continuation-20261201-inputs.json",
    ]
    assert not git("diff", "--name-only", OLD, BASE, "--", *fixed).strip()
    pin = json.loads(git("show", BASE + ":" + fixed[-1]))[
        "inputs"]["n1-continuation-20261201-JMdict_e.gz"]
    compressed = (F / "n1-inputs" / "JMdict_e.gz").read_bytes()
    xml = gzip.decompress(compressed)
    assert (sha(compressed), len(compressed)) == (pin["sha256"], pin["bytes"])
    assert (sha(xml), len(xml)) == (pin["xmlSha256"], pin["xmlBytes"])
    assert lookup["dictionarySha256"] in (pin["sha256"], pin["xmlSha256"])
    delivered_file = F / "b202-verified-32498175e80d.json"
    delivered = json.loads(delivered_file.read_bytes())
    receipt = json.loads(Path(delivered["receipt"]).read_bytes())
    assert delivered["commit"] == receipt["commit"] == BASE
    assert receipt["verifiedRuntimeHashes"] == 11258
    assert receipt["manifestSha256"] == sha(git("show", BASE + ":manifest.json"))
    assert receipt["packages"]["verifiedPublicDownload"]
    assert receipt["packages"]["verifiedAfterUpload"]
    source = json.loads(git("show", BASE + ":" + fixed[0]))
    tracked = set(git("ls-tree", "-r", "--name-only", "-z", BASE).decode().split("\0"))
    pending = [row for row in source if row["statusAtFreeze"] == "pending"]
    remaining = [row for row in pending if row["article"] not in tracked]
    assert len(source) == 1232 and len(pending) == 1228 and len(remaining) == 190
    assert all(row["metadata"]["grade"] == "9" for row in remaining)
    window = remaining[:5]
    assert "".join(row["kanji"] for row in window) == MEMBERS
    assert [row["sourceRow"] for row in window] == [22, 28, 29, 35, 36]
    current_reuses = {}
    for ch in MEMBERS:
        for candidate in reuse["families"][ch]:
            for article in candidate["articles"]:
                raw = git("show", BASE + ":" + article)
                current_reuses[article] = {
                    "sha256": sha(raw),
                    "unchangedSinceLookup": raw == git("show", OLD + ":" + article),
                    "limits": "Candidate identity only; full article/spelling/sense inspection is required.",
                }
    OUT.mkdir()
    (OUT / "original-lookup").mkdir()
    for name in expected:
        shutil.copyfile(LOOKUP / name, OUT / "original-lookup" / name)
    shutil.copyfile(
        F / "b202-research" / "support-policy-original.json",
        OUT / "support-policy-original.json",
    )
    write_json("investigation-window.json", {
        "baseCommit": BASE,
        "lookupRows": window,
        "teachingSelected": [],
        "results": {ch: lookup["results"][ch] for ch in MEMBERS},
        "familyReuseCandidates": {ch: reuse["families"][ch] for ch in MEMBERS},
        "currentReuseBindings": current_reuses,
        "limits": "Discovery only. A compatible family or kana substring is not a verified character allocation.",
    })
    write_json("baseline-and-plan.json", {
        "baseCommit": BASE,
        "sourceRows": len(source),
        "frozenAdditions": len(pending),
        "delivered": len(pending) - len(remaining),
        "remaining": len(remaining),
        "remainingRows": remaining,
        "investigation": list(MEMBERS),
        "originalLookupBase": OLD,
        "originalLookupFiles": expected,
        "sourceBindings": {path: sha(git("show", BASE + ":" + path)) for path in fixed},
        "dictionaryGzipSha256": sha(compressed),
        "dictionaryXmlSha256": sha(xml),
        "acceptedDelivery": delivered,
        "acceptedDeliverySha256": sha(delivered_file.read_bytes()),
        "acceptedReceiptSha256": sha(Path(delivered["receipt"]).read_bytes()),
        "runtimeChangesSinceDiscovery": git(
            "diff", "--name-only", OLD, BASE, "--", "kanji", "words", "strokes"
        ).decode().splitlines(),
        "currentReuseBindings": current_reuses,
        "approach": "Continue the approved bounded source-row N1 workflow, with no format or product behavior change.",
        "rulings": [
            "Investigate five name-use rows, not a bulk batch: untagged and restricted uses need individual source/usefulness decisions.",
            "Prefer a verified existing article; otherwise select a useful unflagged pinned spelling, prioritizing the approved written tags.",
            "Preserve source ledgers, all review reports and immutable evidence. The N1 contract's three serial facets and confirmations supersede generic single-review/delete-workspace advice.",
            "Research scripts capture data, not linguistic acceptance. Product-code changes, if needed, require focused regression evidence.",
        ],
        "interfaces": [
            "Grounding -> authoring: exact source/family/spelling/reading/sense and existing-card bindings; no acceptance from candidate matching.",
            "Authoring -> review: one identified snapshot, full common learner sample, source access, actual labels and desktop/mobile captures.",
            "Review -> publication: resolved in-scope defects, verified model families/process scope, unchanged reviewed blobs or reviewed reconciliation.",
            "Publication -> next batch: signed fast-forward main, exact-SHA CI/ZIP/packages, durable receipt and issue checkpoint.",
        ],
    })
    print(json.dumps({"base": BASE, "delivered": 1038, "remaining": 190,
                      "investigation": list(MEMBERS), "teachingSelected": []}, ensure_ascii=False))
elif mode == "families":
    import n1lib

    assert not (OUT / "candidate-families.xml").exists()
    window = json.loads((OUT / "investigation-window.json").read_bytes())
    assert window["baseCommit"] == BASE
    data = n1lib.build_jmdict_cache()
    assert data["source_sha256"] == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
    forms = set("""亮察 亮闇 亮月 亮然 亮直 瀏亮 明亮 明瞭 諒察 理解 了解 了承 承知 推察 同情 思いやり 洞察
伊 日伊 伊語 駐伊 和伊 伊和 伊太利 伊太利亜 イタリア 彼 あの人
伍 伍つ 五 五つ いつ 伍長 伍する 伍す 落伍 落伍者 隊伍 卒伍 一伍一什
伶人 伶官 伶人草 俳優 役者 楽人 楽師 奏者 演奏家
伽 伽羅 伽藍 御伽 お伽 おとぎ 御伽話 御伽噺 お伽話 おとぎ話 伽藍堂 がらんどう
僧伽 僧伽藍摩 閼伽 伽草子 御伽草子 七堂伽藍 大伽藍 寺 寺院 仏堂 僧院 修道院""".split())
    ids, by_form = set(), {form: [] for form in sorted(forms)}
    for eid, entry in data["entries"].items():
        matched = forms.intersection(part[0] for part in entry["k"] + entry["r"])
        for form in matched:
            ids.add(eid)
            by_form[form].append(eid)
    ids = sorted(ids, key=int)
    sys.path.insert(0, str(ROOT / "tools"))
    from extract_n1_jmdict import extract, pinned_hash

    raw = extract((F / "n1-inputs" / "JMdict_e.gz").read_bytes(),
                  pinned_hash("continuation-20261201"), ids)
    (OUT / "candidate-families.xml").write_bytes(raw)
    parts, current, size = [], [], 0
    for entry in ET.fromstring(raw):
        text = ET.tostring(entry, encoding="unicode")
        length = len(text.encode("utf-8"))
        assert length < 16500
        if current and size + length > 16500:
            parts.append("\n".join(current))
            current, size = [], 0
        current.append(text)
        size += length
    if current:
        parts.append("\n".join(current))
    for number, text in enumerate(parts, 1):
        (OUT / f"families-{number:02}.txt").write_bytes(text.encode("utf-8"))
    write_json("candidate-selection.json", {
        "baseCommit": BASE,
        "pin": "continuation-20261201",
        "entryIds": ids,
        "requestedForms": by_form,
        "familiesSha256": sha(raw),
        "parts": len(parts),
        "limits": "Full family capture, not inspection or selection. Includes rejected and source-only alternatives.",
    })
    print(json.dumps({"families": len(ids), "parts": len(parts),
                      "formsAbsentFromPin": [form for form, values in by_form.items() if not values]},
                     ensure_ascii=False))
elif mode == "characters":
    output = OUT / "kanjipedia-readings.json"
    assert not output.exists()
    source = ROOT / "docs" / "n1-handoffs" / "2026-11-25" / "code" / "lean" / "kanjipedia.py"
    spec = importlib.util.spec_from_file_location("kanjipedia", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.CACHE = OUT / "kanjipedia-cache"
    module.main(["--json", str(output), MEMBERS])
else:
    raise ValueError(mode)
