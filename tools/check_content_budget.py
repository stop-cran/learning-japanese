"""Check a complete publishable working tree against Android content budgets.

Per-file import limits, the combined listening-task media budget and export-ignore safety are
hard errors. The aggregate single-archive totals (retained, inflated, compressed, entries) only
protect pre-indexed APKs and the commit-ZIP fallback; exceeding them is reported as a warning
unless --strict-legacy is given. Indexed package limits are enforced by content_packages.py.
"""
from __future__ import annotations

import argparse
import io
import json
import subprocess
import zipfile
from pathlib import Path

# Legacy single-archive guards, below the pre-indexed Android importer's 64 MiB retained,
# 100 MiB inflated, 48 MiB downloaded and 20,000-entry limits.
MAX_RETAINED = 62 * 1024 * 1024
MAX_INFLATED = 80 * 1024 * 1024
MAX_COMPRESSED = 42 * 1024 * 1024
MAX_ENTRIES = 18_000
MAX_TASK_MEDIA = 20 * 1024 * 1024
CONTENT_FOLDERS = {
    "kanji", "words", "articles", "strokes", "counters", "grammar", "scenes", "listening", "audio",
    "curriculum", "listening-tasks", "task-audio", "task-images",
}


def check(root: Path, names: list[str], strict_legacy: bool = False) -> dict:
    retained = inflated = task_media = 0
    directories = {"repository/"}
    entries = []
    for name in sorted(set(names)):
        path = root / name
        if not path.is_file():
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"unsupported archive link/path: {name}")
        data = path.read_bytes()
        inflated += len(data)
        parts = name.split("/")
        directories.update("repository/" + "/".join(parts[:i]) + "/" for i in range(1, len(parts)))
        wanted = name == "manifest.json" or len(parts) == 2 and (
            parts[0] in CONTENT_FOLDERS or parts[0] == "images" and name.endswith(".webp"))
        if wanted:
            retained += len(data)
            limit = (150 * 1024 if parts[0] in {"images", "task-images"} else
                     512 * 1024 if parts[0] in {"audio", "task-audio"} else 2 * 1024 * 1024)
            if len(data) > limit:
                raise ValueError(f"{name}: exceeds per-file import limit {limit}")
            if parts[0] in {"task-audio", "task-images"}:
                task_media += len(data)
                if task_media > MAX_TASK_MEDIA:
                    raise ValueError("unique task audio/images exceed the combined 20 MiB budget")
        entries.append((name, data))
    warnings = []
    if retained > MAX_RETAINED or inflated > MAX_INFLATED:
        warnings.append("content exceeds retained/inflated archive headroom")
    if len(entries) + len(directories) > MAX_ENTRIES:
        warnings.append("content exceeds archive entry headroom")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for directory in sorted(directories):
            archive.writestr(directory, b"")
        for name, data in entries:
            archive.writestr(f"repository/{name}", data)
    compressed = buffer.tell()
    if compressed > MAX_COMPRESSED:
        warnings.append("content exceeds compressed archive headroom")
    if strict_legacy and warnings:
        raise ValueError("; ".join(warnings))
    return {"files": len(entries), "entries": len(entries) + len(directories),
            "retainedBytes": retained, "inflatedBytes": inflated, "localZipBytes": compressed,
            "listeningTaskMediaBytes": task_media, "legacyZipWarnings": warnings}


def archive_names(root: Path) -> list[str]:
    names = subprocess.check_output(
        ["git", "ls-files", "-c", "-o", "--exclude-standard", "-z", "--",
         ":(exclude,attr:export-ignore)"], cwd=root,
    ).decode("utf-8").split("\0")
    names = [name for name in names if name]
    manifest_path = root / "manifest.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        required = {"manifest.json"} | {
            name for section in manifest.values() if isinstance(section, dict) for name in section
        }
        missing = required - set(names)
        if missing:
            raise ValueError(f"export-ignore hides {len(missing)} manifest/runtime file(s): "
                             f"{', '.join(sorted(missing)[:5])}")
    return names


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--strict-legacy", action="store_true",
                        help="fail instead of warning when the legacy single-archive guards are exceeded")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    result = check(root, archive_names(root), strict_legacy=args.strict_legacy)
    print(result)
    for warning in result["legacyZipWarnings"]:
        # GitHub Actions annotation; pre-indexed APKs and the ZIP fallback keep their last content.
        print(f"::warning title=Legacy ZIP guard::{warning}; pre-indexed APKs and the commit-ZIP "
              "fallback cannot import this revision")


if __name__ == "__main__":
    main()
