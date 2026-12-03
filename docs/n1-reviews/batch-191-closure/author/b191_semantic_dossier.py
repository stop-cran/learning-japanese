"""Lossless presentation of B191's existing semantic-review evidence."""
from collections import defaultdict
from pathlib import Path
import hashlib
import io
import json
import re
import subprocess
import tarfile

import yaml

FIELDS = (
    "currentModeledTier", "newAtPrintedCutoff",
    "newSampledLabels", "sampledOutsidePrintedTier",
)


def bind_title(evidence, native, raw):
    if evidence == native:
        return False
    if (evidence == raw and len(raw) >= 2 and raw[0] in "\"'"
            and raw[-1] == raw[0] and raw[1:-1] == native):
        return True
    raise ValueError(f"Unexplained title mismatch: {evidence!r}, {native!r}, {raw!r}")


def group_vectors(rows):
    targets, titles, admissions = {}, {}, defaultdict(set)
    for row in rows:
        target = row["target"]
        vector = {field: row[field] for field in FIELDS}
        if target in targets and targets[target] != vector:
            raise ValueError(f"Conflicting vectors for {target}")
        targets[target] = vector
        for field, labels in vector.items():
            for label in labels:
                word, title = label["word"], label["title"]
                if word in titles and titles[word] != title:
                    raise ValueError(f"Conflicting titles for {word}")
                titles[word] = title
                admissions[word].add((field, target))
    grouped = defaultdict(list)
    for word, membership in admissions.items():
        grouped[tuple(sorted(membership))].append({"word": word, "title": titles[word]})
    result = []
    for membership, labels in sorted(grouped.items()):
        by_field = {}
        for field, target in membership:
            by_field.setdefault(field, []).append(target)
        result.append({
            "admissions": by_field,
            "labels": sorted(labels, key=lambda label: label["word"]),
        })
    return result


def build():
    files = Path(__file__).parent
    panel = json.loads((files / "b191-panel-state.json").read_bytes())
    snapshot = panel["snapshot"]
    output = files / ("b191-semantic-" + snapshot[:12])
    assert not output.exists(), output
    manifest = json.loads(subprocess.check_output(["git", "show", snapshot + ":manifest.json"]))
    source_names = [
        "b191-meaning-regressions.json", "b191-kanji-meaning-proof-bound.json",
        "b191-word-reading-proof.json", "b191-reverse-kanji.json",
        "b191-gates-corrected/word_quiz.txt",
    ]
    sources = {name: (files / name).read_bytes() for name in source_names}
    meaning = json.loads(sources[source_names[0]])
    kanji_proof = json.loads(sources[source_names[1]])
    reading = json.loads(sources[source_names[2]])
    reverse_kanji = json.loads(sources[source_names[3]])
    gate = sources[source_names[4]].decode("utf-8-sig").replace("\r\n", "\n")
    assert reading["contentVersion"] == manifest["contentVersion"]
    assert reading["manifestSha256"] == hashlib.sha256(
        subprocess.check_output(["git", "show", snapshot + ":manifest.json"])
    ).hexdigest()

    cards, raw_titles, title_notes = {}, {}, {}
    archive = subprocess.check_output(["git", "archive", snapshot, "kanji", "words"])
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        for member in tar:
            if not member.isfile() or not member.name.endswith(".md"):
                continue
            data = tar.extractfile(member).read().replace(b"\r\n", b"\n")
            assert hashlib.sha256(data).hexdigest() == manifest["files"][member.name]
            header = data.decode("utf-8").split("---", 2)[1]
            cards[member.name] = yaml.safe_load(header)
            title_fields = re.findall(r"^title:\s*(.+)$", header, re.MULTILINE)
            assert len(title_fields) == 1, member.name
            raw = title_fields[0].strip()
            raw_titles[member.name] = raw
            cards[member.name]["title"] = (
                raw[1:-1] if len(raw) >= 2 and raw[0] in "\"'" and raw[-1] == raw[0] else raw
            )

    def card(category, key):
        return cards[f"{category}/{key}.md"]

    def label(category, key):
        return f'{key} | {card(category, key)["title"]}'

    def word_title(word, evidence):
        native = card("words", word)["title"]
        raw = raw_titles[f"words/{word}.md"]
        if bind_title(evidence, native, raw):
            title_notes[word] = {
                "modelLabel": evidence, "nativeLabel": native, "rawHeaderValue": raw,
            }
        return native

    raw_classes, native_classes = defaultdict(set), defaultdict(set)
    for path, meta in cards.items():
        if path.startswith("words/"):
            raw_classes[raw_titles[path]].add(path)
            native_classes[meta["title"]].add(path)
    assert {frozenset(group) for group in raw_classes.values()} == {
        frozenset(group) for group in native_classes.values()
    }, "Title-unquoting changes an equality group; do not infer unchanged selection"

    documents = {}

    def emit(prefix, blocks):
        chunks, current = [], ""
        for block in blocks:
            block = block.rstrip() + "\n"
            parts = [block] if len(block.encode("utf-8")) <= 15000 else block.splitlines(keepends=True)
            for line in parts:
                assert len(line.encode("utf-8")) <= 15000, (prefix, "oversized line")
                if len((current + line).encode("utf-8")) > 15500:
                    chunks.append(current)
                    current = ""
                current += line
        if current:
            chunks.append(current)
        for number, content in enumerate(chunks, 1):
            documents[f"{prefix}-{number:02d}.txt"] = content

    groups = group_vectors(meaning["targets"])
    reconstructed = defaultdict(lambda: {field: set() for field in FIELDS})
    for group in groups:
        for field, targets in group["admissions"].items():
            for target in targets:
                reconstructed[target][field].update(
                    (item["word"], item["title"]) for item in group["labels"]
                )
    for row in meaning["targets"]:
        for field in FIELDS:
            expected = {(item["word"], item["title"]) for item in row[field]}
            assert reconstructed[row["target"]][field] == expected

    blocks = []
    for number, group in enumerate(groups, 1):
        header = f'\nGROUP {number}; admission mapping applies to EVERY following label:\n'
        header += "".join(f'{field}: {", ".join(targets)}\n'
                          for field, targets in group["admissions"].items())
        part = header
        for item in group["labels"]:
            native_title = word_title(item["word"], item["title"])
            note = f' | original model label: {item["title"]}' if native_title != item["title"] else ""
            line = f'{item["word"]} | {native_title}{note}\n'
            if len((part + line).encode("utf-8")) > 14000:
                blocks.append(part)
                part = header + "(continued; same admission mapping)\n"
            part += line
        blocks.append(part)
    emit("word-labels", blocks)

    targets = sorted(reconstructed)
    new_words = {Path(path).stem for path in panel["commonNewArticles"] if path.startswith("words/")}
    word_cards = {Path(path).stem: meta for path, meta in cards.items() if path.startswith("words/")}
    blocks = []
    for target in targets:
        meta = card("words", target)
        incoming = sorted(key for key, other in word_cards.items()
                          if target in other.get("quiz_exclusions", []))
        exclusions = sorted(set(meta.get("quiz_exclusions", [])) | set(incoming))
        blocks.append(
            f'\nTARGET {label("words", target)} | {meta["reading"]} | '
            f'{"NEW" if target in new_words else "EXISTING"}\n'
            + f'type={meta.get("type")} tags={meta.get("tags", [])} kanji={meta.get("kanji", [])}\n'
            + "curated: " + "; ".join(label("words", key) for key in meta.get("quiz_distractors", [])) + "\n"
            + "effective direct exclusions: " + "; ".join(label("words", key) for key in exclusions) + "\n"
            + "vector counts: " + ", ".join(f"{field}={len(reconstructed[target][field])}" for field in FIELDS)
        )
    emit("word-targets", blocks)

    pattern = re.compile(
        r'^  (\S+) \((.*?)\) "(.*?)"  shown for  (\S+) \((.*?)\) "(.*?)"'
        r'  \[score (\d+), (tie of \d+|above the last slot)\]$'
    )
    meaning_section = gate.split("### meaning quizzes: 2254 (target, drawable listed word) pairs\n", 1)[1]
    meaning_section, reading_section = meaning_section.split(
        "### reading quiz: 115 (target, drawable listed word) pairs\n", 1
    )
    reverse_groups = defaultdict(list)
    reverse_pairs = []
    for line in meaning_section.splitlines():
        if not line.strip():
            continue
        match = pattern.fullmatch(line)
        assert match, line
        option, option_reading, option_title, target, target_reading, target_title, score, admission = match.groups()
        assert word_title(option, option_title) == option_title
        native_title = word_title(target, target_title)
        assert card("words", option)["reading"] == option_reading
        assert card("words", target)["reading"] == target_reading
        reverse_groups[(option, option_title)].append(
            f'{target} ({target_reading}) | {native_title} | score={score}, {admission}'
            + (f' | original model label: {target_title}' if native_title != target_title else "")
        )
        reverse_pairs.append((target, option))
    assert len(reverse_pairs) == len(set(reverse_pairs)) == 2254
    emit("reverse-word-meaning", [
        f'\nNEW OPTION {option} | {title}\n' + "\n".join(lines)
        for (option, title), lines in reverse_groups.items()
    ])
    emit("reverse-word-reading", [
        "Unaltered older printed-model records; exact-string forward proof is separate.\n"
        + reading_section
    ])

    emit("direct-word-pairs", [
        "Direct pairs only, not transitive cliques. Both target directions are recorded below.\n",
        *[f'{label("words", left)} <-> {label("words", right)}'
          for left, right in meaning["pairs"]],
        "\nPartial fixtures: target | forbidden | before drawable | before wrong choices | "
        "after drawable | after wrong choices | deficit not restored\n",
        *[" | ".join(str(row[key]) for key in (
            "target", "forbidden", "beforeDrawable", "beforeWrongChoices",
            "afterDrawable", "afterWrongChoices", "excludedChoiceNotRestoredToFillSlots"
        )) for row in meaning["partialPoolChecks"]],
        "\nNamed pools are target, forbidden, camera and hotel. See the bound original for identical-title cases.\n",
        meaning["limits"],
    ])

    emit("kanji-meaning", [
        "Native-order Python-port samples, not exhaustive random reachability or native execution.\n",
        *[
            f'\nTARGET {label("kanji", row["target"])} | {row["samples"]} samples\n'
            + "curated: " + "; ".join(label("kanji", key) for key in card("kanji", row["target"]).get("distractors", [])) + "\n"
            + "observed wrong labels: " + "; ".join(
                f'{item["kanji"]} | {item["title"]}' for item in row["observedWrongOptions"]
            )
            for row in kanji_proof["fullPoolChecks"]
        ],
        "\nDirect pairs:\n",
        *[f'{label("kanji", left)} <-> {label("kanji", right)}'
          for left, right in kanji_proof["pairs"]],
        "\nAll partial fixtures, including neutral-target co-placement:\n",
        *[json.dumps(row, ensure_ascii=False, separators=(",", ":"))
          for row in kanji_proof["partialChecks"]],
    ])
    emit("reverse-kanji", [json.dumps(reverse_kanji, ensure_ascii=False, indent=1)])
    emit("word-reading", [
        reading["algorithm"] + "\n",
        "Supplemental accepted-answer inventory, separate from the unchanged runtime cache:\n"
        + json.dumps(reading["supplementalAnswerInventory"], ensure_ascii=False, indent=1),
        *[json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in reading["newTargets"]],
        "reverseAttestedChecks=" + json.dumps(reading["reverseAttestedChecks"], ensure_ascii=False),
        "problems=" + json.dumps(reading["problems"], ensure_ascii=False),
        reading["limits"],
    ])

    counts = {
        "wordTargets": len(targets), "newWordTargets": len(new_words),
        "distinctLabels": sum(len(group["labels"]) for group in groups),
        "labelAdmissionGroups": len(groups), "reverseMeaningPairs": len(reverse_pairs),
        "wordDirectPairs": len(meaning["pairs"]),
        "wordDirectionalPartialFixtures": len(meaning["partialPoolChecks"]),
        "kanjiMeaningSampleTargets": len(kanji_proof["fullPoolChecks"]),
        "kanjiDirectPairs": len(kanji_proof["pairs"]),
        "kanjiPartialFixtures": len(kanji_proof["partialChecks"]),
    }
    documents["title-bindings.txt"] = (
        "The retained audit front() keeps outer scalar quotes; the native reader removes them.\n"
        "The following original model labels are preserved explicitly alongside actual native labels.\n"
        "Every word title's equality group was compared across the complete committed corpus; "
        "unquoting changes no equality group, so this discrepancy changes labels, not distinct-title filtering.\n"
        "Source: https://github.com/stop-cran/kanji-cards-android/blob/"
        "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5/core/src/main/kotlin/io/github/stopcran/kanji/core/content/FrontMatter.kt"
        " (parseValue -> unquote; exact matching outer quotes only).\n"
        "Caller: https://github.com/stop-cran/kanji-cards-android/blob/"
        "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5/core/src/main/kotlin/io/github/stopcran/kanji/core/content/ContentParser.kt#L617-L628"
        " (parseWord passes the parsed title to WordArticle).\n"
        + json.dumps(title_notes, ensure_ascii=False, indent=2) + "\n"
    )
    documents["overview.txt"] = (
        f'Snapshot: {snapshot}\nBase: {panel["base"]}\n'
        f'Content version: {manifest["contentVersion"]}\n'
        "Purpose: finish the still-open semantic/quiz evidence review, not repeat closed source-coverage work.\n"
        "This mechanically regrouped dossier is NOT an independent review or publication approval.\n"
        "The original common packet is unchanged; all 45 common articles remain there.\n"
        "word-labels-* resolves every label inline and groups identical admission mappings. "
        "ALL 67 original vectors and ALL four evidence fields reconstruct exactly as sets. "
        "No semantic filter, new draw or model recalculation was used. Rank/order is not represented here.\n"
        "newAtPrintedCutoff, newSampledLabels and sampledOutsidePrintedTier remain distinct fields. "
        "A modeled tier or sample is not exhaustive native reachability; same-seed churn is not a new exposure.\n"
        "word-targets-* binds actual metadata and symmetric exclusions at this commit. "
        "reverse-word-meaning-* retains every older target/option/score/tier-size record, "
        "grouped by the newly added option. Reverse reading output is unaltered.\n"
        "direct-word-pairs-* and kanji-meaning-* include all partial fixtures. "
        "word-reading-* retains all exact-string outcomes, not only a summary of empty collisions.\n"
        "The original kanji proof mislabeled batch as 190. The separately replayed bound proof "
        "says 191; every other field equals the original. Original files and packet are preserved.\n"
        "title-bindings.txt discloses quote-only differences between the retained parser's labels and "
        "the pinned native reader. Original labels are not erased; the whole-word-corpus title-equality partition agrees.\n"
        "For a plausible semantic overlap, inspect the complete actual card and applicable complete dictionary family. "
        "Different titles and passes from mechanical tools do not settle ordinary secondary senses.\n"
        "No claim of arbitrary-future-pool safety, native execution or phone acceptance.\n"
        + json.dumps(counts, ensure_ascii=False, indent=2) + "\n"
    )
    for name, content in documents.items():
        assert len(content.encode("utf-8")) <= 15500, name
    output.mkdir()
    for name, content in documents.items():
        (output / name).write_text(content, "utf-8", newline="\n")
    inventory = {
        "snapshot": snapshot, "base": panel["base"], "counts": counts,
        "sources": {name: hashlib.sha256(data).hexdigest() for name, data in sources.items()},
        "payloads": {
            name: {"bytes": len(content.encode("utf-8")),
                   "sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
                   "lines": len(content.splitlines())}
            for name, content in documents.items()
        },
        "setEqualityReconstructionVerified": True,
        "runtimeMetadataMatchedCommittedManifest": True,
        "quoteOnlyTitleDiscrepancies": title_notes,
        "wholeWordCorpusTitleEqualityPartitionUnchanged": True,
    }
    (output / "inventory.json").write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n"
    )
    print(json.dumps({
        "snapshot": snapshot, "counts": counts, "payloadFiles": len(documents),
        "payloadBytes": sum(len(value.encode("utf-8")) for value in documents.values()),
    }, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    build()
