"""Archive completed initial reviews and prepare a bounded same-reviewer confirmation."""
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from b174_panel import PROFILES, chunks

ROOT = Path.cwd()
FILES = Path(__file__).parent
STATE = json.loads((FILES / "b174-panel-state.json").read_bytes())
PACKET = Path(STATE["packet"])
RUNS = FILES / "b174-review-runs"
CLOSURE = ROOT / "docs/n1-reviews/batch-174-closure"
CHANGED = {f"kanji/{w}.md" for w in "擁敢斗斤盛"} | {
    f"words/{w}.md" for w in ("旺盛", "擁護", "敢えて", "勇敢", "排斥", "斗", "斤", "昆虫")}


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


def write(path, text):
    assert not path.exists(), path
    path.write_text(text, "utf-8", newline="\n")


def preserve(source, destination):
    payload = source.read_bytes()
    if destination.exists():
        assert destination.read_bytes() == payload, destination
    else:
        destination.parent.mkdir(exist_ok=True, parents=True)
        destination.write_bytes(payload)


def evidence():
    last = ""
    for name, (model, _) in PROFILES.items():
        trace = json.loads((RUNS / f"{name}-initial-trace.json").read_bytes())
        assert trace["dispatchModels"] == trace["responseModels"] == [model]
        assert len(trace["completeSharedArticlesVerified"]) == 21
        assert trace["maxConcurrentToolCalls"] == trace["maxToolRequestsPerResponse"] == 1
        assert last < trace["firstCall"] <= trace["lastEvent"]
        last = trace["lastEvent"]
        for suffix in (".md", "-trace.json"):
            preserve(RUNS / f"{name}-initial{suffix}", CLOSURE / "reports" / f"{name}-initial{suffix}")
    for path in (FILES / "b174-gates-review-fixes").iterdir():
        preserve(path, CLOSURE / "author" / "review-fixes" / path.name)
    for name in ("b174-local-proofs.json", "b174-word-reading-proof.json",
                 "b174-reverse-kanji.json", "b174-meaning-regressions.json", "b174_confirmation.py"):
        preserve(FILES / name, CLOSURE / "author" / ("review-" + name))
    print("Archived three independent initial reports and their exact traces.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    changed = set(git("diff", "--name-only", STATE["snapshot"], head, "--", "kanji", "words").decode().splitlines())
    assert changed == CHANGED, changed
    assert not list(RUNS.glob("*-followup.jsonl"))
    write(RUNS / "followup-snapshot", head + "\n")
    chunks(PACKET, "confirm-articles", ["FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8") for name in sorted(CHANGED)])
    chunks(PACKET, "confirm-diff", git("diff", "--unified=3", STATE["snapshot"], head, "--", "kanji", "words").decode("utf-8").splitlines())
    comparisons = [f"kanji/{w}.md" for w in "唯雇升昆旺"]
    comparisons += [f"words/{w}.md" for w in ("健康", "警備", "必ずしも", "別に", "大して", "枚")]
    chunks(PACKET, "confirm-comparison", ["FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8") for name in comparisons])
    ids = {"1545740", "1180550", "1605850", "1212850"}
    for folder in ("b174-review-sources", "b174-quiz-comparison-sources"):
        ids.update(json.loads((FILES / folder / "selection.json").read_bytes())["entryIds"])
    entries = ET.fromstring(git("show", head + ":docs/n1-sources/batch-174-jmdict.xml"))
    chunks(PACKET, "confirm-families", [ET.tostring(entry, encoding="unicode") for entry in entries if entry.findtext("ent_seq") in ids])
    meaning = json.loads((FILES / "b174-meaning-regressions.json").read_bytes())
    records = [{key: value for key, value in meaning.items() if key != "targets"}]
    for row in meaning["targets"]:
        tier = row["currentModeledTier"]
        records.append({key: value for key, value in row.items() if key != "currentModeledTier"} | {
            "currentModeledTierCount": len(tier),
            "currentModeledTierSha256": hashlib.sha256(json.dumps(tier, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
            "fullTierArchive": "author/review-b174-meaning-regressions.json"})
    chunks(PACKET, "confirm-meaning", [json.dumps(row, ensure_ascii=False, indent=1) for row in records])
    manifest = json.loads((FILES / f"b174-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(PACKET, "confirm-manifest", [json.dumps({key: value}, ensure_ascii=False, indent=1)
                                       for key, value in manifest.items() if key != "changes"]
           + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source, target in (
        (CLOSURE / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (CLOSURE / "author/native-word-options.txt", "confirm-native-word-options.txt"),
        (FILES / "b174-local-proofs.json", "confirm-local-proofs.json"),
        (FILES / "b174-word-reading-proof.json", "confirm-word-reading-proof.json"),
        (FILES / "b174-gates-review-fixes/audit.txt", "confirm-batch-audit.json"),
    ):
        assert source.stat().st_size < 20000, source
        preserve(source, PACKET / target)
    exposure = (FILES / "b174-gates-review-fixes/reading_exposure.txt").read_text("utf-8")
    options = (FILES / "b174-gates-review-fixes/reading_options.txt").read_text("utf-8")
    chunks(PACKET, "confirm-reading-exposure", exposure.splitlines())
    chunks(PACKET, "confirm-reading-options", options.splitlines())
    ledger = json.loads(git("show", head + ":docs/n1-sources/batch-174-progress.json"))
    write(PACKET / "confirm-kanji-choice.json", json.dumps({
        "擁": ledger["quizAudit"]["擁"],
        "exclusions": next(row for row in ledger["kanjiQuizAudit"]["directExclusions"] if row["kanji"] == "擁")
    }, ensure_ascii=False, indent=2) + "\n")
    common = (
        f"Bounded confirmation of B174 revision {head}, against original snapshot {STATE['snapshot']}. "
        "Your original complete report is retained in this session. Read ALL confirm-articles-*.txt (13 changed articles), "
        "confirm-diff-*.txt and confirm-source-evidence.json. Review your original facet and scoped coverage in these passages, "
        "and reconcile your observations as resolved, partially resolved, unresolved, withdrawn or optional. "
        "No other reviewer reports are supplied; do not broaden to another full review. "
        "Keep supplied author source rechecks distinct from your own access. One tool call per response, serially; no edits, commands or delegation."
    )
    specific = {
        "claude": "Verify the modern negative explanation and exact Daijisen example on 敢えて. Reconcile 勇敢, 旺 and 昆 against the precise entry headings and short source clauses; Kanjipedia explicitly illustrates 昆's insect sense with 昆虫, not merely an uncontextualized gloss. No historical formation is asserted. The word-reading inventory is a collision check, not an added accepted answer. 排斥 now uses the attested foreign-made-goods object in an original passive sentence; do not universalize a ban on 提案 or passive から. Inspect complete comparison families as needed for the new meaning exclusions.",
        "gpt": "Read EVERY confirm-* file completely. Check 擁's 唯 replacement and 雇 exclusion against its source sense, reading pools and actual labels. Check all five new word pairs in both directions. The three negative-use pairs are controlled partial-pool guards, not claimed All-stack conflicts. Printed-tier membership is approximate; 必ずしも's two sampled outside-tier labels were already present before changes. 健康's newly sampled 倹約 was already in its tier. Verify links, 97-family source count, sense-2 allocation, exact manifest and unchanged identities/levels/readings. No new native execution is claimed.",
        "grok": "Check the modern-negative explanation and the scope of the historical warning, the precise spider-example wording and セイ curation. 十升's reading was not disproved; the example now uses the verified approximately-18-litre equivalence while retaining the ten-sho relation in prose. Review all revised passages for clarity regressions, without demanding unrelated extra senses or a whole table redesign."
    }
    for name in PROFILES:
        write(PACKET / f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
    inventory = {path.name: {"bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                 for path in sorted(PACKET.glob("confirm-*"))}
    assert all(row["bytes"] < 20000 for row in inventory.values())
    write(PACKET / "confirmation-inventory.json", json.dumps({"snapshot": head, "files": inventory}, indent=1) + "\n")
    print(json.dumps({"snapshot": head, "changedArticles": len(changed), "confirmationFiles": len(inventory)}))


if __name__ == "__main__":
    {"evidence": evidence, "packet": packet}[sys.argv[1]]()
