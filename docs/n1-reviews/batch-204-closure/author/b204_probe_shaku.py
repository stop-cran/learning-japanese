"""Probe a source-derived pending card; do not add it to runtime content."""
from pathlib import Path
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET

F, ROOT = Path(__file__).parent, Path.cwd()
BASE = "46ef1be9ba5f64e828dbd90c276537193a7894f1"
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == BASE
rows = json.loads(subprocess.check_output(
    ["git", "show", f"{BASE}:docs/n1-sources/source-index.json"]))
row = next(item for item in rows if item["kanji"] == "勺")
assert row["metadata"]["onyomi"] == ["シャク"] and row["metadata"]["kunyomi"] == []
family_root = F / "next-name-frontier-families-46ef1be9"
raw = (family_root / "1324100.xml").read_bytes()
inventory = json.loads((family_root / "inventory.json").read_bytes())
assert hashlib.sha256(raw).hexdigest() == inventory["families"]["1324100"]["sha256"]
entry = ET.fromstring(raw)
assert any(r.findtext("reb") == "せき" and
           [v.text for v in r.findall("re_restr")] == ["勺"] and
           not r.findall("re_inf") for r in entry.findall("r_ele"))

source = (F / "b202_native_reading.py").read_text("utf-8")
replacements = {
    'OUT = F / "b202-native-reading"': 'OUT = F / "b204-native-shaku-probe"',
    'val all = tagged.map { it.first }':
        'val all = tagged.map { it.first } + ReadingCard("勺", listOf("シャク"), emptyList(), '
        'listOf("シャク"), emptyList(), listOf("夕", "勿", "刃"))',
    'val target = byId.getValue("布")': 'val target = byId.getValue("勺")',
    '''    val pools = listOf("N1" to n1, "All" to all, "Starter+布" to (starter + target),
        "Starter+布+之" to (starter + target + byId.getValue("之")))
''': '''    val pools = listOf("All+source-fixture" to all,
        "Starter+source-fixture" to (starter + target),
        "Custom-source-fixture+席人木" to listOf(target, byId.getValue("席"),
            byId.getValue("人"), byId.getValue("木")))
''',
    'it.key == "の" && it.key != correct': 'it.key == "せき" && it.key != correct',
    'Attested 布/の appeared as a wrong option':
        'Attested 勺/せき appeared as a wrong option',
    '"target": "布", "neverWrongKey": "の", "source": "JMdict 2671670"':
        '"target": "勺", "neverWrongKey": "せき", "source": "JMdict1324100; Daijisen lexical entry 勺", '
        '"fixtureOnly": True, "baseCommit": "' + BASE + '"',
    'All shipped kanji parsed; five 布 prompts in four pools, 64 Kotlin seeds each.':
        'All current shipped kanji parsed; one unpublished source-derived 勺 fixture, '
        'three pools, 64 Kotlin seeds each. No new runtime article or manifest.',
}
for before, after in replacements.items():
    assert source.count(before) == 1, before
    source = source.replace(before, after)
effective = F / "b204-shaku-reading-probe-effective.py"
assert not effective.exists(), "Preserve the previous probe."
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
