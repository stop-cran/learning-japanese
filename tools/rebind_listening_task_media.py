#!/usr/bin/env python3
"""Rebind verified, byte-identical listening media after vocabulary-only edits.

This command removes stale approval. Renewing publication authorization is a
separate, explicit review step; this tool cannot approve or synthesize media.
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import subprocess

import validate_listening as legacy
import validate_listening_tasks as tasks


def rebind(approved: dict, updated: dict, path: str, root: Path) -> dict:
    """Return a validated unapproved copy, refusing any non-vocabulary change."""
    contract = legacy if path.startswith("listening/") else tasks
    media_field, approval_field = ("audio", "audioReview") if contract is legacy else ("media", "approval")
    if not contract.validate_document(approved, path, root):
        raise ValueError("baseline must have a valid exact-output approval")
    if not isinstance(updated, dict):
        raise ValueError("updated task must be an object")
    before = {key: value for key, value in approved.items() if key != "vocabulary"}
    after = {key: value for key, value in updated.items() if key != "vocabulary"}
    if legacy.canonical_hash(before) != legacy.canonical_hash(after):
        raise ValueError("only vocabulary may differ from the approved baseline")
    if approved.get("vocabulary") == updated.get("vocabulary"):
        raise ValueError("vocabulary is unchanged; no rebind is needed")
    result = copy.deepcopy(updated)
    del result[approval_field]
    result[media_field]["contentSha256"] = contract.content_hash(result)
    contract.validate_document(result, path, root)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", help="Runtime package path, relative to --root")
    parser.add_argument("--baseline-ref", required=True, help="Git revision with the approved package")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        package = root / args.package
        if package.is_symlink() or not package.resolve().is_relative_to(root):
            raise ValueError("package must be a regular file inside the repository")
        relative = package.resolve().relative_to(root).as_posix()
        revision = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--verify", "--end-of-options",
             f"{args.baseline_ref}^{{commit}}"],
            check=True, capture_output=True, encoding="utf-8",
        ).stdout.strip()
        baseline = subprocess.run(
            ["git", "-C", str(root), "show", f"{revision}:{relative}"],
            check=True, capture_output=True, encoding="utf-8",
        ).stdout
        approved = json.loads(baseline)
        updated = json.loads(package.read_text(encoding="utf-8"))
        result = rebind(approved, updated, relative, root)
        package.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8", newline="\n")
        report = {"path": relative, "baselineCommit": revision,
                  "approval": "removed; separate explicit renewal required"}
        if relative.startswith("listening/"):
            report.update(previousContentSha256=legacy.content_hash(approved),
                          contentSha256=legacy.content_hash(result),
                          audioSha256=approved["audio"]["sha256"])
        else:
            report.update(previousMediaSha256=tasks.media_hash(approved["media"]),
                          contentSha256=tasks.content_hash(result),
                          mediaSha256=tasks.media_hash(result["media"]))
        print(json.dumps(report))
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        detail = exc.stderr.strip() if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        parser.exit(1, f"Rebind refused: {detail}\n")


if __name__ == "__main__":
    main()
