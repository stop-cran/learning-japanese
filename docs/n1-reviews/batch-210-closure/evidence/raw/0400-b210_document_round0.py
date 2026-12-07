"""Bind the initial author rubric to actual first-draft text and measured checks."""
from pathlib import Path
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
OUT = F / "b210-document-round0.json"
assert not OUT.exists()
inventory = json.loads((F / "b210-draft-v1" / "inventory.json").read_bytes())
checks = json.loads((F / "b210-author-checks-v1" / "results.json").read_bytes())
assert checks["contentVersion"] == "3a0e90dc16ea15ec"
articles = sorted(n for n in inventory if n.endswith(".md"))
assert len(articles) == 18 and set(articles) == set(checks["articleBindings"])
new = {f"kanji/{c}.md" for c in "捷捺敦斐於"} | {
    f"words/{w}.md" for w in ("敏捷", "押捺", "斐然", "正義の名において")}
dimensions = ["Correctness", "Purpose and positioning", "Readability", "Structure",
              "Time to first success", "Completeness", "Scannability and visuals",
              "Economy", "Maintainability", "Consistency and accessibility"]
rows = []
for index, name in enumerate(articles):
    raw = (F / "b210-draft-v1").joinpath(*name.split("/")).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == inventory[name]["sha256"] == checks["articleBindings"][name]
    scores = [4, 5, 5, 5, 4, 4, 3, 4, 5, 4]
    limitations = ["Desktop and mobile captures have not yet been inspected; visual hard-check cap applied."]
    lint = checks["results"][f"readability-{index:02d}"]
    if lint["exitCode"]:
        scores[2] = 3
        if name in new:
            limitations.append("New 敏捷 prose contains the measured filler 'simply'; remove that word without changing the claim.")
        else:
            old = subprocess.check_output(["git", "show",
                "5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873:" + name]).decode()
            old_lines = [line.strip() for line in old.splitlines() if "simply" in line]
            assert old_lines and all(line in raw.decode() for line in old_lines)
            limitations.append("Whole-file lint finds unchanged baseline prose containing 'simply'. Keep this inherited finding explicit; do not broaden the retained-passage edit only to obtain a green full-file score.")
    if name in {"kanji/於.md", "words/正義の名において.md"}:
        scores[0] = 3
        limitations.append("The whole-expression/short-form rare-spelling policy distinction remains provisional. Exact source flags are known; absence of a full-entry flag is not frequency proof.")
    if name in {"words/敏捷.md", "words/斐然.md"}:
        scores[9] = 3
        limitations.append("Real Type probes reject the named neighboring words; whether each fits the complete visible clue remains an editorial question, not something passing MC exclusions establishes.")
    if name == "words/押捺.md":
        limitations.append("Real Type accepts written 押す as Alternative and おす as KanaOnly. Unimported synonymous 押印/捺印 are Wrong; the finite scoped declaration is not unrestricted dictionary-answer acceptance.")
    rows.append({
        "article": name, "sha256": digest,
        "scope": "Complete new article" if name in new else "Changed retained passages and direct interactions, not full prior-article certification",
        "scores": dict(zip(dimensions, scores)), "average": sum(scores) / len(scores),
        "targetMet": False, "limitations": limitations, "readabilityRun": lint,
        "evidence": {
            "Correctness": "Frozen arrays, exact spelling/reading restrictions, complete families and headed publisher entries; material provisional boundaries above are capped.",
            "Purpose and positioning": "H1 and the opening meaning paragraph identify the word or character and its relevant use.",
            "Readability": "Direct author read plus actual per-file plain-language lint; failures are not suppressed.",
            "Structure": "Canonical section order, reading rows and direct links; canonical validator returned zero errors.",
            "Time to first success": "Translated examples or linked reading examples support the learner task. These are not software-installation tutorials.",
            "Completeness": "All twenty frozen rows have dispositions; rare, alternate-spelling and mixed-expression boundaries are stated. One 斐然 example is explicitly a mention, not a second usage attestation.",
            "Scannability and visuals": "Headings and tables were read as text; viewport evidence is still missing.",
            "Economy": "Scoped examples and comparisons; necessary source/quiz qualifications cause some repeated reference language.",
            "Maintainability": "Stable IDs, pinned evidence, generated strokes and manifest, with unchanged retained metadata/hints.",
            "Consistency and accessibility": "Real bounded Kanji/Type and extracted Word selectors ran. Source identity, semantic judgment, interface behavior and future physical-device evidence remain distinct.",
        },
    })
OUT.write_text(json.dumps({
    "round": 0, "audience": "English-speaking learners recognizing N1 characters through source-backed vocabulary",
    "targetAverage": 4.5, "minimumDimension": 4, "kind": "Author rubric judgments, not independent review",
    "contentVersion": checks["contentVersion"], "manifestSha256": checks["manifestSha256"],
    "articles": rows, "render": {"desktop": "pending", "mobile": "pending"},
    "next": "Remove the measured filler from the new 敏捷 prose, preserve inherited-only findings, inspect both viewports and resolve the stated scoped questions before claiming acceptance.",
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Preserved 18 scoped round-zero scorecards, including three measured lint failures and pending visual/semantic checks.")
