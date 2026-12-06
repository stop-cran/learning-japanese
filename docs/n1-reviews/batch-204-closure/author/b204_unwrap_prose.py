"""Reflow only the twelve reviewed new articles; preserve their tokens and blocks."""
import hashlib
import json
import re
from pathlib import Path

ROOT, F = Path.cwd(), Path(__file__).parent
paths = [ROOT / "kanji" / f"{kanji}.md" for kanji in "佑倖倭偲匡叡"]
paths += [ROOT / "words" / f"{word}.md" for word in ("天佑", "射倖心", "倭人", "偲ぶ", "匡正", "叡知")]
receipt = F / "b204-prose-reflow-v1.json"
assert not receipt.exists()
records = []
for path in paths:
    raw = path.read_bytes()
    before = raw.decode("utf-8").replace("\r\n", "\n")
    head, body = before.split("---\n", 2)[1:]
    assert before.startswith("---\n") and "```" not in body and not re.search(r" {2,}\n", body)
    lines, pending = [], []

    def flush():
        if pending:
            lines.append(" ".join(line.strip() for line in pending))
            pending.clear()

    for line in body.splitlines():
        if not line.strip() or line.startswith(("#", "|")):
            flush()
            lines.append(line)
        elif line.startswith("- "):
            flush()
            pending.append(line)
        else:
            assert not line.startswith((">", "    ", "1. ")), (path, line)
            pending.append(line)
    flush()
    after = "---\n" + head + "---\n" + "\n".join(lines) + "\n"
    assert before.split() == after.split(), path
    assert before.split("---\n", 2)[:2] == after.split("---\n", 2)[:2], path
    assert len(before.split("\n\n")) == len(after.split("\n\n")), path
    path.write_text(after, "utf-8", newline="\n")
    records.append({
        "article": path.relative_to(ROOT).as_posix(),
        "beforeSha256": hashlib.sha256(raw).hexdigest(),
        "afterSha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "beforeLines": len(before.splitlines()), "afterLines": len(after.splitlines()),
        "sameWhitespaceSeparatedTokens": True, "sameFrontMatter": True, "sameBlankSeparatedBlocks": True,
    })
receipt.write_text(json.dumps({"scope": "Formatting after separately recorded review text edits; not a claim that the initial review text is unchanged.", "articles": records}, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print(json.dumps({"articles": len(records), "receipt": str(receipt)}))
