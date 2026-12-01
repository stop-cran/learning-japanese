"""Preserve correction evidence and build a bounded same-reviewer confirmation."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from b173_panel import PROFILES, chunks

ROOT = Path.cwd()
FILES = Path(__file__).parent
STATE = json.loads((FILES / "b173-panel-state.json").read_bytes())
PACKET = Path(STATE["packet"])
RUNS = FILES / "b173-review-runs"
CLOSURE = ROOT / "docs/n1-reviews/batch-173-closure"
CHANGED = {f"words/{w}.md" for w in ("搭乗", "搬送", "携帯", "控える", "控え", "摂る", "携える", "絞る")}


def write(path, text):
    assert not path.exists(), path
    path.write_text(text, "utf-8", newline="\n")


def preserve(source, destination):
    assert not destination.exists(), destination
    shutil.copyfile(source, destination)


def git(*args):
    return subprocess.check_output(["git", "-c", "core.quotepath=false", *args])


def evidence():
    author = CLOSURE / "author"
    for name in ("b173_review_update.py", "b173_review_sources.py", "b173_word_reading_proof.py",
                 "b173_meaning_regressions.py", "b173-meaning-regressions.json", "b173_confirmation.py"):
        preserve(FILES / name, author / name)
    preserve(FILES / "b173-word-reading-proof.json", author / "initial-supplemental-word-reading-proof.json")
    preserve(FILES / "b173-local-proofs.json", author / "review-local-proofs.json")
    shutil.copytree(FILES / "b173-review-sources", author / "review-comparison-sources")
    shutil.copytree(FILES / "b173-gates-review-fixes", author / "review-fixes")
    native = FILES / "b172-native-Words.kt"
    assert hashlib.sha256(native.read_bytes()).hexdigest() == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"
    lines = native.read_text("utf-8").splitlines()
    text = "SOURCE stop-cran/kanji-cards-android@7b547e97af1ed611681a2ae58f92f34ddc352f8e\n"
    text += "core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt\n"
    text += "\n".join(f"{i + 1}: {lines[i]}".rstrip() for i in [*range(168, 210), *range(255, 269)]) + "\n"
    write(author / "native-word-options.txt", text)
    record = {
        "initialSnapshot": STATE["snapshot"],
        "correctedArticles": sorted(CHANGED),
        "comparisonFamilies": {"added": 6, "total": 57, "pin": "continuation-20261201",
            "entryIds": ["1355270", "1443840", "1473140", "1590770", "2607630", "2827352"],
            "scope": "Complete families inspected, including obsolete はいだつ, separate suffix がわり and restricted こたえる. No support identity, selected sense or reading-key changes."},
        "directPairs": [["搭乗", "乗車"], ["搬送", "配達"], ["携帯", "電話"], ["控える", "こらえる"], ["控え", "代わり"]],
        "meaningEvidence": "Five exclusions added on the new cards only. Native select tests exclusions symmetrically against target and chosen options. Ten-direction regression includes all curated subsets at the retained cutoff and 2,000 before/after Python draws. No new printed-cutoff labels; only 配達's sampled union gains already-reachable 建設, construction/establishment, not delivery.",
        "vitaminTranslation": "English changed to a declarative to make the non-advice example unambiguous. This does not assert that Japanese plain forms can never function as instructions.",
        "reservePlayer": "The original report recognizes grammaticality and gives a low-confidence naturalness preference. A reserve player can wait for a match to start; no sentence change or required waiting-for-turn interpretation is established.",
        "carryingConstruction": "The direction explanation now names the actual second-example 訪ねてきた, not unattested segmentation of 携えてきた.",
        "squeezeLabel": {
            "change": "Explicit label precedes the existing 搾る lemon example on the reused 絞る page. No new lemon/絞 collocation is invented.",
            "checkedUrls": ["https://www.kanjipedia.jp/kotoba/0002576700", "https://www.weblio.jp/content/%E7%B5%9E%E3%82%8B"],
            "observations": "Actual Kanjipedia 搾る entry includes liquid/oil extraction, forced taking and scolding/training; example concerns olive oil. Actual Digital Daijisen joint 絞る/搾る entry separates wringing cloth and extracting liquid by pressure; inspected examples include milk/grapes. No lemon-specific 絞 attestation was obtained.",
            "limit": "Bounded author page observations, not reviewer fresh fetches or corpus frequency evidence."},
        "readingCutoff": "The original printed audit counts providers before used-string deduplication. Separate exact-string proof enumerates every initial generated pair, distinct corpus strings and every last-score tie; 17 targets, 1,700 sampled draws and one reverse attested check, zero problems. 措置 reaches いち when そうち has already been generated. Original incomplete output remains preserved.",
        "riyou": "Alleged 利用 label mismatch was not reproduced: actual article and gate both use 'use of a service or resource'; labels-* contains no standalone 利用 row (regex did not select that title), only mentions in exclusions. Reviewer is asked to withdraw or identify exact contrary evidence.",
        "limits": "Fifteen pre-existing lint errors and 31 surviving pre-existing warnings remain explicit; 27 new articles have none. Models/source inspection, not native execution, phone, native-speaker or whole-set acceptance. Review confirmation and publication remain pending."
    }
    write(author / "supplemental-evidence.json", json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print("Preserved bounded corrections, original reading proof and source evidence.")


def packet():
    head = git("rev-parse", "HEAD").decode().strip()
    assert not git("status", "--porcelain").strip()
    assert not list(RUNS.glob("*-followup.jsonl")), "Do not replace an already reviewed packet"
    changed = set(git("diff", "--name-only", STATE["snapshot"], head, "--", "kanji", "words").decode().splitlines())
    assert changed == CHANGED, changed
    snapshot_path = RUNS / "followup-snapshot"
    if snapshot_path.exists():
        assert snapshot_path.read_text("ascii").strip() == head
    else:
        write(snapshot_path, head + "\n")
    chunks(PACKET, "confirm-articles", [
        "FILE " + name + "\n" + git("show", head + ":" + name).decode("utf-8") for name in sorted(CHANGED)])
    diff = git("diff", "--unified=3", STATE["snapshot"], head, "--", "kanji", "words").decode("utf-8")
    chunks(PACKET, "confirm-diff", diff.splitlines())
    comparisons = ["乗車", "配達", "電話", "こらえる", "代わり", "利用"]
    chunks(PACKET, "confirm-comparison", [
        f"FILE words/{word}.md\n" + git("show", head + f":words/{word}.md").decode("utf-8") for word in comparisons])
    meaning = json.loads((FILES / "b173-meaning-regressions.json").read_bytes())
    bounded_meaning = []
    for row in meaning["targets"]:
        tier = row["currentModeledTier"]
        bounded_meaning.append({k: v for k, v in row.items() if k != "currentModeledTier"} | {
            "currentModeledTierCount": len(tier),
            "currentModeledTierSha256": hashlib.sha256(json.dumps(tier, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
            "fullTierArchive": "author/b173-meaning-regressions.json",
        })
    chunks(PACKET, "confirm-meaning", [json.dumps({k: v for k, v in meaning.items() if k != "targets"}, ensure_ascii=False, indent=1)]
           + [json.dumps(row, ensure_ascii=False, indent=1) for row in bounded_meaning])
    manifest = json.loads((FILES / f"b173-manifest-{head[:12]}.json").read_bytes())
    assert manifest["snapshot"] == head and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(PACKET, "confirm-manifest", [json.dumps({k: v for k, v in manifest.items() if k != "changes"}, ensure_ascii=False, indent=1)]
           + [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    for source, target in (
        (CLOSURE / "author/supplemental-evidence.json", "confirm-source-evidence.json"),
        (CLOSURE / "author/native-word-options.txt", "confirm-native-word-options.txt"),
        (FILES / "b173-review-sources/families.xml", "confirm-comparison-families.xml"),
        (FILES / "b173-word-reading-proof.json", "confirm-word-reading-proof.json"),
        (FILES / "b173_word_reading_proof.py", "confirm-word-reading-proof.py"),
        (FILES / "b173-gates-review-fixes/audit.txt", "confirm-batch-audit.json"),
    ):
        assert source.stat().st_size < 20000, source
        preserve(source, PACKET / target)
    common = (
        f"Bounded confirmation of B173 revision {head}, against original snapshot {STATE['snapshot']}. "
        "Your original complete report is retained in this session. Read ALL confirm-articles-*.txt (eight complete changed articles), "
        "confirm-diff-*.txt and confirm-source-evidence.json. Check your facet and scoped coverage in the revised passages and regressions. "
        "Reconcile your findings/optional points as resolved, partially resolved, unresolved, withdrawn or optional. "
        "Do not repeat the entire blind review or expand its scope. No other reviewers' reports are supplied. "
        "No edits, commands, delegation or unrelated directories. One tool call per response, serially."
    )
    specific = {
        "claude": "Read the complete new comparison families and existing comparison articles as needed for all five new semantic comparisons. Vitamin translation is declarative; do not universalize a ban on plain-form instructions. The reserve-player naturalness suggestion remains optional because waiting for a match to start is compatible with a reserve role; identify evidence if you disagree. 携える now explains actual 訪ねてきた. The alternate 搾る spelling is labeled before its example on 絞る. No new lemon/絞 collocation was added.",
        "gpt": "Read EVERY confirm-* file completely; each is below 20KB. Verify all five direct exclusions, both directions, relevant fallback changes and preserved labels/identities/reading selections. Inspect exact-string reading proof and native source: it includes 措置->いち when generated そうち is already used; distinguish Python modeling from native execution. Compare the alleged 利用 mismatch with the original labels/gate/article: author could not reproduce a standalone conflicting label. Withdraw that claim or identify exact contrary passage. Six additional full families make 57; 21 recorded reused edits still affect nine reused articles. Exact manifest evidence is local committed Git bytes, not future GitHub ZIP/package acceptance.",
        "grok": "Check the original minor 絞る finding: its existing alternate-spelling example now has an explicit label before the bullet. No lemon/絞 example is invented. Check all seven changed new-word explanations for clarity regressions. Optional omitted senses, source terminology and inline kana were not expanded. Do not equate supplied source observations with your own fresh web fetch."
    }
    for name in PROFILES:
        write(PACKET / f"{name}-followup-task.txt", common + "\n\n" + specific[name] + "\n")
    inventory = {p.name: {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                 for p in sorted(PACKET.glob("confirm-*"))}
    assert all(row["bytes"] < 20000 for row in inventory.values())
    write(PACKET / "confirmation-inventory.json", json.dumps({"snapshot": head, "files": inventory}, indent=1) + "\n")
    print(json.dumps({"snapshot": head, "changedArticles": len(changed), "confirmationFiles": len(inventory)}))


if __name__ == "__main__":
    {"evidence": evidence, "packet": packet}[sys.argv[1]]()
