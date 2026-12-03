"""Losslessly bound the seven explicitly unfinished word-quiz reviews."""
from collections import defaultdict
from pathlib import Path
import hashlib
import io
import json
import re
import subprocess
import tarfile

import yaml

from b191_semantic_dossier import FIELDS, bind_title, group_vectors

files = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert head == "6addb7535f4eed4299e389316620d6cf31bc8fec"
wanted = {"胸襟", "襲う", "託す", "詐欺", "詐称", "詠む", "朗詠"}
out = files / ("b191-seven-" + head[:12])
assert not out.exists(), out
proof_path = files / "b191-meaning-regressions-review-correction.json"
proof = json.loads(proof_path.read_bytes())
assert proof["snapshot"] == head
rows = [row for row in proof["targets"] if row["target"] in wanted]
groups = group_vectors(rows)
assert {row["target"] for row in rows} == wanted
manifest = json.loads(subprocess.check_output(["git", "show", head + ":manifest.json"]))
cards, bodies, raw_titles = {}, {}, {}
archive = subprocess.check_output(["git", "archive", head, "words"])
with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
    for member in tar:
        if not member.isfile() or not member.name.endswith(".md"):
            continue
        data = tar.extractfile(member).read().replace(b"\r\n", b"\n")
        assert hashlib.sha256(data).hexdigest() == manifest["files"][member.name]
        text = data.decode("utf-8")
        header = text.split("---", 2)[1]
        meta = yaml.safe_load(header)
        raw = re.search(r"^title:\s*(.+)$", header, re.MULTILINE).group(1).strip()
        meta["title"] = raw[1:-1] if len(raw) >= 2 and raw[0] in "\"'" and raw[-1] == raw[0] else raw
        cards[meta["word"]] = meta
        raw_titles[meta["word"]] = raw
        if meta["word"] in wanted:
            bodies[meta["word"]] = text
documents = {f"article-{word}.md": "FILE words/" + word + ".md\n" + bodies[word]
             for word in sorted(wanted)}
notes = {}


def title(word, evidence):
    native = cards[word]["title"]
    if bind_title(evidence, native, raw_titles[word]):
        notes[word] = {"model": evidence, "native": native}
    return native


def emit(prefix, blocks):
    chunks, chunk = [], ""
    for block in blocks:
        assert len(block.encode("utf-8")) <= 15000
        if len((chunk + block).encode("utf-8")) > 15500:
            chunks.append(chunk)
            chunk = ""
        chunk += block
    if chunk:
        chunks.append(chunk)
    for index, content in enumerate(chunks, 1):
        documents[f"{prefix}-{index:02d}.txt"] = content


def bounded_group(header, lines):
    chunks, chunk = [], header
    for line in lines:
        if len((chunk + line).encode("utf-8")) > 14000:
            chunks.append(chunk)
            chunk = header + "(continued; same admission mapping)\n"
        chunk += line
    chunks.append(chunk)
    return chunks


forward_blocks = []
reconstructed = defaultdict(lambda: {field: set() for field in FIELDS})
for number, group in enumerate(groups, 1):
    header = f"\nFORWARD GROUP {number}; the mapping applies to EVERY listed label:\n"
    header += "".join(f"{field}: {', '.join(targets)}\n"
                      for field, targets in group["admissions"].items())
    lines = []
    for label in group["labels"]:
        native = title(label["word"], label["title"])
        suffix = f' | original model label: {label["title"]}' if native != label["title"] else ""
        lines.append(f'{label["word"]} | {native}{suffix}\n')
        for field, targets in group["admissions"].items():
            for target in targets:
                reconstructed[target][field].add((label["word"], label["title"]))
    forward_blocks.extend(bounded_group(header, lines))
for row in rows:
    for field in FIELDS:
        assert reconstructed[row["target"]][field] == {
            (item["word"], item["title"]) for item in row[field]
        }
emit("forward", forward_blocks)

gate_path = files / "b191-gates-review-correction/word_quiz.txt"
gate = gate_path.read_text("utf-8-sig")
section = gate.split("### meaning quizzes: 2254 (target, drawable listed word) pairs\n", 1)[1]
section = section.split("### reading quiz: 115 (target, drawable listed word) pairs\n", 1)[0]
pattern = re.compile(
    r'^  (\S+) \((.*?)\) "(.*?)"  shown for  (\S+) \((.*?)\) "(.*?)"'
    r'  \[score (\d+), (tie of \d+|above the last slot)\]$'
)
by_target, reverse_pairs = defaultdict(set), set()
total_reverse = 0
for line in section.splitlines():
    if not line.strip():
        continue
    match = pattern.fullmatch(line)
    assert match, line
    option, option_reading, option_title, target, reading, target_title, score, admission = match.groups()
    total_reverse += 1
    if option not in wanted:
        continue
    assert cards[option]["reading"] == option_reading and cards[target]["reading"] == reading
    title(option, option_title)
    title(target, target_title)
    by_target[target].add((option, int(score), admission))
    reverse_pairs.add((target, option, int(score), admission))
assert total_reverse == 2254
reverse_groups = defaultdict(list)
for target, admissions in by_target.items():
    reverse_groups[tuple(sorted(admissions))].append(target)
reverse_blocks, rebuilt = [], set()
for number, (admissions, targets) in enumerate(sorted(reverse_groups.items()), 1):
    header = f"\nREVERSE GROUP {number}; EVERY target below admits these new options in the printed model:\n"
    header += "".join(f'{word} | {cards[word]["title"]} | score={score}, {admission}\n'
                      for word, score, admission in admissions)
    reverse_blocks.extend(bounded_group(header, [
        f'{target} ({cards[target]["reading"]}) | {cards[target]["title"]}\n'
        for target in sorted(targets)
    ]))
    rebuilt.update((target, word, score, admission)
                   for target in targets for word, score, admission in admissions)
assert rebuilt == reverse_pairs
emit("reverse", reverse_blocks)

documents["reverse-readings-115.txt"] = (
    files / "b191-semantic-fca8ad2e48d4/reverse-word-reading-01.txt"
).read_text("utf-8")
meta_blocks = []
for word in sorted(wanted):
    meta = cards[word]
    incoming = {other for other, value in cards.items() if word in value.get("quiz_exclusions", [])}
    exclusions = incoming | set(meta.get("quiz_exclusions", []))
    meta_blocks.append(
        f'\nTARGET {word} | {meta["reading"]} | {meta["title"]}\n'
        + "curated: " + "; ".join(f'{key} | {cards[key]["title"]}'
                                 for key in meta.get("quiz_distractors", [])) + "\n"
        + "effective symmetric direct exclusions: "
        + "; ".join(f'{key} | {cards[key]["title"]}' for key in sorted(exclusions)) + "\n"
        + "vector field counts: "
        + ", ".join(f"{field}={len(reconstructed[word][field])}" for field in FIELDS) + "\n"
    )
emit("targets", meta_blocks)
documents["overview.txt"] = (
    f"Snapshot: {head}\nContent version: {manifest['contentVersion']}\n"
    "Scope: finish the seven explicitly UNVERIFIED word facets in the preceding GPT continuation, "
    "not repeat the 38 article verdicts it closed or the original 172-family source review.\n"
    "Seven targets: " + ", ".join(sorted(wanted)) + ".\n"
    "Every forward label and every corresponding reverse target/option/score/admission record is retained. "
    "The only selection is membership in the seven named target/option IDs; no lexical, keyword or semantic filter is used. "
    "Identical admission sets are grouped to avoid repeating the same labels. Read each header and every listed label together.\n"
    "Forward fields reconstruct exactly as sets from the current proof. "
    "All three delta/sample-outside fields are empty for these seven targets; that fact is not semantic clearance.\n"
    "Reverse groups reconstruct the exact subset of the full 2254 printed records in which one of these seven is the option. "
    "Printed tiers are still approximations, not exhaustive native draws. "
    "The separate 115-line reverse-reading record is included in full, without keyword triage.\n"
    "Read all seven complete articles, all forward and reverse payloads, and the 115 reading rows editorially; "
    "a digest, record count, keyword screen or programmatic read is not a substitute. "
    "Inspect actual comparator articles and applicable complete dictionary families where an ordinary secondary-sense "
    "overlap is plausible. Existing documents and the pinned archive remain available at the same authorized paths.\n"
    "This dossier is mechanically generated evidence, not a clean verdict or an instruction to manufacture a finding. "
    "Keep native/phone and arbitrary-pool limits distinct from this bounded editorial check.\n"
)
counts = {
    "wordTargets": len(wanted),
    "distinctForwardLabels": len({label["word"] for group in groups for label in group["labels"]}),
    "forwardGroups": len(groups),
    "reverseMeaningRecords": len(reverse_pairs),
    "distinctReverseTargets": len(by_target),
    "reverseGroups": len(reverse_groups),
    "reverseReadingRecords": 115,
}
documents["bindings.json"] = json.dumps({
    "snapshot": head, "contentVersion": manifest["contentVersion"], "counts": counts,
    "currentProofSha256": hashlib.sha256(proof_path.read_bytes()).hexdigest(),
    "currentPrintedAuditSha256": hashlib.sha256(gate_path.read_bytes()).hexdigest(),
    "forwardSetsReconstructedExactly": True, "reverseRecordsReconstructedExactly": True,
    "quoteOnlyTitleNotes": notes,
    "articleManifestHashes": {f"words/{word}.md": manifest["files"][f"words/{word}.md"]
                              for word in sorted(wanted)},
}, ensure_ascii=False, indent=2) + "\n"
for name, text in documents.items():
    assert len(text.encode("utf-8")) <= 17000, name
out.mkdir()
for name, text in documents.items():
    (out / name).write_text(text, "utf-8", newline="\n")
inventory = {
    name: {"bytes": len(text.encode("utf-8")), "lines": len(text.splitlines()),
           "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}
    for name, text in documents.items()
}
(out / "inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"snapshot": head, **counts, "payloads": len(documents),
                  "bytes": sum(row["bytes"] for row in inventory.values())}, ensure_ascii=False))
