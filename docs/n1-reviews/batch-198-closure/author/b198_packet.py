"""Create a neutral shared sample for the three serial B198 facets."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b191_packet.py").read_text("utf-8").split("proof_names = ")[0]
source = source.replace("b191", "b198").replace("B191", "B198").replace("batch-191", "batch-198").replace('"191"', '"198"')
assert source.count("== 27 and len(reused) == 18") == 1
source = source.replace("== 27 and len(reused) == 18", "== 23 and len(reused) == 14")
assert source.count("len(entries) == 172") == 1
source = source.replace("len(entries) == 172", "len(entries) == 141")
source = source.replace('"meaningChoiceEvidence"}',
                        '"meaningChoiceEvidence", "postDraftInspection", "nameIllustrationEvidence", "supportSelection"}')
source = source.replace('documents("reused",',
                        'documents("common", ["FILE "+name+"\\n"+text(name) for name in new])\ndocuments("reused",')
exec(compile(source, str(files / "b198-packet-effective.py"), "exec"))

instructions = text(".github/copilot-instructions.md")
rubric = instructions.split("## Grammar exercises")[0]
rubric += "\n## Independent review and reconciliation\n" + instructions.split(
    "## Independent review and reconciliation", 1)[1].split("## Large card expansions")[0]
document("rubric", rubric)
document("format", text(".github/instructions/content-structure.instructions.md"))
document("content-contract", text("docs/content-format.md"))
bindings = {}
for name in new + reused:
    raw = blob(name)
    assert sha(raw.replace(b"\r\n", b"\n")) == manifest["files"][name]
    bindings[name] = {"rawGitBlobSha256": sha(raw), "canonicalManifestSha256": manifest["files"][name]}
json_document("article-bindings", {"snapshot": snapshot, "articles": bindings})
put("snapshot.txt", f"""B198 blind shared sample: {snapshot}
Base: {ledger['baseCommit']}
Content version: {manifest['contentVersion']}
Ten new kanji: 鍛 鎌 鎮 閑 閣 閥 閲 闘 阻 陛.
The common shared sample is all 23 new articles in common-*.txt, all 14 reused articles in reused-*.txt, and their actual edits in changed-*.txt. FILE headings give repository paths. Individual new article copies are identical alternatives to the common files, not extra scope.
Sources include 141 complete applicable dictionary families, complete baseline comparison articles, frozen source rows, external evidence, selected readings and exact mappings. Source observations are supplied evidence, not the reviewer's own fresh retrieval. A named lookup is not a request to adopt the author's conclusion.
Assess the assigned facet and scoped coverage separately, using CLEAN/NEEDS FIX/UNVERIFIED. Report specific defects with severity, file/lines, claim, learning impact, remedy, evidence and confidence. Keep optional suggestions and limits separate. Unassigned facets remain unreviewed. No finding quota. Follow rubric, format and content-contract.
The signed revision is local and not published. The accepted base accounts for 998 published additions; these ten remain candidates. 230 additions remain unpublished, including the ten in this sample. Frozen readings: 20 rows, 15 selected and five recognition-only; 28 required reciprocal pairs.
Read complete new/reused articles and applicable complete dictionary families/comparison articles for the assigned facet. The matching b198-mechanical-{snapshot[:12]} supplement supplies exact proofs, raw diagnostics, committed packaging and rendering evidence. Mechanical checks are not linguistic approval or native-speaker certification.
Report exact scope and unavailable evidence. Files are bounded to 17000 UTF-8 bytes except inventory.json. Complete any truncated read. Stop on denied access instead of trying an alternate reader or path. Do not consult other reviewers' reports or author adjudication. Keep tool calls serial.
""")
inventory = {p.name: {"sha256": sha(p.read_bytes()), "lines": len(p.read_text("utf-8").splitlines()),
                       "bytes": p.stat().st_size} for p in sorted(packet.iterdir())}
(packet / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
(files / "b198-panel-state.json").write_text(json.dumps({
    "snapshot": snapshot, "base": ledger["baseCommit"], "packet": str(packet),
    "commonNewArticles": new, "commonReusedArticles": reused,
    "comparisonArticles": sorted(comparisons), "packetFiles": len(inventory),
}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Snapshot", snapshot, "packet", packet, len(inventory), "files;", len(comparisons), "comparison articles")
