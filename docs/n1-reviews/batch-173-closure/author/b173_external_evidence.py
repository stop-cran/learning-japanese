"""Persist bounded source facts and paraphrases, not copied dictionary pages."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re
from urllib.parse import quote

root = Path(__file__).parent / "b173-evidence"
km = json.loads((root / "kanjipedia-readings.json").read_bytes())
meanings = {
    "排": "Pushing aside/removing and arranging in a line are distinct character senses; the proposed 排除 teaches exclusion.",
    "控": "Holding back, subtracting and making an accusation are recorded; 控除 specifically illustrates subtraction.",
    "措": "The entry includes setting/arranging and conduct. おく and はからう are outside-table readings.",
    "搬": "Carrying or transferring; 搬送 and 運搬 are examples. はこぶ is outside-table, not part of the frozen kun inventory.",
    "搭": "Boarding/loading and hanging/attaching are recorded. のる and のせる are outside-table readings.",
    "携": "Carrying with one and participation/connection are distinct senses; a separating sense is also present. The practical verbs are たずさえる and たずさわる.",
    "搾": "Squeezing/extracting and applying constriction. The readings are サク and しぼる.",
    "摂": "Taking in, acting concurrently or as a deputy, and ordering/regulating are recorded. The kun list has とる, かねる and かわる; おさめる appears in meaning 3, not the reading list. Preserve that distinction and the frozen segmentation.",
    "摘": "Plucking, selecting something out, and exposing wrongdoing are recorded. Both つむ and outside-table つまむ are listed.",
    "撤": "Removing/discarding and withdrawing. すてる is outside-table. 撤回 exemplifies テツ with compound consonant change.",
}
records = []
for ch, row in km.items():
    name = re.sub(r"[^0-9A-Za-z]+", "_", row["url"])[-120:] + ".html"
    payload = (root / "kanjipedia-cache" / name).read_bytes()
    title = re.search(r"<title>(.*?)</title>", payload.decode("utf-8"), re.S).group(1)
    assert title == ch + " | 漢字一字 | 漢字ペディア"
    records.append(dict(kind="character-and-reading-inventory", form=ch, source="Kanjipedia",
                        url=row["url"], heading=title, readings=row, htmlSha256=hashlib.sha256(payload).hexdigest(),
                        inspected="Exact title and onkunList checked; actual character entry read with web_fetch on 2026-12-01.",
                        observation=meanings[ch],
                        limit="The original HTML remains private; no history claim is adopted. Teaching uses labeled modern-shape mnemonics."))
word_entries = [
    ("控える", "0002261900", "控 ー 控える / ひか－える", "The actual word entry distinguishes waiting, noting down, limiting/refraining, and impending/proximity uses. The draft's two examples teach noting down and restraint."),
    ("搾る", "0002576700", "搾 ー 搾る / しぼ－る", "The entry includes extracting liquid/oil, forcible taking and severe training/scolding. The draft teaches physical extraction without denying the other senses."),
    ("摘む", "0005003700", "摘 ー 摘む / つ－む", "The つむ entry distinguishes picking by hand and snipping plant tips with scissors. Both support the draft examples."),
    ("摘む", "0005003500", "摘 ー △摘む / つま－む", "A separate outside-table reading entry supports pinching/holding, picking up food and extracting main points. It is not a typo for つむ."),
    ("措く", "0004171000", "措 ー △措く / お－く", "The entry includes stopping or leaving something alone and setting/arranging. JMdict's separate untagged family is retained for source-only recognition; no unrestricted substitution for 置く is taught."),
    ("搬送", "0005758500", "搬 ー 搬送 / ハンソウ", "The entry describes conveying goods, with sending a product as an example. The full pinned JMdict also has transfer-to-hospital sense 2; transport does not establish inpatient admission."),
    ("措置", "0004171300", "措 ー 措置 / ソチ", "The entry describes arranging a response toward resolution; the noun pattern 措置をとる is explicitly exemplified."),
    ("搭乗", "0005198500", "搭 ー 搭乗 / トウジョウ", "The definition covers boarding ships/aircraft and gives boarding formalities as an example. Completing formalities is not the same event as stepping aboard."),
]
for form, number, heading, observation in word_entries:
    records.append(dict(kind="word", form=form, source="Kanjipedia",
                        url="https://www.kanjipedia.jp/kotoba/" + number, heading=heading,
                        inspected="Actual named word entry read with web_fetch on 2026-12-01.", observation=observation))
for form, heading, observation in [
    ("摂", "せつ【摂〔攝〕】", "The actual Daijisen character entry has セツ and ショウ, but only とる in its kun field. Its meanings include incorporation and acting concurrently/as a deputy. It does not independently label おさめる as a kun reading."),
    ("摂受", "しょう‐じゅ〔セフ‐〕【▽摂受】", "The actual Daijisen entry marks the term as Buddhist and describes accepting and guiding beings. Together with pinned JMdict 2850341 it verifies the source-only ショウ example; the later Wikipedia discussion is not relied on."),
]:
    records.append(dict(kind="character" if form == "摂" else "word", form=form,
                        source="Digital Daijisen via Weblio", url="https://www.weblio.jp/content/" + quote(form),
                        heading=heading, inspected="Actual named entry read with web_fetch on 2026-12-01.",
                        observation=observation))
result = dict(schemaVersion=1, batch="173", recordedAt=datetime.now(timezone.utc).isoformat(),
              records=records,
              limits=["These are scoped facts and English paraphrases, not copied full dictionary definitions.",
                      "Complete pinned JMdict families supply exact word identities, flags and restrictions; priority is not a frequency ranking.",
                      "No standalone 摂める or 摂ねる spelling is adopted from unsuccessful searches.",
                      "Static and dictionary checks do not establish native-speaker, phone or Android acceptance."])
(root / "external-observations.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8")
print("Saved", len(records), "scoped source observations.")
