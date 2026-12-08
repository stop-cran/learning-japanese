"""Report Japanese listening voice usage against tools/listening_voices.json.

Unknown voices are warnings, not validation errors, so existing approved recordings stay valid.
"""

from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
CATALOG = Path(__file__).resolve().parent / "listening_voices.json"
RUNTIME_DIRS = ("listening", "listening-tasks")


def load_catalog(path: Path = CATALOG) -> dict[str, dict]:
    return {entry["voice"]: entry for entry in json.loads(path.read_text(encoding="utf-8"))["voices"]}


def speaker_voices(root: Path = ROOT) -> list[tuple[str, str, str]]:
    """Return (relative path, speaker id, voice) for every runtime listening speaker."""
    found = []
    for directory in RUNTIME_DIRS:
        for path in sorted((root / directory).rglob("*.json")):
            try:
                document = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            speakers = document.get("speakers") if isinstance(document, dict) else None
            for speaker in speakers if isinstance(speakers, list) else []:
                if isinstance(speaker, dict) and isinstance(speaker.get("voice"), str):
                    found.append((path.relative_to(root).as_posix(), str(speaker.get("id")), speaker["voice"]))
    return found


def voice_warnings(root: Path = ROOT, catalog: dict[str, dict] | None = None) -> list[str]:
    catalog = load_catalog() if catalog is None else catalog
    return [f"warning: {rel}: speaker {speaker} uses {voice}, which is not in tools/listening_voices.json"
            for rel, speaker, voice in speaker_voices(root) if voice not in catalog]


def usage(root: Path = ROOT, catalog: dict[str, dict] | None = None) -> Counter:
    catalog = load_catalog() if catalog is None else catalog
    counts = Counter({voice: 0 for voice in catalog})
    counts.update(voice for _, _, voice in speaker_voices(root))
    return counts


def main() -> int:
    catalog = load_catalog()
    for message in voice_warnings(ROOT, catalog):
        print(message)
    print("Speaker entries per voice (runtime listening/ and listening-tasks/):")
    for voice, count in sorted(usage(ROOT, catalog).items(), key=lambda item: (item[1], item[0])):
        entry = catalog.get(voice, {})
        print(f"  {count:4d}  {voice}  {entry.get('gender', '?')}, {entry.get('perceivedAge', '?')}, {entry.get('tier', '?')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
