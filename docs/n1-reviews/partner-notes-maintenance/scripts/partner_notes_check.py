import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

import yaml


BASE = "e7c9cc7f8b3d4b4bc819bec67b17c82b92bbe7d7"
EXPECTED = {"価": "廉", "厳": "謹", "慮": "憂", "模": "擬", "独": "孤"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def blob(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"])


def text(data):
    return data.decode("utf-8").replace("\r\n", "\n")


def metadata(data):
    return yaml.safe_load(text(data).split("---\n", 2)[1])


def section(data, title):
    return text(data).split(f"\n## {title}\n", 1)[1].split("\n## ", 1)[0]


def first_note(data):
    return section(data, "Notes").strip().splitlines()[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["baseline", "candidate"])
    parser.add_argument("reference", type=Path)
    args = parser.parse_args()
    root = Path.cwd()
    out = Path(__file__).parent / "partner-notes-maintenance-e7c9cc7f"
    out.mkdir(exist_ok=True)
    reference = json.loads((args.reference / "candidate.json").read_text("utf-8"))
    assert sha((args.reference / "partner-notes.patch").read_bytes()) == reference["patchSha256"]
    assert {Path(c["article"]).stem: c["omittedPartner"] for c in reference["cases"]} == EXPECTED
    labels_before = {
        row["partner"]: row
        for row in json.loads(
            (args.reference / "label-and-readability-checks.json").read_text("utf-8")
        )["labelChecks"]
    }
    inputs = {}
    cases = []
    label_rows = []
    for case in reference["cases"]:
        path = case["article"]
        before = blob(path)
        current = root.joinpath(*path.split("/")).read_bytes()
        assert sha(before) == case["beforeSha256"], path
        assert first_note(before) == case["currentNote"], path
        expected = case["currentNote"] if args.stage == "baseline" else case["newNote"]
        assert first_note(current) == expected, path
        assert text(current) == text(before).replace(case["currentNote"], expected, 1), path
        assert metadata(current) == metadata(before), path
        assert section(current, "Common words") == section(before, "Common words"), path
        own = metadata(current)["kanji"]
        required = set()
        word_rows = []
        for name in re.findall(r"\[[^\]]+\]\(\.\./words/([^()/]+\.md)\)", section(current, "Common words")):
            word_path = f"words/{name}"
            word_data = blob(word_path)
            inputs[word_path] = word_data
            fields = metadata(word_data)
            required.update(set(fields["kanji"]) - {own})
            word_rows.append({
                "path": word_path, "sha256": sha(word_data),
                "word": fields["word"], "reading": fields["reading"], "kanji": fields["kanji"],
            })
        note = first_note(current)
        provided = set(re.findall(r"\[([^\]]+)\]\([^)]+\.md\)", note))
        assert not provided - required, path
        for partner in sorted(required):
            partner_path = f"kanji/{partner}.md"
            partner_data = blob(partner_path)
            inputs[partner_path] = partner_data
            title = metadata(partner_data)["title"]
            if partner in provided:
                assert f'[{partner}]({partner}.md), "{title},"' in note, (path, partner)
            old = labels_before[partner]
            assert old["title"] == title, (partner_path, "changed title")
            label_rows.append({
                "article": path, "partner": partner, "title": title,
                "sha256": sha(partner_data), "priorSha256": old["targetSha256"],
                "bodyChangedSinceReference": sha(partner_data) != old["targetSha256"],
            })
        missing = sorted(required - provided)
        assert missing == ([EXPECTED[own]] if args.stage == "baseline" else []), (path, missing)
        cases.append({
            "path": path, "baseRawSha256": sha(before), "workingRawSha256": sha(current),
            "workingLfSha256": sha(text(current).encode("utf-8")),
            "expectedCandidateRawSha256": case["afterSha256"],
            "metadataIdentical": True, "onlyNamedNoteChangedAfterLfNormalization": True,
            "commonWordsIdentical": True, "requiredPartners": sorted(required),
            "missing": missing, "wordEvidence": word_rows,
        })
    assert len(label_rows) == 21
    result = {
        "stage": args.stage, "base": BASE,
        "head": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "referenceBase": reference["base"], "patchSha256": reference["patchSha256"],
        "coveragePass": not any(c["missing"] for c in cases),
        "scope": "Five first Notes bullets only; no new dictionary, pronunciation or quiz claims",
        "cases": cases, "labels": label_rows,
        "limits": [
            "Metadata and unchanged-content comparisons normalize checkout CRLF; raw hashes are retained.",
            "Existing title labels and literal word membership are not a fresh whole-article linguistic review.",
            "Rendering, independent review and publication are separate evidence.",
        ],
    }
    with (out / f"{args.stage}.json").open("x", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")
    if args.stage == "baseline":
        (out / "baseline-notes.txt").write_text(
            "\n".join(case["currentNote"] for case in reference["cases"]) + "\n",
            encoding="utf-8", newline="\n",
        )
    else:
        (out / "candidate-notes.txt").write_text(
            "\n".join(case["newNote"] for case in reference["cases"]) + "\n",
            encoding="utf-8", newline="\n",
        )
    print(json.dumps({
        "stage": args.stage, "coveragePass": result["coveragePass"],
        "missing": {c["path"]: c["missing"] for c in cases},
        "labelsChecked": len(label_rows),
        "changedReferenceBodies": [r["partner"] for r in label_rows if r["bodyChangedSinceReference"]],
    }, ensure_ascii=False))
    return 0 if result["coveragePass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
