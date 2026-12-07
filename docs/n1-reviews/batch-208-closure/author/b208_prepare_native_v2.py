"""Make fresh drivers for the replacement; retain all v1 inputs and failed results."""
from pathlib import Path
import hashlib
import json

F = Path(__file__).parent


def replace(source, old, new):
    assert source.count(old) == 1, (old, source.count(old))
    return source.replace(old, new)


def write(name, text):
    path = F / name
    assert not path.exists(), path
    path.write_text(text, "utf-8", newline="\n")


guards = {
    "巴": ["渦", "模様", "柄", "家紋"],
    "巽位": [],
    "庄屋": [],
    "広報": ["宣伝", "広告", "発表", "公表", "通知", "報告", "情報", "知らせ",
           "連絡", "リポート", "レポート"],
    "俊彦": ["俊足", "優秀", "偉大"],
    "文質彬彬": ["均衡", "平衡", "バランス", "釣り合う", "教養", "優雅"],
}
assert sum(map(len, guards.values())) == 24
write("b208-word-cases-v2.json", json.dumps({
    "batch": 208, "directGuards": guards, "uniquePairCount": 24,
    "scope": "Literal author expectations, not extracted from runtime declarations. 俊足 has a confirmed gifted-person sense; conservative 優秀/偉大 label guards do not declare unrestricted synonymy. Abstract 才能/能 and the female-specific 才媛 are not indiscriminately excluded.",
    "draftSelectionSha256": hashlib.sha256(
        (F / "b208-draft-v2" / "selection.json").read_bytes()).hexdigest(),
}, ensure_ascii=False, indent=2) + "\n")

source = (F / "b208_native_words.kt").read_text("utf-8")
source = replace(source, '"山彦" to ("やまびこ" to setOf("やまびこ", "やまひこ"))',
                 '"俊彦" to ("しゅんげん" to setOf("しゅんげん"))')
source = replace(source, "check(pairs.size == 23)", "check(pairs.size == 24)")
write("b208_native_words_v2.kt", source)
source = (F / "b208_native_words.py").read_text("utf-8")
source = replace(source, 'OUT = F / "b208-native-words-v1"', 'OUT = F / "b208-native-words-v2"')
source = replace(source, "b208-word-cases.json", "b208-word-cases-v2.json")
source = replace(source, "b208_native_words.kt", "b208_native_words_v2.kt")
source = replace(source, 'cases["uniquePairCount"] == 23', 'cases["uniquePairCount"] == 24')
source = replace(source,
                 "巴 also protects パ/ぱ from separate Pali abbreviation family 2840349; 山彦 protects Nikkoku's recorded やまひこ.",
                 "巴 also protects パ/ぱ from separate Pali abbreviation family 2840349. The unsafe unpublished 山彦 question is replaced by 俊彦; the 172-exposure v1 witness remains preserved separately, not repaired.")
write("b208_native_words_v2.py", source)

source = (F / "b208_native_kanji.kt").read_text("utf-8")
source = replace(source, '"彦" to (emptyList<String>() to listOf("ひこ"))',
                 '"彦" to (listOf("げん") to emptyList<String>())')
write("b208_native_kanji_v2.kt", source)
source = (F / "b208_native_kanji.py").read_text("utf-8")
source = replace(source, 'OUT = F / "b208-native-kanji-v1"', 'OUT = F / "b208-native-kanji-v2"')
source = replace(source, "b208_native_kanji.kt", "b208_native_kanji_v2.kt")
write("b208_native_kanji_v2.py", source)
print("Prepared replacement drivers: six kanji keys, six word questions, 24 literal word pairs.")
