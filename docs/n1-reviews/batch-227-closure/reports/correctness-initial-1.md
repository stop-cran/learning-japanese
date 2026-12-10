B227 R1 independent review — candidate 2d6bd0ed3f260534bbbe9cd26d3593fe0b7ce47f, base d9f6ea3c7ac9b117e00784a333bde172c56fbc0d. Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

VERDICTS (correctness / scoped coverage)
1. kanji/緋.md — CLEAN / CLEAN
2. kanji/翔.md — CLEAN / CLEAN (one cited link not in the packet, so unverified; see L3)
3. kanji/翠.md — CLEAN / NEEDS FIX (F1)
4. words/緋色.md — CLEAN / CLEAN (classification question, see L2)
5. words/飛翔.md — CLEAN / CLEAN
6. words/翠玉.md — CLEAN / NEEDS FIX (F2)
7. kanji/玉.md (changed passages) — CLEAN / CLEAN
8. kanji/色.md (changed passages) — CLEAN / CLEAN
9. kanji/飛.md (changed passages) — CLEAN / CLEAN

ACTIONABLE FINDINGS
F1 — Low. kanji/翠.md, かわせみ row: "In the bird spelling 翡翠 (かわせみ), read the whole word that way…"
Impact: The card introduces the spelling 翡翠 but gives only the whole-word reading かわせみ. A learner may conclude that 翡翠 is always read かわせみ. The ひすい reading, where 翠 is read スイ, is not mentioned. That reading supports this card's only selected reading, and 翡翠 (ひすい) can mean jade or kingfisher.
Evidence: JMdict 2869691 翡翠【ひすい／ヒスイ】 has sense 1 "jade (stone)" and sense 2 "kingfisher". JMdict 1390090 カワセミ／かわせみ is marked "usually written using kana alone". Daijisen kotobank 119804 has both かわ‐せみ【翡＝翠】 and ひ‐すい【×翡×翠】 (硬玉・軟玉). words/翠玉.md already contrasts 翡翠 (ひすい) = jade.
Remedy: Add one clause, e.g. "The same spelling is also read ひすい, 'jade' (and also 'kingfisher'), where 翠 gives スイ; the bird is usually written カワセミ." Optionally cite 2869691 in the metadata. Do not add a new card.
Confidence: medium-high on the facts; medium on whether this rises above optional under the project's scoping.

F2 — Low. words/翠玉.md, Meaning section and example 1 (この指輪には小さな翠玉が一つ付いている。)
Impact: The card does not tell the learner which word is the usual one. エメラルド is the ordinary word for the gemstone; 翠玉 is a Sino-Japanese name more typical of written, formal or labelling contexts. The everyday ring sentence may lead a learner to use 翠玉 where エメラルド would be expected. The second (exhibit) example and the museum-label framing fit well.
Evidence: JMdict 1029970 エメラルド has gai1; 1653690 翠玉 has no priority tags. Both Daijisen and Nikkoku define 翠玉 by glossing it as エメラルド (packet headed sections). This is register evidence only, not a frequency measurement.
Remedy: Add one sentence, e.g. "In everyday speech エメラルド is the usual word; 翠玉 appears mainly in writing, labels and formal descriptions." Optionally make example 1 a written or descriptive context.
Confidence: medium.

LOW-CONFIDENCE OR UNVERIFIED NOTES (not blocking)
L1 — kanji/緋.md. Several claims are plausible but rest on Kanjipedia definition text that is not in the packet: "緋 can also mean silk dyed red", "red silk" in the title, and "緋 (あか) — a deep red". The packet has only Kanjipedia's on/kun readings and the formation marker. Daijisen ひ【緋】 is described by the matched term 明るい赤色 ("bright red"), not "deep". UNVERIFIED, not judged wrong.
L2 — words/緋色.md frontmatter: type kango and tag kango. The card itself says the reading is mixed on+kun (ひ + いろ, a jūbako reading). If the project uses "kango" strictly for on+on, this label is inaccurate. I could not verify the project convention from the packet.
L3 — kanji/翔.md metadata links Kanjipedia 翔ぶ (kotoba/0003420000), but the packet has no Kanjipedia evidence for that word page. The と.ぶ reading itself is supported by Kanjipedia's character entry (kun includes と.ぶ) and by JMdict 1429700 (翔ぶ marked outdated). The link target is UNVERIFIED.

VERIFIED CORRECT (key checks)
- Stroke counts, radicals and positions: 緋 14, 糸 left; 翔 12, 羽 right / 羊 left; 翠 14, 羽 top. These match KANJIDIC frozenRaw.
- Phonetic claims 非, 羊 and 卒: Kanjipedia formationMarker 音符非 / 音符羊 / 音符卒, from 角川新字源. The cards correctly say that 羊 (ヨウ) and 卒 (ソツ) do not share the modern reading.
- Selected and source-only readings match the declarations. Selected: ヒ, ショウ, スイ. Source-only: 緋 あけ/あか, 翔 かけ.る/と.ぶ, 翠 かわせみ/みどり.
- JMdict claims:
  - 緋 is an outdated spelling of あか (2013900).
  - 翔ぶ is outdated (1429700).
  - 翠 is a rarely used kanji form of みどり (1555300).
  - 翔る is godan (1570710), and an ichidan 翔ける/翔る is also recorded (2872558).
  - Daijisen lists 翔る as 動ラ五, so the past 翔った is correct.
  - 碧玉 is the mineralogy term "jasper" (1509390), so the "as a mineral name" hedge is accurate.
  - 飛翔 is n / vs / vi (1485610), consistent with 飛翔する and the を-of-path example.
  - 緋色 is n / no-adjective (2180160), consistent with 緋色の布.
- Daijisen marks かわ‐せみ【翡＝翠】 as a whole-word reading, which supports "read the whole word that way".
- All Japanese examples are grammatical and natural, and their translations and kana readings are accurate. This covers 緋色 ×2, 飛翔 ×2, 翠玉 ×2 and 鳥が飛んでいます.
- Retained 玉/色/飛 diffs add only reciprocal links, table cells, common-word bullets, notes and metadata, and are consistent with the new cards. The readings assigned are 翠玉 ぎょく, 緋色 いろ and 飛翔 ヒ. I found no regression in the surrounding text.

OPTIONAL SUGGESTIONS
- kanji/緋.md, あけ row: "It is not the first reading in 緋色" is awkward. Suggested rewording: "In 緋色, 緋 is read ひ, not あけ." The packet also has 緋衣 (あけごろも; Kanjipedia, Nikkoku) as an attested あけ word if you want an example, keeping it source-only.
- kanji/緋.md: JMdict 2857752 緋 (ひ) "scarlet" is cited in the metadata but not surfaced. It could be mentioned in the ヒ row as a standalone noun.
- words/飛翔.md: "add する when saying **what flies**" is slightly misleading, because する does not mark the subject. Suggested rewording: "add する to use it as a verb; the flier takes が."
- kanji/玉.md metadata: "Additional word pair: JMdict continuation…" has no hyperlink, unlike the sibling cards. Cosmetic.

MATERIAL READ AND LIMITS
- I read shared-read-list.json and then, in order and completely: 01-snapshot.json, 02-articles-01.txt, 02-articles-02.txt, 02-articles-03.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01.xml, 05-relevant-families-02.xml and 06-publisher-evidence.json.
- I had no access problems. I used no Git, commands, edits, other agents, other reports or live web lookups.
- Publisher claims (Kanjipedia, Daijisen, Nikkoku, Jitsū) were judged only from the packet's extracted publisher notes (headings and matched terms), not from live entries.
- I did not inspect the stroke JSON, the index, the preselection or the donor evidence. Stroke verification is limited to KANJIDIC counts.
- Register judgments use dictionary tags and definitions, not frequency data.