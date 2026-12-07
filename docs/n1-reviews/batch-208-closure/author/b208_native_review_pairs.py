"""Witness the three specific meaning pairs raised in C2 without editing content."""
from pathlib import Path

F = Path(__file__).parent
driver = (F / "b208_native_kanji_v2.kt").read_text("utf-8")
start = driver.index("        val guards = linkedMapOf(")
end = driver.index("        val pairs =", start)
driver = driver[:start] + """        val guards = linkedMapOf(
            "彬" to listOf("粋"),
            "庄" to listOf("館"),
            "弘" to listOf("布")
        )
""" + driver[end:]
target = F / "b208_native_review_pairs.kt"
if target.exists():
    assert target.read_text("utf-8") == driver
else:
    target.write_text(driver, "utf-8", newline="\n")
source = (F / "b208_native_kanji_v2.py").read_text("utf-8")
source = source.replace("b208-native-kanji-v2", "b208-native-review-pairs")
source = source.replace("b208_native_kanji_v2.kt", "b208_native_review_pairs.kt")
source = source.replace(
    "Meaning covers literal direct pairs in two partial-pool orders and two full-pool orders. Sparse pools legitimately offer fewer choices.",
    "Meaning covers only C2-F3 彬/粋, C2-F4 庄/館 and C2-F5 弘/布: each target and a neutral target in both reduced-pool orders, then both full-pool orders. A nonzero native exit on the initial unguarded snapshot is preserved as reproduction, not a passing gate.")
exec(compile(source, str(F / "b208-native-review-pairs-effective.py"), "exec"))
