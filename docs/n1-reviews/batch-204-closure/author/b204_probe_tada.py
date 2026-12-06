"""Reproduce the two reverse-reading findings without changing runtime data."""
from pathlib import Path
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
family_dir = F / "next-name-frontier-families-46ef1be9"
raw = (family_dir / "1538900.xml").read_bytes()
inventory = json.loads((family_dir / "inventory.json").read_bytes())
assert hashlib.sha256(raw).hexdigest() == inventory["families"]["1538900"]["sha256"]
entry = ET.fromstring(raw)
assert {"只", "但", "徒"} <= {k.findtext("keb") for k in entry.findall("k_ele")}
reading = next(r for r in entry.findall("r_ele") if r.findtext("reb") == "ただ")
assert not reading.findall("re_restr") and reading.find("re_nokanji") is None

source = (F / "b202_native_reading.py").read_text("utf-8")
before = '''    val target = byId.getValue("布")
    val starter = tagged.filter { "starter" in it.second }.map { it.first }
    val n1 = tagged.filter { (_, tags) -> tags.any { it in setOf("jlpt-n1", "jlpt-n2", "jlpt-n3", "jlpt-n4", "jlpt-n5") } }.map { it.first }
    val pools = listOf("N1" to n1, "All" to all, "Starter+布" to (starter + target),
        "Starter+布+之" to (starter + target + byId.getValue("之")))
    var draws = 0
    var failures = 0
    for ((label, pool) in pools) for (kind in ReadingKind.entries) {
        for (raw in target.quizReadings(kind)) {
            val correct = ReadingKey.key(raw)
            var hits = 0
            var witness = ""
            repeat(64) { seed ->
                val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = correct))
                check(q.correctKey == correct && q.options.size == 4)
                check(q.options.map { it.key }.distinct().size == 4)
                if (q.options.any { it.key == "の" && it.key != correct }) {
                    hits++
                    witness = "$seed:" + q.options.joinToString(",") { "${it.key}:${it.label}" }
                }
                draws++
            }
            failures += hits
            println(listOf("case", label, kind.name, raw, hits, witness).joinToString("\\t"))
        }
    }
    println(listOf("result", all.size, starter.size, pools.size, draws, failures).joinToString("\\t"))
    check(failures == 0) { "Attested 布/の appeared as a wrong option in $failures native draws" }
'''
after = '''    val newIds = setOf("佑", "倖", "倭", "偲", "匡", "叡", "只")
    val baseline = all.filter { it.kanji !in newIds }
    val starter = tagged.filter { "starter" in it.second }.map { it.first }
    val kind = ReadingKind.entries.first { it.name.equals("kun", ignoreCase = true) }
    var draws = 0
    var failures = 0
    for (id in listOf("但", "徒")) {
        val target = byId.getValue(id)
        val pools = listOf(
            "All-before" to baseline, "All-with-seven-drafts" to all,
            "Starter-before" to (starter + target).distinctBy { it.kanji },
            "Starter-with-only-只" to (starter + target + byId.getValue("只")).distinctBy { it.kanji })
        for ((label, pool) in pools) for (raw in target.quizReadings(kind)) {
            val correct = ReadingKey.key(raw)
            var hits = 0
            var witness = ""
            repeat(64) { seed ->
                val q = checkNotNull(KanjiReadingQuiz.question(target, kind, pool, Random(seed), reading = correct))
                check(q.correctKey == correct && q.options.size == 4)
                check(q.options.map { it.key }.distinct().size == 4)
                if (q.options.any { it.key == "ただ" && it.key != correct }) {
                    hits++
                    if (witness.isEmpty()) witness = "$seed:" + q.options.joinToString(",") { "${it.key}:${it.label}" }
                }
                draws++
            }
            if (label.endsWith("-before")) check(hits == 0) { "Baseline already exposes $id/$raw/$label" }
            failures += hits
            println(listOf("case", id, label, kind.name, raw, hits, witness).joinToString("\\t"))
        }
    }
    println(listOf("result", all.size, baseline.size, starter.size, draws, failures).joinToString("\\t"))
    check(failures == 0) { "Attested 但/徒 ただ appeared as a wrong option in $failures native draws" }
'''
assert source.count(before) == 1
source = source.replace(before, after)
changes = {
    'OUT = F / "b202-native-reading"': 'OUT = F / "b204-native-tada-probe"',
    '"target": "布", "neverWrongKey": "の", "source": "JMdict 2671670"':
        '"targets": ["但", "徒"], "neverWrongKey": "ただ", "newHolder": "只", '
        '"source": "JMdict1538900: rare spellings but unrestricted hiragana reading", '
        '"baseCommit": "' + BASE + '", "published": False',
    "All shipped kanji parsed; five 布 prompts in four pools, 64 Kotlin seeds each.":
        "Current2033 baseline plus seven private draft kanji parsed; "
        "three selected kun prompts across two targets, four before/after pools, 64 seeds each. "
        "Starter comparison adds only the unpublished 只 holder.",
    "Actual retained c253e650 FrontMatter, ReadingCard and KanjiReadingQuiz on JVM; ReadingCard/selector fragment copied unchanged.":
        "Actual retained c253e650 FrontMatter, ReadingCard and KanjiReadingQuiz on JVM; "
        "ReadingCard/selector fragment copied unchanged. KanjiReadings.kt was independently "
        "rebound byte-identical to current a0e338c31369d797c63383471c7d201be88c403a; "
        "other current app paths are not certified.",
}
for before, after in changes.items():
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-tada-reading-probe-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
