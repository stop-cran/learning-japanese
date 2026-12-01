"""Adapt the common blind packet, including exact manifest/native-source evidence."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_panel.py").read_text("utf-8")
source = source.replace("b172", "b173").replace("B172", "B173").replace("batch-172", "batch-173")


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)

replace(
    "launcher = inspect.getsource(previous.review)",
    '''launcher = inspect.getsource(previous.review)
launcher = launcher.replace(
    "For quiz safety inspect actual answer labels, excluded pairs, reachable fallback and reverse choices, not just validation status. ",
    "For quiz safety inspect actual answer labels, excluded pairs, reachable fallback and reverse choices, not just validation status. The manifest-*.txt files verify the exact snapshot and all manifest deltas; native-word-reading-builder.txt supplies exact Android reading-option deduplication code. The consistency/quiz reviewer must inspect those files rather than treating static ports alone as native-source evidence. "
)''',
)

replace("assert len(paths) == 25", "assert len(paths) == 27")
replace("all 25 kanji-*.md", "all 27 kanji-*.md")
replace(
    "Ten new kanji: 拐 拒 拓 拘 拙 拠 拳 拷 挑 据. Fifteen new word articles, fourteen changed reused articles, 26 reciprocal pairs, 22 frozen reading dispositions and 15 selected quiz keys.",
    "Ten new kanji: 排 控 措 搬 搭 携 搾 摂 摘 撤. Seventeen new word articles, nine changed reused articles, 27 reciprocal pairs, 21 frozen reading dispositions, 17 selected raw readings and 15 distinct selected quiz keys. The retained native prompt projection deduplicates entries sharing a stem before the key/cap step.",
)
replace("738 of 1228 additions delivered, 490 absent", "748 of 1228 additions delivered, 480 absent")
replace('del proof["staticReadingOptionsFlag"]', 'assert not proof["newArticleLintErrors"] and not proof["newArticleLintWarnings"]')
replace("b173-gates-starter-safe", "b173-gates-corrected")
start = source.index("    rx = re.compile(")
end = source.index("\n    labels = []", start)
source = source[:start] + r'''    rx = re.compile(r"exclu|remov|reject|repel|hold|reserve|spare|refrain|restrain|record|note|copy|copies|deduct|subtract|discount|measure|action|arrang|place|set|transport|convey|carry|carri|board|load|phone|engag|involv|participat|squeez|press|milk|juice|exploit|extract|intake|ingest|food|eat|drink|nutrient|absorb|point|indicat|identif|pick|pluck|snip|pinch|cut|retract|withdra|cancel|revoke|take|deputy", re.I)''' + source[end:]
replace(
    '    chunks(packet, "quiz", [json.dumps({key: ledger[key]}, ensure_ascii=False, indent=1) for key in keys])',
    '''    quiz_records = {key: ledger[key] for key in keys}
    quiz_records["kanjiQuizAudit"] = {"directExclusions": ledger["kanjiQuizAudit"]["directExclusions"]}
    chunks(packet, "quiz", [json.dumps({key: value}, ensure_ascii=False, indent=1) for key, value in quiz_records.items()])''',
)
replace(
    '    inventory = {p.name: {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(packet.iterdir())}',
    '''    manifest = json.loads((FILES / ("b173-manifest-" + snapshot[:12] + ".json")).read_bytes())
    assert manifest["snapshot"] == snapshot and not manifest["missingOrMismatchedRuntimePaths"]
    chunks(packet, "manifest", [json.dumps({key: value}, ensure_ascii=False, indent=1) for key, value in manifest.items() if key != "changes"])
    chunks(packet, "manifest-delta", [json.dumps(row, ensure_ascii=False, indent=1) for row in manifest["changes"]])
    native = FILES / "b172-native-Words.kt"
    assert hashlib.sha256(native.read_bytes()).hexdigest() == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"
    lines = native.read_text("utf-8").splitlines()
    assert "val used = hashSetOf(target.reading)" in lines[256].strip()
    assert "used.add(r)" in lines[259] and "WordOption(it, it)" in lines[266]
    excerpt = "SOURCE stop-cran/kanji-cards-android@7b547e97af1ed611681a2ae58f92f34ddc352f8e" + chr(10)
    excerpt += "core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt" + chr(10)
    excerpt += chr(10).join(f"{i + 1}: {lines[i]}" for i in range(255, 269)) + chr(10)
    excerpt += "Exact native-source evidence, not execution on an Android device. The retained word port also supplies candidate ranking and reading alternatives." + chr(10)
    put(packet, "native-word-reading-builder.txt", excerpt)
    inventory = {p.name: {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(packet.iterdir())}''',
)
exec(compile(source, str(files / "b173-panel-effective.py"), "exec"))
