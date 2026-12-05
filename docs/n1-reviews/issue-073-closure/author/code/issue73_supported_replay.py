"""Adapt the retained native corpus replay to the accepted Type-only hint implementation."""
from pathlib import Path
import sys

F = Path(__file__).parent
tools = F / "issue73-native-source-997ddde7f05d/tools"
sys.path.insert(0, str(tools))
source = (tools / "replay_issue73_committed.py").read_text("utf-8")


def replace(old, new):
    global source
    assert source.count(old) == 1, (old, source.count(old))
    source = source.replace(old, new)


replace('ANDROID = "3944f78a8a812e8e1c3ec5c3825eaf05dcbacab5"',
        'ANDROID = "c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07"')
start, end = source.index("def fetch(path):"), source.index("\n\ndef one(", source.index("def fetch(path):"))
source = source[:start] + '''
def fetch(path):
    directory = Path(__file__).parent / "issue73-supported-native-c253e650"
    if not directory.exists():
        directory = Path(__file__).parent.parent / "android"
    records = [row for name in ("retrieval.json", "retrieval-02.json")
               for row in json.loads((directory / name).read_bytes())["files"]]
    row, = [row for row in records if row["path"] == path]
    raw = (directory / path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == row["sha256"]
    assert hashlib.sha1(f"blob {len(raw)}".encode() + bytes([0]) + raw).hexdigest() == row["blob"]
    return path, raw
''' + source[end:]
# Keep the inspected source bindings serial, without fresh network retrieval.
replace("    with concurrent.futures.ThreadPoolExecutor(4) as pool:\n        blobs = dict(pool.map(fetch, FILES))",
        "    blobs = dict(fetch(path) for path in FILES)")
replace("check(entity.copy(tags = base[i].tags, body = base[i].body) == base[i])",
        "check(entity.copy(typingHint = base[i].typingHint, body = base[i].body) == base[i])")
replace("check(target.tags == tags || target.tags == tags + targets.getValue(id))",
        "check(target.tags == tags)")
replace('''                val labels = promptHint(entity).split(" · ")
                val good = labels.count { it == expected } == 1 && targets.getValue(other) !in labels
                if (good) correctPrompts++
                println(listOf("hint", stage, locale, id, entity.title, labels.joinToString(" · "), good).joinToString("\\t"))''',
        '''                val common = promptHint(entity)
                check(common == promptHint(base[i]))
                check(targets.values.none { it in common.split(" · ") })
                val good = entity.typingHint == expected
                if (good) correctPrompts++
                println(listOf("hint", stage, locale, id, entity.title, typingCaption(entity) ?: "", good).joinToString("\\t"))
                println(listOf("common", stage, locale, id, common).joinToString("\\t"))''')
replace('keys = sorted(set(re.findall(r"R\\.string\\.(\\w+)", tagfn)))',
        'keys = sorted(set(re.findall(r"R\\.string\\.(\\w+)", tagfn)) | {"word_type_spelling_hint"})')
replace('private fun stringResource(id: Int) = resources.getValue(selectedLocale)[id]',
        'private fun stringResource(id: Int, vararg args: Any) = resources.getValue(selectedLocale)[id].format(*args)')
replace('    pieces = ["import kotlin.random.Random\\nimport java.text.Normalizer",',
        '''    type_question = one(screen, r"^private fun TypeQuestion\\(.*?^\\}")
    assert "WordTypingHint(s.word)" in type_question
    assert len(re.findall(r"^\\s+WordTypingHint\\(", screen, re.M)) == 1
    common_prompt = one(screen, r"^internal fun WordQuizPrompt\\(.*?^\\}")
    assert "typingHint" not in common_prompt and "WordTypingHint" not in common_prompt
    typed_hint = one(screen, r"^internal fun WordTypingHint\\(.*?^\\}")
    assert "val hint = word.typingHint ?: return" in typed_hint
    caption = one(typed_hint, r"^\\s+(stringResource\\(R\\.string\\.word_type_spelling_hint, hint\\)),")
    typing_caption = ("private fun typingCaption(word: WordEntity): String? {\\n"
                      "val hint = word.typingHint ?: return null\\nreturn " + caption + "\\n}")
    pieces = ["import kotlin.random.Random\\nimport java.text.Normalizer",''')
replace('one(parser, r"^    val IMAGE_PATH = [^\\n]+"), one(parser, r"^    fun parseWord\\(.*?^    \\}"),',
        '''one(parser, r"^    const val MAX_TYPING_HINT_CODE_POINTS = [^\\n]+"),
                  one(parser, r"^    const val TYPING_HINT_FORBIDDEN = [^\\n]+"),
                  one(parser, r"^    private val TYPING_HINT_YAML_NULLS = [^\\n]+"),
                  one(parser, r"^    private fun FrontMatter\\.Parsed\\.wordTypingHint\\(.*?^    \\}"),
                  one(parser, r"^    val IMAGE_PATH = [^\\n]+"), one(parser, r"^    fun parseWord\\(.*?^    \\}"),''')
replace('              + "\\nreturn hint\\n}", HARNESS]',
        '              + "\\nreturn hint\\n}", typing_caption, HARNESS]')
replace('''        elif rec == "grade":''',
        '''        elif rec == "common":
            locale, word, hint = fields
            stage.setdefault("commonPrompts", []).append(dict(locale=locale, word=word, hint=hint))
        elif rec == "grade":''')
replace('    assert stages["before"]["grades"] == stages["after"]["grades"]',
        '''    assert stages["before"]["grades"] == stages["after"]["grades"]
    assert stages["before"]["commonPrompts"] == stages["after"]["commonPrompts"]''')
replace("Actual parser, entity mapping, core grading and scoring on JVM; original hint expression and tag localization with pinned en/ru UI resource text.",
        "Actual parser, entity mapping, core grading and scoring on JVM; original shared-prompt expression and tag localization plus extracted Type-only caption formatting with pinned en/ru UI resource text. Type-only call placement is separately source-asserted, not Compose execution.")
replace('"tools/replay_issue73_committed.py": Path(__file__).read_bytes(),',
        '"tools/issue73-supported-replay-effective.py": Path(__file__).read_bytes(),\n'
        '                      "tools/issue73_supported_replay.py": (Path(__file__).parent / "issue73_supported_replay.py").read_bytes(),')
replace('        files["android/LICENSE"] = fetch("LICENSE")[1]',
        '''        files["android/LICENSE"] = fetch("LICENSE")[1]
        for name in ("retrieval.json", "retrieval-02.json"):
            directory = Path(__file__).parent / "issue73-supported-native-c253e650"
            if not directory.exists():
                directory = Path(__file__).parent.parent / "android"
            files["android/" + name] = (directory / name).read_bytes()''')
replace("python -B tools/replay_issue73_committed.py CONTENT_REPO",
        "python -B tools/issue73-supported-replay-effective.py CONTENT_REPO")
effective = F / "issue73-supported-replay-effective.py"
compile(source, str(effective), "exec")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
