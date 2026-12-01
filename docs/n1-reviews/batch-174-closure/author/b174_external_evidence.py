"""Retain scoped source observations and the exceptional support-word rationale."""
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
import hashlib
import json
import re
from b174_content import UNTAGGED

root = Path(__file__).parent / "b174-evidence"
km = json.loads((root / "kanjipedia-readings.json").read_bytes())
meanings = {
    "撲": "Striking/beating is supported; 打撲 and 撲滅 are examples. 相撲 is an independently verified whole-word reading, not 撲 = もう.",
    "擁": "Embracing/holding, protecting/supporting and obstructing are recorded. The selected compound teaches protection.",
    "擬": "Imitating/likening and estimating are recorded; outside-table まがい and もどき are recognized. Their JMdict spelling flags remain separate from character recognition.",
    "敏": "Quickness and keen perception/cleverness are recorded. The outside-table さとい word is verified separately. The source's older glyph is not introduced into runtime teaching.",
    "敢": "Daring and acting resolutely are recorded. The reading list has あえて but does not list あえず; the latter's compound evidence comes from 取り敢えず, not a fabricated standalone word.",
    "斗": "Ladle/measuring container, traditional volume unit and star-name use are distinct senses. トウ is outside-table; it is not asserted as the volume noun's reading.",
    "斤": "Axe, traditional mass unit and a bread counter are recorded. The bread usage is not a claim that one loaf weighs 600 grams.",
    "斥": "Rejection, scouting and pointing out are recorded. The entry explicitly distinguishes 斤 as a separate character; no axe-plus-mark etymology is adopted.",
    "旺": "Flourishing/vigor and shining are recorded. Outside-table さかん is recognized independently of the rare-spelling flag on 旺ん.",
    "昆": "The three senses are insect, elder brother and descendants. The draft's modern-shape mnemonic is not the source's historical account.",
}
records = []
for ch, row in km.items():
    name = re.sub(r"[^0-9A-Za-z]+", "_", row["url"])[-120:] + ".html"
    payload = (root / "kanjipedia-cache" / name).read_bytes()
    title = re.search(r"<title>(.*?)</title>", payload.decode("utf-8"), re.S).group(1)
    assert title == ch + " | 漢字一字 | 漢字ペディア"
    records.append(dict(kind="character-and-reading-inventory", form=ch, source="Kanjipedia",
                        url=row["url"], heading=title, readings=row, htmlSha256=hashlib.sha256(payload).hexdigest(),
                        inspected="Exact character entry and onkunList read during B174 source investigation.",
                        observation=meanings[ch],
                        limit="Private cached HTML is not published. No historical formation claim is adopted."))
for form, heading, observation in [
    ("打撲", "だ‐ぼく【打撲】", "The noun/suru entry describes striking or bumping the body strongly and gives a body-part object. No medical severity or fracture diagnosis is inferred."),
    ("擁護", "よう‐ご【擁護】; おう‐ご【応護／擁護】", "The ようご entry concerns protection from infringement/harm; the distinct おうご entry is Buddhist. Both headings and scopes were read, not only the first result."),
    ("模擬", "も‐ぎ【模擬／摸擬】", "The noun/suru entry concerns reproducing the real thing or actual circumstances, with an experimental compound. Pinned families independently verify 模擬試験 and 模擬面接."),
    ("敏感", "びん‐かん【敏感】", "The entry gives keen sensation/sensitivity, na-adjective and adverbial examples, and 鈍感 as a contrast. Its later diplomatic-use supplement was not turned into a general teaching claim."),
    ("勇敢", "ゆう‐かん【勇敢】; よう‐かん【勇敢／勇悍】", "The modern adjective concerns bravery in danger/difficulty. The separately headed historical ようかん reading is retained as an additional attested reading for quiz review; it is absent from the pinned JMdict family."),
    ("敢えて", "あえ‐て〔あへ‐〕【敢えて】", "Read the actual Daijisen section after the much longer Practical Japanese Expressions Dictionary section. Sense 1 concerns acting despite difficulty; sense 2 distinguishes negative constructions. The teaching examples select pinned JMdict sense 1."),
    ("斗", "と【斗】 (character and noun); と‐ます【斗】; ます【枡／升／桝／斗】", "The noun unit is approximately 18.039 litres, ten sho; building and astronomical uses are separate. The character inventory does not make トウ the noun unit's reading. Other actual lexical headings were inspected."),
    ("斤", "きん【斤】 (character and noun)", "The noun entry separates the traditional approximately 600-gram mass unit from variable packaging uses and its bread-unit sense. Its illustrative bread range is not presented as a universal labelling law."),
    ("排斥", "はい‐せき【排斥】", "The noun/suru entry concerns pushing away or rejecting as unacceptable. That supports the draft emphasis, not an absolute prohibition on overlap with 排除 or 拒否."),
    ("旺盛", "おう‐せい〔ワウ‐〕【旺盛】", "The noun/na-adjective entry describes strong activity/vigor and exemplifies curiosity. The pinned family also explicitly supports noun-suffix combinations such as appetite/curiosity plus 旺盛."),
    ("昆虫", "こん‐ちゅう【昆虫】", "The entry identifies the biological insect class and its three pairs of legs, with butterfly/ant/beetle examples. The draft qualifies this as the adult body plan rather than every immature or injured individual."),
    ("取り敢えず", "とりあえ‐ず〔とりあへ‐〕【取り敢えず】", "The actual adverb entry supports prioritizing something first or acting immediately. Pinned JMdict also supports the for-now sense. This supplies compound recognition for 敢's frozen あ.えず form."),
]:
    records.append(dict(kind="word", form=form, source="Digital Daijisen via Weblio",
                        url="https://www.weblio.jp/content/" + quote(form), heading=heading,
                        inspected="Actual named dictionary section read with web_fetch in the B174 author evidence pass.",
                        observation=observation))
for form, number, heading, observation in [
    ("敏い", "0005990200", "敏 ー 敏い / さと－い", "The outside-table word covers intelligence and sharp perception. This supports the word, not a claim that its kanji spelling has a common-word priority tag."),
    ("敢えない", "0001078900", "敢 ー 敢えない / あ－えない", "The outside-table word concerns a fleeting, fragile or disappointing end. It is not simply a negative conjugation of the adverb 敢えて."),
    ("斥ける", "0003948000", "斥 ー 斥ける / しりぞ－ける", "The outside-table word concerns rejecting or pushing away, with a demand as object. The のける/どける families do not license those readings for this spelling."),
    ("旺ん", "0000517700", "旺 ー 旺ん / さか－ん", "The outside-table word concerns abundant vigor. Recognition is compatible with the pinned JMdict rare-spelling flag."),
]:
    records.append(dict(kind="word", form=form, source="Kanjipedia",
                        url="https://www.kanjipedia.jp/kotoba/" + number, heading=heading,
                        inspected="Actual named word entry read with web_fetch in the B174 author evidence pass.",
                        observation=observation))
candidate = json.loads((root.parent / "b174-candidates.json").read_bytes())
assert candidate["results"]["斤"]["qualifyingCandidates"] == []
result = dict(
    schemaVersion=1, batch="174", recordedAt=datetime.now(timezone.utc).isoformat(), records=records,
    exceptionalSupport=dict(
        kanji="斤", sourceRow=480, proposal="https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348",
        laterPriorityDecision="https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459",
        candidateSourceSha256=candidate["dictionarySha256"], qualifyingCandidates=[],
        existingCandidateArticles=candidate["results"]["斤"]["existingWordArticles"],
        rationale=UNTAGGED["斤"], status="Author proposal; independent review still required"),
    additionalWordReadings={"勇敢": ["ようかん"], "擁護": ["おうご"]},
    limits=["English paraphrases and headings, not copied full copyrighted dictionary entries.",
            "All 87 pinned families were read in six bounded parts, including restrictions, alternative readings and sense-local flags.",
            "Priority tags guide support selection; they are not frequency rankings. The untagged route is specific to row 480.",
            "No phone, Android or native-speaker acceptance is claimed. Historical rare-glyph compatibility remains separate."]
)
(root / "external-observations.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Saved", len(records), "scoped source observations and the row-480 untagged rationale.")
