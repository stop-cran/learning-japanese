"""Compare the repository list subset with the pinned real native parser."""
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import sys

F, ROOT = Path(__file__).parent, Path.cwd()
sys.path.insert(0, str(ROOT / "tools"))
from validate import parse_android_header, valid_word_string_list

OUT = F / "b209-native-strict-list"
assert not OUT.exists()
OUT.mkdir()
sha = lambda raw: hashlib.sha256(raw).hexdigest()
encode = lambda value: (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
cases = [
    ("empty", "[]", [], True),
    ("blank", "[ ]", [], True),
    ("ordinary", "[惣菜, おかず]", ["惣菜", "おかず"], True),
    ("quoted-empty", "['']", [""], True),
    ("exponent", "[1e3]", None, False),
    ("quoted-exponent", "['1e3']", ["1e3"], True),
    ("apostrophe", "[A'B]", None, False),
    ("quoted-apostrophe", '["A\'B"]', ["A'B"], True),
    ("double-quote", '[A"B]', None, False),
    ("quoted-double-quote", """['A"B']""", ['A"B'], True),
    ("quoted-comma", "['C,D']", ["C,D"], False),
    ("trailing-comma", "[C,]", None, False),
    ("missing-item", "[C,,D]", None, False),
    ("unterminated-quote", "['C]", None, False),
    ("after-quote", "['C' tail]", None, False),
    ("repeated-quote", "['C''D']", None, False),
    ("escape", r'["\u0043"]', None, False),
    ("null", "[Null]", None, False),
    ("yes", "[YES]", None, False),
    ("quoted-yes", "['YES']", ["YES"], True),
    ("float", "[+.5e-2]", None, False),
    ("underscored-exponent", "[1_0e3]", None, False),
    ("hex", "[0xFF]", None, False),
    ("octal", "[0o17]", None, False),
    ("binary", "[-0b11]", None, False),
    ("nan", "[.NaN]", None, False),
    ("quoted-nan", "['.NaN']", [".NaN"], True),
    ("date-like", "[2026-1-1]", None, False),
    ("quoted-date-like", "['2026-1-1']", ["2026-1-1"], True),
    ("timestamp-like", "[2026-1-1T12:00]", None, False),
    ("brace", "[A{B]", None, False),
    ("quoted-brace", "['A{B']", ["A{B"], True),
    ("hash", "[A#B]", None, False),
    ("quoted-hash", "['A#B']", ["A#B"], True),
    ("unicode-case", "[.İnf]", [".İnf"], True),
    ("kotlin-whitespace", "[\u00a0C\u00a0]", ["C"], True),
]
inputs = OUT / "cases.tsv"
inputs.write_text("".join(
    f"{key}\t{base64.b64encode(raw.encode()).decode()}\n"
    for key, raw, _, _ in cases), encoding="utf-8")
source = OUT / "N1StrictStringList.kt"
source.write_text("""import io.github.stopcran.kanji.core.content.FrontMatter
import java.io.File
import java.util.Base64

fun main(args: Array<String>) {
    File(args.single()).readLines(Charsets.UTF_8).forEach { line ->
        val parts = line.split('\\t')
        val raw = String(Base64.getDecoder().decode(parts[1]), Charsets.UTF_8)
        val result = FrontMatter.parseStringList(raw)
        val values = result?.joinToString(",") {
            Base64.getEncoder().encodeToString(it.toByteArray(Charsets.UTF_8))
        } ?: ""
        println("${parts[0]}\\t${result?.size ?: -1}\\t$values")
    }
}
""", encoding="utf-8")
command = json.loads((F / "b209-native-type-review-corrected-v1" /
                      "compile-command.json").read_bytes())
classpath = command[command.index("-classpath") + 1]
core, stdlib = [Path(name) for name in classpath.split(";")]
assert sha(core.read_bytes()) == "bd178c1a06a38d54da3d7babbefe17e67269a2fa5178e9f12c088c91480ce7a0"
jar = OUT / "harness.jar"
command[command.index("-d") + 1] = str(jar)
command[-1] = str(source)
(OUT / "compile-command.json").write_bytes(encode(command))
compiled = subprocess.run(command, capture_output=True)
(OUT / "compile-stdout.txt").write_bytes(compiled.stdout)
(OUT / "compile-stderr.txt").write_bytes(compiled.stderr)
assert compiled.returncode == 0, compiled.stderr.decode("utf-8", "replace")
run = [command[0], "-cp", f"{jar};{classpath}", "N1StrictStringListKt", str(inputs)]
(OUT / "run-command.json").write_bytes(encode(run))
result = subprocess.run(run, capture_output=True)
(OUT / "stdout.tsv").write_bytes(result.stdout)
(OUT / "stderr.txt").write_bytes(result.stderr)
assert result.returncode == 0, result.stderr.decode("utf-8", "replace")
native = {}
for line in result.stdout.decode("utf-8").splitlines():
    key, size, data = line.split("\t")
    size = int(size)
    values = None if size < 0 else (
        [base64.b64decode(value).decode() for value in data.split(",")] if size else [])
    assert values is None or len(values) == size
    assert key not in native
    native[key] = values
assert len(native) == len(cases)
rows = []
for key, raw, expected, accepted in cases:
    actual = native[key]
    assert actual == expected, (key, actual, expected)
    observed = valid_word_string_list(raw)
    assert observed == accepted, (key, observed, accepted)
    if observed:
        assert actual is not None
        assert parse_android_header("value: " + raw)["value"] == actual
    rows.append({"id": key, "raw": raw, "nativeValues": actual,
                 "repositoryStringSyntaxAccepted": observed,
                 "expectedNativeValues": expected, "expectedRepositoryAcceptance": accepted})
report = {
    "headAtExecution": subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip(),
    "workingTreeChangesAtExecution": subprocess.check_output(
        ["git", "diff", "--name-only"]).decode().splitlines(),
    "androidRevision": "fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20",
    "coreJarSha256": sha(core.read_bytes()), "stdlibSha256": sha(stdlib.read_bytes()),
    "sourceFiles": {name: sha((ROOT / name).read_bytes()) for name in (
        "tools/validate.py", "tools/audit_n1_batch.py", "tools/test_validate.py",
        "tools/test_audit_n1_batch.py", "docs/n1-authoring-notes.md")},
    "cases": rows, "caseCount": len(rows),
    "repositoryAccepted": sum(row["repositoryStringSyntaxAccepted"] for row in rows),
    "nativeAccepted": sum(row["nativeValues"] is not None for row in rows),
    "nativeRejectedRepositoryAcceptances": 0,
    "limits": "Raw list syntax only, not full headers, word ID/manifest existence, import or UI. "
              "The native parser accepts a quoted comma; the documented repository subset rejects it. "
              "Empty quoted strings and Kotlin whitespace are parser probes, not approved article IDs. "
              "Execution used the exact real core JAR, not extracted or reimplemented Kotlin.",
}
(OUT / "report.json").write_bytes(encode(report))
print(json.dumps({key: report[key] for key in (
    "caseCount", "repositoryAccepted", "nativeAccepted", "nativeRejectedRepositoryAcceptances")}))
