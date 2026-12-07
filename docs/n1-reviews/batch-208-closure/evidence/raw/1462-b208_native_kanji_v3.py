"""Extend the existing real-core witness to the now-recognized supplemental readings."""
from pathlib import Path

F = Path(__file__).parent
driver = (F / "b208_native_kanji_v2.kt").read_text("utf-8")
old = "    val extras = emptyMap<String, Set<String>>()"
new = """    val extras = mapOf(
        "巴" to setOf("ぱ"),
        "巽" to setOf("ゆずる"),
        "庄" to setOf("いなか", "むらざと"),
        "弘" to setOf("ひろめる")
    )
    for ((id, keys) in extras) {
        println(listOf("supplementary", id, keys.sorted().joinToString(",")).joinToString("\\t"))
    }"""
assert driver.count(old) == 1
driver = driver.replace(old, new)
target = F / "b208_native_kanji_v3.kt"
if target.exists():
    assert target.read_text("utf-8") == driver
else:
    target.write_text(driver, "utf-8", newline="\n")
source = (F / "b208_native_kanji_v2.py").read_text("utf-8")
source = source.replace("b208-native-kanji-v2", "b208-native-kanji-v3")
source = source.replace("b208_native_kanji_v2.kt", "b208_native_kanji_v3.kt")
source = source.replace(
    "No unsupported extra reading is invented as a control; all frozen source readings are protected in the candidate trials.",
    "All frozen source readings plus five named publisher-recognized supplemental keys are protected. Supplemental keys do not alter runtime metadata, curation or the selector.")
exec(compile(source, str(F / "b208-native-kanji-v3-effective.py"), "exec"))
