"""Adapt the checked one-shot renderer to this batch's exact data and counts."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b172_render.py").read_text("utf-8")


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


source = source.replace("b172", "b173").replace("B172", "B173").replace('"172"', '"173"').replace("batch-172", "batch-173")
source = source.replace('EVIDENCE / "expanded"', 'EVIDENCE / "final"')
start = source.index("COMPARISONS = {")
end = source.index("sys.path.insert", start)
source = source[:start] + """COMPARISONS = {
    form: ids[0] for form, ids in json.loads((EVIDENCE / "final" / "selection.json").read_bytes())["requestedForms"].items() if ids
}
CARD_EXTRA_IDS = {"搬": ["1173010"], "摘": ["1598080"]}
""" + source[end:]
replace("assert len(absent) == 490", "assert len(absent) == 480")
replace("f\"(no. {meta['radicalNumber']})", "f\"(as 扌, no. {meta['radicalNumber']})")
replace(
    """f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}; "
        f"[Digital Daijisen, {c}](https://www.weblio.jp/content/{quote(c)}).\\n"
""",
    """f"{JM}, continuation snapshot 2026-12-01, entries {', '.join(sorted(refs))}.\\n"
""",
)
start = source.index('edit("kanji/稚.md",')
end = source.index("for c in dict.fromkeys", start)
source = source[:start] + """edit("words/絞る.md", "**搾る** has", "**[搾る](搾る.md)** has")
edit("words/絞る.md", "搾 emphasizes", "[搾](../kanji/搾.md) emphasizes")

""" + source[end:]
replace("assert len(words) == 15 and len(set(x[\"article\"] for x in changes)) == 14",
        "assert len(words) == 17 and len(set(x[\"article\"] for x in changes)) == 9")
replace("assert len(maps) == 15 and len(supplementary) == 11 and len(dispositions) == 22",
        "assert len(maps) == 17 and len(supplementary) == 10 and len(dispositions) == 21")
replace("First ten absent Joyo rows after the verified B171 publication.", "First ten absent Joyo rows after the verified B172 publication.")
replace("All 52 complete packet families were read", "All 51 complete packet families were read")
replace("news2/spec2 qualify under issue #60 comment 7112026459; 稚拙 and 挑む use these tags. ",
        "news2/spec2 remain eligible under issue #60 comment 7112026459; exact selected spelling tags are recorded per mapping. ")
replace("publishedPendingRecordsWithCards=738, publishedN1Additions=732",
        "publishedPendingRecordsWithCards=748, publishedN1Additions=742")
replace("n2Placements=6, undelivered=490, localUnreviewedDrafts=10, notStarted=480",
        "n2Placements=6, undelivered=480, localUnreviewedDrafts=10, notStarted=470")
exec(compile(source, str(files / "b173-render-effective.py"), "exec"))
