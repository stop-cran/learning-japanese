"""Verify exact Git inputs, preserved metadata and captured native sources."""
from pathlib import Path
import hashlib
import io
import json
import struct
import subprocess
import sys
import yaml

F = Path(__file__).parent
sys.path.insert(0, str(Path.cwd() / "tools"))
from content_packages import manifest_entries

base = "0b071ffdd2aba7170dcf147d99d1d7ecdf17d482"
final = "997ddde7f05d2de8765e5b4a00e6e5f1abfb4ce2"
git = lambda *a, data=None: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *a], input=data)
sha = lambda b: hashlib.sha256(b).hexdigest()
assert git("rev-parse", "HEAD").decode().strip() == final
targets = {"words/搾る.md": "扌", "words/絞る.md": "糸"}
assert set(git("diff", "--name-only", base, final).decode().splitlines()) == set(targets) | {"manifest.json"}
header_rows = []
for p, cue in targets.items():
    raw = [git("show", r + ":" + p) for r in (base, final)]
    old, new = [yaml.safe_load(b.decode().replace("\r\n", "\n").split("---\n", 2)[1]) for b in raw]
    original_tags = old.pop("tags")
    assert new.pop("tags") == original_tags + [cue] and old == new
    header_rows.append({"article": p, "addedTag": cue, "allOtherFieldsPreserved": list(old),
                        "beforeSha256": sha(raw[0]), "afterSha256": sha(raw[1])})
native = json.loads((F / "issue73-actual-native-997ddde7f05d.json").read_bytes())
for stage, rev in (("before", base), ("after", final)):
    tree = [s.split(b"\t", 1) for s in git("ls-tree", "-r", "-z", rev, "--", "words").split(b"\0")
            if s.endswith(b".md")]
    stream = io.BytesIO(git("cat-file", "--batch", data=b"".join(meta.split()[2] + b"\n" for meta, _ in tree)))
    h = hashlib.sha256(struct.pack(">i", len(tree)))
    for meta, path in tree:
        oid, typ, size = stream.readline().split()
        assert oid == meta.split()[2] and typ == b"blob"
        body = stream.read(int(size))
        assert stream.read(1) == b"\n"
        for field in (path[6:-3], body):
            h.update(struct.pack(">i", len(field)))
            h.update(field)
    assert not stream.read() and len(tree) == native["wordArticles"]
    assert h.hexdigest() == native["inputs"][stage]["allWordInputSha256"]
source = F / "issue73-native-source-997ddde7f05d"
prov_raw = (source / "provenance.json").read_bytes()
assert sha(prov_raw) == "e94b8d66cbcdaeddea8353eb005d2ea491074bce22d5f6d68a502058434fcdba"
provenance = json.loads(prov_raw)
for name, digest in provenance["sha256"].items():
    assert sha((source / name).read_bytes()) == digest, name
old, new = [json.loads(git("show", r + ":manifest.json")) for r in (base, final)]
o, n = manifest_entries(old), manifest_entries(new)
assert o.keys() == n.keys() and {p for p in n if o[p] != n[p]} == set(targets)
for folder in ("kanji", "strokes", "articles", "docs"):
    assert git("rev-parse", base + ":" + folder) == git("rev-parse", final + ":" + folder)
result = {
    "base": base, "candidate": final, "contentVersion": new["contentVersion"],
    "manifestSha256": sha(git("show", final + ":manifest.json")),
    "runtimeManifestEntries": len(n), "newRuntimeFiles": 0, "removedRuntimeFiles": 0,
    "changedRuntimeFiles": sorted(targets), "headerChecks": header_rows,
    "wordArticlesPerSnapshot": native["wordArticles"],
    "bothCompleteNativeBinaryInputsVerifiedFromGit": True,
    "capturedNativeSourceAndResultHashesVerified": len(provenance["sha256"]),
    "preservedSubtrees": ["kanji", "strokes", "articles", "docs"],
    "limits": "Independent byte/input and metadata checks, not another native execution or linguistic review."
}
out = F / "issue73-integrity-997ddde7f05d.json"
assert not out.exists()
out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(result, ensure_ascii=False))
