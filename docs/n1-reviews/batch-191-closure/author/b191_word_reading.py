"""Apply the exact-string reading port with a separate external answer inventory."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b173_word_reading_proof.py").read_text("utf-8")
source = source.replace("b173", "b191").replace("batch-173", "batch-191")
source = source.replace('if word == "措置"', 'if word in ("詔", "世襲", "詠む")')
source = source.replace('native = files / "b172-native-Words.kt"',
                        'native = files / "b191-native-Words.kt"')
source = source.replace('nativeRevision": "7b547e97af1ed611681a2ae58f92f34ddc352f8e"',
                        'nativeRevision": json.loads((files / "b191-native-source.json").read_bytes())["revision"]')
needle = "\nrows, failures = [], []"
assert source.count(needle) == 1
source = source.replace(needle, r'''
external = ledger["sources"]["supplementalWordReadings"]
pinned_attested = attested
def accepted(word):
    return pinned_attested(word) | set(external.get(word, {}).get("readings", []))
attested = accepted
''' + needle)
source = source.replace(
    '"newTargets": rows,',
    '"supplementalAnswerInventory": external, '
    '"runtimeCacheUnmodified": True, '
    '"newTargets": rows,')
source = source.replace(
    "Reuses retained mutation, closeness, pool-predicate and pinned JMdict inventory functions.",
    "Reuses retained mutation, closeness and pool-predicate functions. The independent accepted-answer "
    "inventory combines the pinned JMdict family with recorded external alternatives; the native-model "
    "cache and selection algorithm are not modified.")
needle = '(files / "b191-word-reading-proof.json").write_text'
assert source.count(needle) == 1
source = source.replace(needle, r'''
manifest_bytes = (root / "manifest.json").read_bytes()
manifest = json.loads(manifest_bytes)
dirty = bool(subprocess.check_output(["git", "status", "--porcelain"]).strip())
for name, digest in manifest["files"].items():
    if name.startswith("words/") and name.endswith(".md"):
        assert hashlib.sha256((root / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == digest, name
record.update(
    snapshot=None if dirty else record["snapshot"],
    baseCommit=ledger["baseCommit"],
    uncommittedChangesIncluded=dirty,
    manifestSha256=hashlib.sha256(manifest_bytes).hexdigest(),
    contentVersion=manifest["contentVersion"],
    wordCorpusDigest=hashlib.sha256(json.dumps(
        {name: digest for name, digest in manifest["files"].items() if name.startswith("words/")},
        ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest(),
)
''' + needle)
start = source.index("print(json.dumps(")
source = source[:start] + '''print(json.dumps({"newTargets": len(rows), "sampledDraws": 100 * len(rows),
                  "reverseChecks": len(reverse), "problems": failures,
                  "supplementalAlternatives": external}, ensure_ascii=False))
assert not failures
'''
(files / "b191-word-reading-effective.py").write_text(source, "utf-8", newline="\n")
exec(compile(source, str(files / "b191-word-reading-effective.py"), "exec"))
