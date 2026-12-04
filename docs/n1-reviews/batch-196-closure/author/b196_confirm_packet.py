"""Freeze the actual corrected delta and bounded evidence for original reviewers."""
import hashlib
import io
import json
import subprocess
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

f = Path(__file__).parent
before = "e153f59b6357bb07226ff50cff7ff4c9e723d236"
after = "9b8709dda7438272aade09b7ceab268fb994a261"
native_at = "51f39be87eefc9f30a5a7f344ad8a1f8bcf26cea"
git = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", "-c", "core.quotepath=false", *a])
sha = lambda b: hashlib.sha256(b).hexdigest()
j = lambda x: (json.dumps(x, ensure_ascii=False, indent=2) + "\n").encode()
assert git("rev-parse", "HEAD").decode().strip() == after
assert git("rev-parse", "HEAD^").decode().strip() == before
assert not git("status", "--porcelain").strip()
packet = f / ("b196-confirm-" + after[:12])
packet.mkdir(exist_ok=True)

def save(name, value):
    p = packet / name
    data = value.encode() if isinstance(value, str) else value
    if p.exists():
        assert p.read_bytes() == data, p
    else:
        p.write_bytes(data)

def chunks(prefix, text):
    parts, rows, size = [], [], 0
    for line in text.splitlines(keepends=True):
        if rows and (len(rows) >= 230 or size + len(line.encode()) > 16000):
            parts.append("".join(rows))
            rows, size = [], 0
        rows.append(line)
        size += len(line.encode())
    if rows:
        parts.append("".join(rows))
    for n, part in enumerate(parts, 1):
        save(f"{prefix}-{n:02}.txt", part)

paths = git("diff", "--name-only", before, after).decode().splitlines()
runtime = [p for p in paths if p.startswith(("kanji/", "words/"))]
assert len(paths) == 13 and len(runtime) == 8
manifest = json.loads(git("show", after + ":manifest.json"))
save("overview.txt",
     f"B196 bounded original-reviewer confirmation, not a fresh blind review.\n"
     f"Initial snapshot: {before}\nFinal candidate: {after}\n"
     f"Base: d63eadfadc0f2615c8266870c5c8a3d61ddf273f\n"
     f"ContentVersion: {manifest['contentVersion']}; committed content only; not published.\n"
     "Eight changed learner articles. Titles, readings, levels, IDs and kanji quiz headers unchanged.\n"
     "Only selector changes: add 要領 to 輪郭 exclusions; add 返却 to 還元 exclusions.\n"
     "Two complete comparison families added (128 total); unrelated suffix ID removed from 邸/やしき disposition only.\n"
     "Use your original report(s), actual diff and complete changed articles. Do not read other reviewers' reports.\n"
     "Retained kanji tests are input-bound, not newly executed. New word-meaning evidence includes exact-commit JVM runs.\n"
     "Raw legacy gates remain red: reading_options 1 problem; lint 24 errors and 69 warnings. See evidence-summary.\n"
     "One tool request per response; inspect each result before requesting the next. No parallel or batched calls.\n"
     "Report resolved/partial/unresolved/withdrawn/optional, regressions, separate facet/coverage verdicts and limits.\n"
     "Changed paths:\n" + "\n".join(paths) + "\n")
save("learner.diff", git("diff", "--no-color", "--unified=5", before, after, "--", *runtime))
chunks("articles", "\n".join("FILE " + p + "\n" + git("show", after + ":" + p).decode() for p in runtime))
chunks("source-delta", git("diff", "--no-color", "--unified=2", before, after, "--",
                          *[p for p in paths if p.startswith("docs/") and not p.endswith(".xml")]).decode())
entries = ET.fromstring(git("show", after + ":docs/n1-sources/batch-196-jmdict.xml"))
ids = {"1215130", "1555740", "1418410", "1512180", "1546850", "2862858", "2844238",
       "1605460", "2723660", "1323420"}
selected = [e for e in entries if e.findtext("ent_seq") in ids]
assert len(selected) == len(ids)
chunks("families", "\n".join(ET.tostring(e, encoding="unicode") for e in selected) + "\n")
save("destinations.txt", "\n".join("FILE " + p + "\n" + git("show", after + ":" + p).decode()
     for p in ["words/要領.md", "words/返却.md", "articles/kaeru-change-replace-and-return.md"]))

def headers(commit):
    with tarfile.open(fileobj=io.BytesIO(git("archive", commit, "--", "kanji", "words"))) as archive:
        return {m.name: archive.extractfile(m).read().decode().split("---", 2)[1]
                for m in archive if m.isfile() and m.name.endswith(".md")}

old_headers, new_headers = headers(native_at), headers(after)
assert old_headers.keys() == new_headers.keys()
kanji = [p for p in new_headers if p.startswith("kanji/")]
assert all(old_headers[p] == new_headers[p] for p in kanji)
changed_fields = {}
for p in new_headers:
    old, new = yaml.safe_load(old_headers[p]), yaml.safe_load(new_headers[p])
    if old != new:
        delta = {k: {"before": old.get(k), "after": new.get(k)}
                 for k in old.keys() | new.keys() if old.get(k) != new.get(k)}
        assert set(delta) == {"quiz_exclusions"}
        changed_fields[p] = delta
assert set(changed_fields) == {"words/輪郭.md", "words/還元.md"}
for p, addition in [("words/輪郭.md", "要領"), ("words/還元.md", "返却")]:
    delta = changed_fields[p]["quiz_exclusions"]
    assert addition not in delta["before"] and delta["after"].count(addition) == 1
    assert [v for v in delta["after"] if v != addition] == delta["before"]
binding = dict(snapshot=after, nativeExecutedAt=native_at, unchangedKanjiHeaders=len(kanji),
               unchangedWordReadingInputs=len(new_headers)-len(kanji),
               onlyChangedSelectorFields=changed_fields,
               nativeEvidence="b196-pinned-kanji-witnesses-51f39be8.json",
               nativeEvidenceSha256=sha((f/"b196-pinned-kanji-witnesses-51f39be8.json").read_bytes()),
               limits="Full committed header comparison. Kanji proof remains an execution at 51f39be8, bound through identical headers; not a new native run, arbitrary-pool guarantee or device evidence.")
save("selector-binding.json", j(binding))

meaning = json.loads((f / "b196-review-meaning-delta.json").read_bytes())
delta_rows = [{k: v for k, v in r.items() if k != "currentModeledTier"}
              for r in meaning["targets"] if r["newAtPrintedCutoff"] or r["removedAtPrintedCutoff"]
              or r["newSampledLabels"] or r["sampledOutsidePrintedTier"]]
summary = {k: v for k, v in meaning.items() if k not in ("targets", "pairs")}
summary.update(pairCount=len(meaning["pairs"]), targetCount=len(meaning["targets"]),
               changedOrOutsideApproximation=delta_rows,
               fullArtifact="b196-review-meaning-delta.json",
               fullArtifactSha256=sha((f/"b196-review-meaning-delta.json").read_bytes()))
save("meaning-delta.json", j(summary))
for source, target in [
    ("b196-native-meaning-full-partial-9b8709dd-actual.json", "native-meaning"),
    ("b196-native-meaning-import-9b8709dd.json", "native-import"),
    ("b196-review-word-reading-proof.json", "word-reading"),
]:
    chunks(target, (f / source).read_text("utf-8"))
for source in ["b196-review-source-audit.json", "b196-meta-delta-9b8709dda743.json",
               "b196-manifest-9b8709dda743.json", "b196-package-check-9b8709dda743.txt",
               "b196-review-pairs-green-9b8709dda743.txt"]:
    save(source, (f / source).read_bytes())
save("evidence-summary.txt",
     "Exact-base audit: 10 kanji, 14 new words, 19 changed reuses; 34 reciprocal pairs; 24 reading dispositions; 10 selected on and no selected kun; 128 complete source families.\n"
     "Validator 0 errors; manifest archive 11085 exact runtime hashes. Packages check builds twice, compares deterministic bytes and verifies the entire set: 11086 entries including manifest.json.\n"
     "Raw final gate results retained in b196-gates-confirmation. audit, quiz_safety, reading_exposure, meta_scan, word_quiz, budget and grammar exit0. reading_options exit1 (還/げん approximation); lint exit1 (24 errors/69 warnings).\n"
     "Lint errors: 18 obsolete schema checks (10 structure classifications, eight phonetic keys), six retained baseline reading-row omissions. 邪/じゃま array warning is not a request to change its intentional kana identity/empty array.\n"
     "Reading exposure: 0 production hits, 0 padded hits, five latent collisions, 0 non-name one-holder padded hits, one nanori-only control. Retained native 12 jobs/3226 questions ran at 51f39be8; selector-binding gives exact input equivalence, not new execution.\n"
     "Fresh word-reading model: 14 targets, 1400 sampled draws, no attested wrong key in modeled keys; no reverse relevant newly-offered keys. No arbitrary-pool guarantee.\n"
     "Meaning model: 75 targets, 77 pairs, 15000 before/after draws. No newly sampled label; only the two forbidden labels removed from printed cutoffs. The unchanged 払う outside-cutoff labels expose the printed approximation, not a new regression.\n"
     "Exact-commit Kotlin evidence: native-meaning chunks and native-import; two original full-pool forward witnesses and explicit six-word forward/reverse witnesses, both meaning directions, four distinct options retained; 512 other full-pool trials show no pair. Reverse full-pool probes were not witnesses. Read labels, not just pass counts.\n"
     "Fresh render: b196-render-confirmation/results.json, 43 articles/86 captures, zero overflow/table/image/local-anchor failures. Scroll: b196-scroll-confirmation/results.json, all 26 kanji tables reach right edge and return to start. Local Edge/GitHub Markdown, not Android or phone.\n"
     "Changed capture indices: 応06, 素11, 還14, 邪17, 郎19, 旦那33, 輪郭35, 還元36. Standard desktop-NN.png/mobile-NN.png; right edge mobile-NN-right.png. These are actual files in the render/scroll confirmation directories next to this packet.\n"
     "No release, immutable GitHub ZIP, device or native-speaker acceptance claimed. Historical #72 and #70 remain separate.\n")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                     "lines": len(p.read_text("utf-8-sig").splitlines())}
             for p in packet.iterdir() if p.is_file() and p.name != "inventory.json"}
save("inventory.json", j(inventory))
print(json.dumps({"packet": str(packet), "files": len(inventory), "learnerFiles": runtime,
                  "kanjiHeaders": len(kanji), "wordHeaders": len(new_headers)-len(kanji)}, ensure_ascii=False))
