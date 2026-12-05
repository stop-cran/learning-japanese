"""Bind complete existing comparison articles for the B202 drafting pass."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path.cwd()
OUT = Path(__file__).parent / "b202-research" / "comparisons"
BASE = "301651e1f6b8dc9adce43fab0da206a3ec9a9089"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
assert not OUT.exists(), "Keep prior inspection packets unchanged."
OUT.mkdir()

kanji = "乏久入他池地旦宣恒赤交変京亭了是行往赴有在居及延伸張渡周遍圏域又再復更重且繰経滑順栄隆盛昌享"
words = ["これ", "また", "渡る", "行く", "求める", "神宮", "社", "ちょうど",
         "丁度", "ぴったり", "きっかり", "ずっと", "常に", "一帯", "全体",
         "全域", "一面", "栄える", "盛ん", "無常", "儚い", "稲妻"]
paths = [f"kanji/{c}.md" for c in dict.fromkeys(kanji)]
paths += [f"words/{w}.md" for w in words]
inventory, missing, parts = [], [], []
part = ""
for p in paths:
    path = ROOT.joinpath(*p.split("/"))
    if not path.exists():
        missing.append(p)
        continue
    raw = subprocess.check_output(["git", "show", f"{BASE}:{p}"])
    text = raw.decode("utf-8")
    assert path.read_bytes().replace(b"\r\n", b"\n") == raw.replace(b"\r\n", b"\n"), p
    framed = f"FILE {p}\n{raw.decode('utf-8')}\nEND {p}\n\n"
    if part and len((part + framed).encode("utf-8")) > 16500:
        parts.append(part)
        part = ""
    part += framed
    inventory.append({"path": p, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                      "gitCRLFLines": raw.count(b"\r\n")})
if part:
    parts.append(part)
part_records = []
for i, text in enumerate(parts, 1):
    p = OUT / f"articles-{i:02}.txt"
    raw = text.encode("utf-8")
    p.write_bytes(raw)
    part_records.append({"file": p.name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
(OUT / "inventory.json").write_text(json.dumps({
    "baseCommit": BASE, "articles": inventory, "missing": missing, "parts": part_records,
    "scope": "Author comparison candidates; inclusion is neither an exclusion decision nor review acceptance.",
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"articles": len(inventory), "missing": missing, "parts": part_records}, ensure_ascii=False, indent=2))
