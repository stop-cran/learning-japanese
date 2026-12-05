"""Verify the supported cue candidate, native replay and exact-content UI evidence."""
from pathlib import Path, PurePosixPath
import hashlib
import io
import json
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

F = Path(__file__).parent
BASE = "73eb93f96a7ff7ba9066bd473f1abccc828e457e"
REV = "1a6dd734e8ab53a38d227ee36e80af6098bbb155"
APP = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"
COORD = F.parents[1] / "08539ac5-45ce-40ef-908f-2cd9a0b6eda3" / "files"
OUT = F / ("issue73-supported-integrity-" + REV[:12])
sys.path.insert(0, str(Path.cwd() / "tools"))
from content_packages import manifest_entries

git = lambda *a, data=None: subprocess.check_output(
    ["git", "-c", "core.longpaths=true", "-c", "core.quotepath=false", *a], input=data)
sha = lambda b: hashlib.sha256(b).hexdigest()
blob = lambda rev, path: git("show", rev + ":" + path)
assert git("rev-parse", "HEAD").decode().strip() == REV
assert not git("status", "--porcelain")
OUT.mkdir(exist_ok=False)
targets = {"words/搾る.md": ("扌", "hand", "絞る"), "words/絞る.md": ("糸", "thread", "搾る")}
changed = set(git("diff", "--name-only", BASE, REV).decode().splitlines())
assert changed == set(targets) | {"tools/validate.py", "tools/test_validate.py",
                                  "docs/content-format.md", "manifest.json"}
header_checks = []
for path, (cue, component, other) in targets.items():
    old, new = (blob(rev, path) for rev in (BASE, REV))
    line = f"typing_hint: {cue}\n".encode()
    word = PurePosixPath(path).stem
    paragraph = (f"**Spelling cue:** {word[0]} has the {component} component {cue} on the left. "
                 f"A typing hint with {cue} asks for this spelling, not {other}.\n\n").encode()
    assert new.count(line) == new.count(paragraph) == 1
    assert new.replace(line, b"", 1).replace(paragraph, b"", 1) == old, path
    header_checks.append(dict(article=path, hint=cue, beforeSha256=sha(old), afterSha256=sha(new),
                             onlyHintDeclarationAndCueParagraphAdded=True,
                             allOtherMetadataAndBodyBytesPreserved=True))

native_path = F / "issue73-supported-native-1a6dd734.json"
native = json.loads(native_path.read_bytes())
assert native["androidRevision"] == APP
for stage, rev in (("before", BASE), ("after", REV)):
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
    assert native["inputs"][stage]["commit"] == rev

archive = F / "issue73-supported-native-1a6dd734.zip"
assert sha(archive.read_bytes()) == "3c330e6d2b3dafa468599d1268c10e2dafbd4d48b0f515e5ed2298c2cf3488e1"
with zipfile.ZipFile(archive) as z:
    provenance = json.loads(z.read("provenance.json"))
    assert len(z.namelist()) == len(set(z.namelist()))
    assert set(z.namelist()) == set(provenance["sha256"]) | {"provenance.json"}
    for name in z.namelist():
        path = PurePosixPath(name)
        assert not path.is_absolute() and ".." not in path.parts and "\\" not in name and ":" not in name
        raw = z.read(name)
        if name != "provenance.json":
            assert sha(raw) == provenance["sha256"][name], name
        target = OUT / "native-source" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    assert z.read("result/native-report.json") == native_path.read_bytes()
    for path, digest in native["sourceSha256"].items():
        assert sha(z.read("android/" + path)) == digest

native_cache = F / "issue73-supported-native-c253e650"
retrieved = []
for name in ("retrieval.json", "retrieval-02.json"):
    receipt = json.loads((native_cache / name).read_bytes())
    assert receipt["commit"] == APP
    for row in receipt["files"]:
        raw = (native_cache / row["path"]).read_bytes()
        assert len(raw) == row["bytes"] and sha(raw) == row["sha256"]
        assert hashlib.sha1(f"blob {len(raw)}".encode() + b"\0" + raw).hexdigest() == row["blob"]
        retrieved.append(row["path"])
assert len(retrieved) == len(set(retrieved))

coord_path = COORD / "issue73-compose-coordinator-verification.json"
coord_raw = coord_path.read_bytes()
assert sha(coord_raw) == "d7222b014e23079100c6b05eb7d2ebfb9c2cae6b947d4961de7779e5c867ca06"
coord = json.loads(coord_raw)
assert coord["appCommit"] == APP and coord["contentCommit"] == REV
compose = OUT / "compose"
compose.mkdir()
for name, digest in coord["artifactSha256"].items():
    path = Path(name)
    assert not path.is_absolute() and ".." not in path.parts
    raw = (COORD / "issue73-compose-acceptance-1a6dd734" / path).read_bytes()
    assert sha(raw) == digest, name
    dest = compose / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
for path in targets:
    assert (compose / "inputs" / PurePosixPath(path).name).read_bytes() == blob(REV, path)
for run, failures in (("final-green", 0), ("mutation", 2), ("leak-mutation", 2)):
    suite = ET.parse(compose / run / "TEST-io.github.stopcran.kanji.ui.ContentTypingHintAcceptanceTest.xml").getroot()
    assert tuple(int(suite.get(k)) for k in ("tests", "failures", "errors", "skipped")) == (7, failures, 0, 0)
(OUT / "compose-coordinator-verification.json").write_bytes(coord_raw)

old, new = (manifest_entries(json.loads(blob(rev, "manifest.json"))) for rev in (BASE, REV))
assert old.keys() == new.keys() and {p for p in new if old[p] != new[p]} == set(targets)
preserved = ["kanji", "strokes", "articles", "docs/n1-sources"]
for path in preserved:
    assert git("rev-parse", BASE + ":" + path) == git("rev-parse", REV + ":" + path)
gate_dir = F / ("issue73-gates-" + REV[:12])
gates = json.loads((gate_dir / "results.json").read_bytes())
assert gates["snapshot"] == REV and len(gates["gates"]) == 7
for row in gates["gates"]:
    assert row["exitCode"] == 0
    assert sha((gate_dir / (row["name"] + ".txt")).read_bytes()) == row["outputSha256"]
source_record = json.loads((F / "issue73-sources" / "source-record.json").read_bytes())
assert sha((F / "issue73-sources" / "jmdict-1594520.xml").read_bytes()) == source_record["family"]["sha256"]
doc = blob(REV, "docs/content-format.md").decode()
begin, end = doc.index("### Typing-only spelling hints"), doc.index("### Named scene catalogs")
(OUT / "contract-excerpt.txt").write_text(doc[begin:end], "utf-8", newline="\n")

result = dict(
    base=BASE, candidate=REV, appCommit=APP,
    contentVersion=json.loads(blob(REV, "manifest.json"))["contentVersion"],
    manifestSha256=sha(blob(REV, "manifest.json")), runtimeManifestEntries=len(new),
    newRuntimeFiles=0, removedRuntimeFiles=0, changedRuntimeFiles=sorted(targets),
    changedRepositoryFiles=sorted(changed), headerChecks=header_checks,
    wordArticlesPerSnapshot=native["wordArticles"], bothCompleteNativeInputsRecomputedFromGit=True,
    nativeReportSha256=sha(native_path.read_bytes()), nativeArchiveSha256=sha(archive.read_bytes()),
    verifiedCapturedHashes=len(provenance["sha256"]), verifiedNativeRetrievalFiles=len(retrieved),
    composeCoordinatorRecordSha256=sha(coord_raw), verifiedComposeArtifactHashes=len(coord["artifactSha256"]),
    composeCases={"final-green": [7, 0, 0, 0], "mutation": [7, 2, 0, 0], "leak-mutation": [7, 2, 0, 0]},
    preservedSubtrees=preserved, gatesVerified=len(gates["gates"]),
    renderRecovery="Initial working-tree byte guard rejected CRLF word files. Both normalize exactly to their Git blobs. The replacement renderer reads and hashes the committed Git blobs; no content bytes were edited.",
    limits=["This script verifies bytes, scope and recorded results, not a second native execution.",
            "The writer ran the JVM replay; the Android child ran Compose/Robolectric and the coordinator verified it.",
            "No handset, APK, learner, native-speaker or public-release acceptance is asserted."])
(OUT / "integrity.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps(result, ensure_ascii=False))
