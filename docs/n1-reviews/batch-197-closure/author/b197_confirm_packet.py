"""Bind the corrected B197 snapshot and freeze bounded confirmation evidence."""
import hashlib
import io
import json
import subprocess
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

f = Path(__file__).parent
before = "76d44067bd16201e0c3f82b95dd9c040790925aa"
after = "0b179ddb4f7031845972d83c7326d1be561b1b88"
base = "0b071ffdd2aba7170dcf147d99d1d7ecdf17d482"
git = lambda *a: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *a])
sha = lambda b: hashlib.sha256(b).hexdigest()
j = lambda x: (json.dumps(x, ensure_ascii=False, indent=2) + "\n").encode()
load = lambda name: json.loads((f / name).read_bytes())
assert git("rev-parse", "HEAD").decode().strip() == after
assert git("rev-parse", "HEAD^").decode().strip() == before
assert not git("status", "--porcelain").strip()
packet = f / ("b197-confirm-" + after[:12])
packet.mkdir(exist_ok=True)


def save(name, value):
    p = packet / name
    data = value.encode() if isinstance(value, str) else value
    if p.exists():
        assert p.read_bytes() == data, p
    else:
        p.write_bytes(data)


def chunks(prefix, text, whole_blocks=None):
    blocks = whole_blocks if whole_blocks is not None else text.splitlines(keepends=True)
    parts, rows, size = [], [], 0
    for block in blocks:
        assert len(block.encode()) <= 16500, (prefix, len(block.encode()))
        if rows and size + len(block.encode()) > 16500:
            parts.append("".join(rows))
            rows, size = [], 0
        rows.append(block)
        size += len(block.encode())
    if rows:
        parts.append("".join(rows))
    for n, part in enumerate(parts, 1):
        save(f"{prefix}-{n:02}.txt", part)


def articles(commit):
    with tarfile.open(fileobj=io.BytesIO(git("-c", "core.autocrlf=false", "archive", commit, "--", "kanji", "words"))) as ar:
        return {m.name: ar.extractfile(m).read()
                for m in ar if m.isfile() and m.name.endswith(".md")}


old, new = articles(before), articles(after)
assert old.keys() == new.keys()
changed_headers, changed_bodies = {}, []
for p in new:
    oh, ob = old[p].decode().split("---", 2)[1:]
    nh, nb = new[p].decode().split("---", 2)[1:]
    ov, nv = yaml.safe_load(oh), yaml.safe_load(nh)
    if ov != nv:
        delta = {k: {"before": ov.get(k), "after": nv.get(k)}
                 for k in ov.keys() | nv.keys() if ov.get(k) != nv.get(k)}
        assert set(delta) == {"quiz_exclusions"}, p
        changed_headers[p] = delta
    if ob != nb:
        changed_bodies.append(p)
assert len(changed_headers) == 7 and len(changed_bodies) == 8
paths = git("diff", "--name-only", before, after).decode().splitlines()
runtime = [p for p in paths if p.startswith(("kanji/", "words/"))]
assert len(paths) == 19 and len(runtime) == 14
manifest = json.loads(git("show", after + ":manifest.json"))
assert manifest["contentVersion"] == "457ee0351e52080b"
binding = dict(
    snapshot=after, initialSnapshot=before,
    kanjiArticles=sum(p.startswith("kanji/") for p in new),
    wordArticles=sum(p.startswith("words/") for p in new),
    onlyChangedHeaders=changed_headers, changedBodies=changed_bodies,
    unchangedReadingInputs=True, unchangedMembership=True,
    retainedReadingEvidence="b197-reading-caller-reachability.json",
    retainedReadingEvidenceSha256=sha((f / "b197-reading-caller-reachability.json").read_bytes()),
    limits="All committed headers compared. Every field except seven meaning quiz_exclusions is unchanged. "
           "Retained reading proofs and caller trace are input-bound to this revision, not rerun native or device evidence.")
save("selector-binding.json", j(binding))

integration = {r["article"]: r for r in load("b197-review-integration.json")["articles"]}
render_rows = []
for preview, rendered in [
    ("b197-review-prose-preview", "b197-review-prose-render-proposed"),
    ("b197-sakugo-preview", "b197-sakugo-render-f1"),
]:
    inv = load(preview + "/inventory.json")
    results = load(rendered + "/results.json")
    for row in inv["articles"]:
        p = row["article"]
        draft = (f / "b197-review-drafts" / Path(p).name).read_bytes()
        assert row["rawSha256"] == sha(draft)
        assert new[p] == draft.replace(b"\r\n", b"\n")
        assert integration[p]["afterSha256"] == sha(new[p])
        captures = [c for c in results["captures"] if c["article"] == p]
        assert {c["viewport"] for c in captures} == {"desktop", "mobile"}
        for c in captures:
            assert sha((f / rendered / c["screenshot"]).read_bytes()) == c["screenshotSha256"]
        render_rows.append(dict(
            article=p, committedSha256=sha(new[p]), draftSha256=sha(draft),
            normalizedCRLFCount=draft.count(b"\r\n"),
            preview=preview, result=rendered + "/results.json",
            screenshots=[str(Path(rendered) / c["screenshot"]) for c in captures]))
assert {r["article"] for r in render_rows} == set(changed_bodies)
initial_inv = {r["article"]: r for r in load("b197-preview/inventory.json")["articles"]}
unchanged_render = []
for p in runtime:
    if p in changed_bodies:
        continue
    assert old[p].decode().split("---", 2)[2] == new[p].decode().split("---", 2)[2]
    unchanged_render.append(dict(article=p, originalPage=initial_inv[p]["page"],
                                 unchangedBodySha256=sha(new[p].split(b"---", 2)[2])))
save("render-binding.json", j(dict(
    snapshot=after, changedBodies=render_rows, guardOnlyBodies=unchanged_render,
    originalRender="b197-render-labels-fixed/results.json",
    scrollEvidence="b197-review-prose-scroll/results.json",
    authorVisualInspection="All 16 changed-body full-page captures and all six new right-edge captures "
                           "were opened in the preceding writer segment; this binding rechecks bytes, not eyesight.",
    limits="The screenshots retain their explicit off-path/base-version labels. The now-committed article bytes "
           "match after disclosed CRLF normalization; no new native Android, phone or touch-discovery claim.")))

save("overview.txt",
     f"B197 original-reviewer confirmation, not a new blind review.\n"
     f"Initial snapshot: {before}\nCorrected candidate: {after}\nPublished base: {base}\n"
     f"ContentVersion: {manifest['contentVersion']}; local committed candidate, NOT published.\n"
     "14 complete changed articles; eight changed bodies; seven changed quiz_exclusions headers (one overlaps).\n"
     "All titles, readings, levels, IDs, curation, distractors and content membership remain unchanged.\n"
     "Nine direct safeguards added: five kanji pairs and four word pairs. Totals: 60 kanji / 67 word pairs.\n"
     "Two complete families added: 1378650 生じる and 1609650 感ずる. All original 119 families unchanged; now 121.\n"
     "Read ONLY your own original-<facet>.txt report, plus the complete articles and actual learner.diff.\n"
     "Do not consult other reviewers' reports or the author's scorecard. Initial reports/limitations remain preserved.\n"
     "Evidence-summary states raw red gates and qualifications. The packet inventory binds each file's exact bytes.\n"
     "One tool request per response; inspect every result before the next request. No parallel or batched tool calls.\n"
     "Reconcile your findings as resolved / partially resolved / unresolved / withdrawn / optional. Check regressions "
     "in changed passages, give a separate scoped-coverage verdict and precise limits. A narrow clean confirmation "
     "does not retroactively close an unreviewed facet.\n"
     "Required common reads: overview.txt, learner.diff, all articles-*.txt, your original report, selector-binding.json "
     "and evidence-summary.txt. Use the facet-specific evidence described below.\n"
     "Correctness: source-sakugo.json, complete source-family parts and source-delta; verify the replacement sentence "
     "as a constructed example using an attested collocation, not a claimed corpus quotation.\n"
     "Consistency: pair-regression-summary.json, meaning-delta.json, reading-caller-reachability.json, "
     "all native-callers parts and families; keep conditional custom-pool risks distinct from actual offered stacks.\n"
     "Comprehensibility: render-binding.json and actual desktop/mobile images for the eight changed bodies, plus "
     "the six right-edge captures. Header-only edits do not change the body renders.\n"
     "Changed paths:\n" + "\n".join(paths) + "\n")
save("learner.diff", git("diff", "--no-color", "--unified=5", before, after, "--", *runtime))
chunks("articles", "", [
    f"SNAPSHOT {after}\nFILE {p}\n" + new[p].decode() + "\n" for p in runtime])
for facet, report in [("correctness", 3), ("consistency", 3), ("comprehensibility", 1)]:
    save("original-" + facet + ".txt",
         (f / "b197-review-runs" / f"{facet}-report-{report}.md").read_bytes())

xmlpath = "docs/n1-sources/batch-197-jmdict.xml"
old_entries = {e.findtext("ent_seq"): e for e in ET.fromstring(git("show", before + ":" + xmlpath))}
new_entries = {e.findtext("ent_seq"): e for e in ET.fromstring(git("show", after + ":" + xmlpath))}
assert len(old_entries) == 119 and len(new_entries) == 121
assert new_entries.keys() - old_entries.keys() == {"1378650", "1609650"}
assert all(ET.tostring(e) == ET.tostring(new_entries[k]) for k, e in old_entries.items())
ids = ["1298420", "1378650", "1609650", "1282680"]
chunks("families", "", [ET.tostring(new_entries[k], encoding="unicode") + "\n" for k in ids])
sourcepaths = [p for p in paths if p.startswith("docs/") and not p.endswith(("progress.json", ".xml"))]
chunks("source-delta", git("diff", "--no-color", "--unified=2", before, after, "--", *sourcepaths).decode())
progress = {at: json.loads(git("show", at + ":docs/n1-sources/batch-197-progress.json"))
            for at in (before, after)}
chunks("source-accounting", j(dict(
    before={k: v for k, v in progress[before].items() if k != "reviewCorrections"},
    after={k: v for k, v in progress[after].items() if k != "reviewCorrections"},
    omitted="Only reviewCorrections is omitted here to avoid another facet's review rationale. "
            "The complete actual committed source delta remains in Git.")).decode())
save("source-sakugo.json", (f / "b197-review-source-sakugo.json").read_bytes())
save("reading-caller-reachability.json", (f / "b197-reading-caller-reachability.json").read_bytes())
caller_root = f / "b197-pool-callers-3944f78a8a81"
caller_evidence = load("b197-reading-caller-reachability.json")
blocks = []
for name in ["Padding.kt", "Stacks.kt", "ReadingData.kt", "SrsMapping.kt",
             "WordQuizViewModel.kt", "KanjiReadingViewModel.kt"]:
    raw = (caller_root / name).read_bytes()
    assert sha(raw) == caller_evidence["sourceFiles"][name]
    if name == "WordQuizViewModel.kt":
        sections = [(140, 200), (290, 320)]
    elif name == "KanjiReadingViewModel.kt":
        sections = [(90, 165)]
    else:
        sections = [(1, len(raw.decode().splitlines()))]
    for start, end in sections:
        text = "\n".join(f"{n}: {line}" for n, line in enumerate(raw.decode().splitlines(), 1)
                         if start <= n <= end)
        blocks.append(f"ANDROID {caller_evidence['androidSnapshot']}\nFILE {name} sha256={sha(raw)} "
                      f"lines={start}-{end}\n{text}\n\n")
chunks("native-callers", "", blocks)

regression = {}
for name in ["review-pairs-before", "review-pairs-corrected", "review-pairs-before-extra",
             "review-pairs-corrected-extra"]:
    data = load("b197-evidence/" + name + ".json")
    regression[name] = {k: v for k, v in data.items() if k not in ("partialChecks", "fullChecks")}
    regression[name].update(
        partialChecks=data["partialChecks"], fullChecks=data["fullChecks"],
        rawArtifact="b197-evidence/" + name + ".json",
        rawSha256=sha((f / "b197-evidence" / (name + ".json")).read_bytes()))
chunks("pair-regression", json.dumps(regression, ensure_ascii=False, indent=2) + "\n")
save("pair-regression-summary.json", j({
    name: {k: v for k, v in row.items() if k not in ("partialChecks", "fullChecks", "draftOverrides")}
          | {"partialCaseCount": len(row["partialChecks"]), "fullTargetCount": len(row["fullChecks"])}
    for name, row in regression.items()}))
delta = load("b197-review-meaning-delta.json")
save("meaning-delta.json", j({
    k: v for k, v in delta.items() if k != "targets"} | {
        "targets": [{k: v for k, v in row.items() if k != "currentModeledTier"}
                    for row in delta["targets"]],
        "completeArtifact": "b197-review-meaning-delta.json",
        "completeSha256": sha((f / "b197-review-meaning-delta.json").read_bytes())}))
kanji = load("b197-review-kanji-meaning-proof.json")
word = load("b197-review-meaning-regressions.json")
save("all-pair-summary.json", j({
    "kanji": {k: v for k, v in kanji.items() if k not in ("partialChecks", "fullPoolChecks")}
             | {"partialChecks": len(kanji["partialChecks"]), "fullPoolTargets": len(kanji["fullPoolChecks"])},
    "word": {k: v for k, v in word.items() if k not in ("targets", "partialPoolChecks")}
            | {"directionalTargets": len(word["targets"]),
               "partialChecks": len(word["partialPoolChecks"]),
               "outsidePrintedTierCounts": [
                   {"target": r["target"], "forbidden": r["forbidden"],
                    "count": len(r["sampledOutsidePrintedTier"])}
                   for r in word["targets"] if r["sampledOutsidePrintedTier"]]},
    "artifacts": {name: sha((f / name).read_bytes()) for name in [
        "b197-review-kanji-meaning-proof.json", "b197-review-meaning-regressions.json"]},
    "limits": "Counterfactual all-pair proofs remove new-card exclusions; they are not the actual initial snapshot. "
              "Use meaning-delta for the real four-edge word change. Neither Python sampling nor pair co-presence "
              "is semantic certification or native execution."}))
for name in ["b197-manifest-0b179ddb4f70.json", "b197-package-check-0b179ddb4f70.txt"]:
    save(name, (f / name).read_bytes())
save("raw-gates.json", j(load("b197-gates-review-0b179ddb/results.json")))
save("evidence-summary.txt",
     "Exact corrected candidate: 10 new kanji, 16 new words, 10 strokes, 15 reused edits; 32 reciprocal pairs; "
     "22 reading dispositions (14 selected/8 recognition-only); 121 complete dictionary families.\n"
     "Delivered totals have NOT advanced: 988/1228 additions and 240 remain. Candidate would leave230.\n"
     "Fresh validator:0 errors. Manifest11121 runtime hashes; exact base delta36 additions/15 modifications. "
     "Deterministic packages11122 entries including manifest,38855857 compressed bytes. No release/CI/remote ZIP claim.\n"
     "Fresh raw gates: audit0 quiz_safety0 reading_exposure0 reading_options1 lint1 meta_scan0 word_quiz0 budget0 grammar0.\n"
     "Raw lint25 errors/49 warnings:16 obsolete new schema/structure diagnostics,9 inherited errors,48 inherited warnings, "
     "one kana-primaryひどい alias warning. These raw failures are not relabeled passes.\n"
     "quiz_safety has five NONFATAL warnings: 酷–残,醸–致,鋼–刀,鋼–剣,錯–非 not listed in Notes. "
     "No extra teaching prose was inserted solely to appease that heuristic; exact guards and meanings are reviewed.\n"
     "Raw reading_options remains red for conservative錯/おく candidate-superset analysis. Exposure:0 production hits, "
     "0 padded hits,9 latent collisions,0 non-name one-holder hits,1 name-only control. Retained exact callers/pools "
     "do not expose the two conditional reading witnesses under complete content; see source excerpts and input binding.\n"
     "Fresh readability39/41; all26 new articles pass. Two inherited failures remain: 残 'simply',ひどい 'very'.\n"
     "Actual review-pair counterexamples: first18 partial cases/576 draws then9 cases/288 draws. All corrected guard "
     "co-presences disappear;352+160 full-pool draws retain three wrong choices. unsafeDraws is pair co-presence, "
     "not proof of semantic equivalence in both directions. F4/F6/F7 are forward meaning claims with symmetric guards.\n"
     "Fresh all-kanji proof:60 pairs,180 partial cases,36000 before/after partial draws,67 full targets/6700 draws. "
     "All-word proof and its exact counts/limitations are in all-pair-summary and the named full artifact.\n"
     "Actual four-word-edge delta:8 directional rows,1600 before/after draws; no newly modeled or newly sampled label. "
     "65 感ずる sampled labels outside printed approximation were already present before; no newly sampled delta. "
     "Printed tiers are not exhaustive exact reachability.\n"
     "The eight changed bodies match rendered drafts after explicit CRLF normalization. Both desktop/mobile full-page "
     "views and six right-edge views were visually inspected by the writer; confirmation reviewers must inspect their "
     "assigned images themselves. Guard-only bodies are identical to the initially rendered bodies. "
     "Captures retain their off-path/base-version label, so do not call them fresh committed-page renders.\n"
     "No new native/device/native-speaker evidence. Custom/incomplete pools or changed callers remain portability limits. "
     "#73 private repair is absent. Other facets' original reports must not be read.\n")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "bytes": p.stat().st_size,
                     "lines": len(p.read_text("utf-8-sig").splitlines())}
             for p in packet.iterdir() if p.is_file() and p.name != "inventory.json"}
save("inventory.json", j(inventory))
print(json.dumps(dict(packet=str(packet), files=len(inventory), changedArticles=runtime,
                      changedBodies=len(changed_bodies), changedHeaders=len(changed_headers),
                      largestFile=max((v["bytes"], k) for k, v in inventory.items())), ensure_ascii=False))
