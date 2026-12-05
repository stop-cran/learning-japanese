"""Freeze a rationale-blind whole-change review packet for the supported repair."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

F = Path(__file__).parent
REV = "1a6dd734e8ab53a38d227ee36e80af6098bbb155"
BASE = "73eb93f96a7ff7ba9066bd473f1abccc828e457e"
APP = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"
out = F / ("issue73-supported-review-" + REV[:12])
integrity = F / ("issue73-supported-integrity-" + REV[:12])
android = F / "issue73-supported-native-c253e650"
git = lambda *a: subprocess.check_output(["git", "-c", "core.quotepath=false", *a])
blob = lambda path: git("show", REV + ":" + path)
sha = lambda raw: hashlib.sha256(raw).hexdigest()
assert git("rev-parse", "HEAD").decode().strip() == REV
assert not git("status", "--porcelain")
out.mkdir(exist_ok=False)


def save(name, value):
    dest = out / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(value if isinstance(value, bytes) else value.encode("utf-8"))


def pack(name, paths):
    parts = []
    for path in paths:
        raw = blob(path)
        parts.append(f"FILE {path} | {REV} | sha256 {sha(raw)}\n\n"
                     + "\n".join(f"{i}: {line}" for i, line in enumerate(raw.decode().splitlines(), 1))
                     + f"\nEND {path}\n")
    save(name, "\n".join(parts))


def extract(path, patterns):
    raw = (android / path).read_bytes()
    text = raw.decode("utf-8-sig")
    result = f"FILE {path} | {APP} | full-file sha256 {sha(raw)}\n"
    for pattern in patterns:
        matches = list(re.finditer(pattern, text, re.M | re.S))
        assert len(matches) == 1, (path, pattern, len(matches))
        match = matches[0]
        start = text[:match.start()].count("\n") + 1
        result += "\n" + "\n".join(f"{i}: {line}" for i, line in enumerate(match[0].splitlines(), start)) + "\n"
    return result


save("overview.txt", f"""Candidate (signed, local, UNPUBLISHED): {REV}
Published base: {BASE}
contentVersion: 04177dff1efafbb3
Pinned Android implementation: {APP}
Task: independently review the whole six-file supported typing-cue repair for issue 73.
Two existing word articles gain typing_hint: 扌 / 糸 and short modern-component explanations.
tools/validate.py validates the raw native declaration and preserves its text through the YAML working copy;
tools/test_validate.py adds four focused methods; docs/content-format.md documents the field; manifest is regenerated.
No new words/kanji, IDs, titles, readings, levels, tags, exclusions, source senses, Japanese examples or grading changes.
The approved boundary is Type-only, not an ordinary tag or any multiple-choice clue. Older apps may ignore the field.
Authoring must reject invalid/duplicate hints, while the app may defensively drop only the hint on an otherwise valid word.
Do not treat invalid value handling as permission to accept a generally malformed word header.

Read change.diff; both complete articles and components; contract.txt; validator-context.txt; test-fixtures.txt; test-context.txt;
android-parsing.txt and android-ui.txt; the complete pinned JMdict family; prompts.txt;
native-result.json, integrity.json, gates.json; Compose test source and its result record.
Inspect all six full desktop/mobile captures and the mobile table right-edge capture in this packet's renders directory.
The two source Python files are copied whole in source/ for following any context not in the bounded excerpts.
The exact native raw files and assembled JVM harness are available at
../issue73-supported-integrity-{REV[:12]}/native-source/.
Raw Compose logs/XML/inputs are at ../issue73-supported-integrity-{REV[:12]}/compose/.
Raw content-gate logs are at ../issue73-gates-{REV[:12]}/.
No author scorecard, prior reviewer findings, rejected-candidate report or author review rationale is supplied.

Judge implementation correctness, relevant edge cases, reader expectations, regression risks and the real learner-visible task.
Keep correctness, scoped coverage, comprehensibility and consistency/quiz safety separate for each article.
Use CLEAN / NEEDS FIX / UNVERIFIED, with file:line, learning/runtime impact, remedy, evidence and confidence for findings.
No finding quota; distinguish actionable defects from optional polish and genuinely unverified claims.
Report every behavior considered but declined to judge, and the reason, under Limits.
Report the actual files/ranges/images read and model identity observable to you; do not infer an independently attested model.
One fresh reviewer, no nested agents. Read-only: do not edit files, commit, post, publish or change Git state.
Use serial tool requests, one file per read and one tool call per response. Stop on permission denial, without a copying workaround.
The complete review is bounded to this repair; do not turn it into a new full-corpus linguistic audit.
Report contract: Snapshot; Scope/models; Verdicts; Findings; Optional; Limits; code readiness.
""")
save("change.diff", git("diff", "--no-ext-diff", "--no-color", BASE, REV))
pack("articles.txt", ["words/搾る.md", "words/絞る.md"])
pack("components.txt", ["kanji/搾.md", "kanji/絞.md"])
for path in ("tools/validate.py", "tools/test_validate.py"):
    save("source/" + path, blob(path))
for source, first, last, target in (
    ("tools/validate.py", 1, 295, "validator-context.txt"),
    ("tools/test_validate.py", 1, 120, "test-fixtures.txt"),
    ("tools/test_validate.py", 510, 610, "test-context.txt"),
    ("docs/content-format.md", 160, 235, "contract.txt"),
):
    raw = blob(source)
    lines = raw.decode().splitlines()
    save(target, f"FILE {source} | {REV} | full-file sha256 {sha(raw)}\n"
         + "\n".join(f"{i}: {lines[i-1]}" for i in range(first, min(last, len(lines)) + 1)) + "\n")

parser_path = "core/src/main/kotlin/io/github/stopcran/kanji/core/content/ContentParser.kt"
save("android-parsing.txt",
     extract("core/src/main/kotlin/io/github/stopcran/kanji/core/content/FrontMatter.kt", [r"\A.*\Z"])
     + extract(parser_path, [
         r"^    const val MAX_TYPING_HINT_CODE_POINTS = [^\n]+",
         r"^    const val TYPING_HINT_FORBIDDEN = [^\n]+",
         r"^    private val TYPING_HINT_YAML_NULLS = [^\n]+",
         r"^    fun parseWord\(.*?^    \}",
         r"^    private fun FrontMatter\.Parsed\.wordTypingHint\(.*?^    \}",
     ]))
save("android-ui.txt", extract("app/src/main/java/io/github/stopcran/kanji/ui/WordQuizScreen.kt", [
    r"^internal fun WordQuizPrompt\(.*?^\}",
    r"^internal fun WordTypingHint\(.*?^\}",
    r"^private fun TypeQuestion\(.*?^\}",
]))
for source, name in (
    (F / "issue73-supported-native-1a6dd734.json", "native-result.json"),
    (integrity / "integrity.json", "integrity.json"),
    (integrity / "compose-coordinator-verification.json", "compose-results.json"),
    (integrity / "compose" / "ContentTypingHintAcceptanceTest.kt", "ComposeAcceptanceTest.kt"),
    (F / ("issue73-gates-" + REV[:12]) / "results.json", "gates.json"),
    (F / "issue73-sources" / "source-record.json", "source-record.json"),
    (F / "issue73-sources" / "jmdict-1594520.xml", "jmdict-family.xml"),
    (android / "core/src/test/kotlin/io/github/stopcran/kanji/core/WordTypingHintParserTest.kt",
     "AndroidTypingHintParserTest.kt"),
):
    save(name, source.read_bytes())
native = json.loads((out / "native-result.json").read_bytes())
text = "Observed JVM prompts; corpus language remains English in both UI locales.\n"
for stage, data in native["stages"].items():
    text += f"\n{stage.upper()} {native['inputs'][stage]['commit']}\n"
    for row in data["hints"]:
        common, = [v for v in data["commonPrompts"] if (v["word"], v["locale"]) == (row["word"], row["locale"])]
        text += (f"{row['locale']} / {row['word']}\nTitle: {row['title']}\n"
                 f"Common prompt tags: {common['hint']}\nType-only caption: {row['hint']!r}\n")
    text += "\n" + "\n".join(f"{r['word']} <- {r['answer']}: {r['verdict']}" for r in data["grades"]) + "\n"
save("prompts.txt", text)
for scope, count in (("words", 2), ("word-contract", 1)):
    folder = F / f"issue73-supported-{scope}-render-{REV[:12]}"
    save(f"renders/{scope}-results.json", (folder / "results.json").read_bytes())
    for viewport in ("desktop", "mobile"):
        for i in range(count):
            name = f"{viewport}-{i:02d}.png"
            save(f"renders/{scope}-{name}", (folder / name).read_bytes())
    if scope == "word-contract":
        for name in ("mobile-typing-hint-right.png", "right-edge.json"):
            save("renders/" + name, (folder / name).read_bytes())
inventory = {}
for path in sorted(out.rglob("*")):
    if path.is_file():
        raw = path.read_bytes()
        row = dict(sha256=sha(raw), bytes=len(raw))
        if path.suffix != ".png":
            row["lines"] = len(raw.decode("utf-8").splitlines())
        inventory[path.relative_to(out).as_posix()] = row
save("inventory.json", json.dumps(dict(snapshot=REV, files=inventory), ensure_ascii=False, indent=2) + "\n")
print(json.dumps(dict(packet=str(out), files=len(inventory),
                      inventorySha256=sha((out / "inventory.json").read_bytes())), ensure_ascii=False))
