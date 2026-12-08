B215 blind correctness and scoped-coverage review: candidate 071f654ddcd7c796f510cf34bf9ffaa4b5bebd81 (parent 9cd72830…)

**Snapshot.** I reviewed the packet b215-071f654ddcd7-blind: tree 0d477f51…, manifestSha256 c71488cd…, contentVersion 19d427c36e5256ea. The members are 楊, 槙, 樺 and 檀, with their bindings from 01. 槻 is held and is not a member.

**Verdicts (correctness / scoped coverage)**
| Scope | Correctness | Scoped coverage |
|---|---|---|
| 楊 | CLEAN | CLEAN |
| 槙 | CLEAN | CLEAN |
| 樺 | CLEAN | CLEAN (optional O2) |
| 檀 | CLEAN | CLEAN |
| 犬槙 | CLEAN (optional O1) | CLEAN |
| 白樺 | CLEAN | CLEAN |
| 白檀 | CLEAN | CLEAN |
| 黒檀 | CLEAN (optional O3) | CLEAN |
| kanji/犬 (edit) | CLEAN (optional O1, O5) | CLEAN |
| kanji/白 (edit) | CLEAN | CLEAN |
| kanji/黒 (edit) | CLEAN | CLEAN |
| words/柳 (edit) | CLEAN | CLEAN |

There are no blocking or NEEDS FIX findings.

**Evidence checked by article**
- **楊**
  - Kanjipedia 楊 lists on ヨウ, kun やなぎ, and the sense かわやなぎ. Its なりたち field, which quotes 新字源, gives 形声: 木 + 昜.
  - JMdict 1538490 (柳/楊/楊柳) restricts ようりゅう to 楊柳 and restricts the weeping-willow sense to やなぎ.
  - JMdict 1811520 lists 川柳/川楊/楊柳 with the reading かわやなぎ. The article correctly distinguishes this from the verse form 川柳 せんりゅう.
  - JMdict 1545780 (楊枝) and 1433940 (爪楊枝) are correct.
- **槙**
  - Kanjipedia gives シン and テン, kun まき only, and the senses ①まき and ②こずえ, with 木 + 眞.
  - Kotobank Jitsū gives 字訓 こずえ・まき, so the article's "Jitsū lists こずえ" is supported.
  - Daijisen まき【真木/槙】 gives two senses: (1) イヌマキ/コウヤマキ and (2) fine timber such as 杉 and 檜. This supports the article's umbrella-pine and cedar claims.
  - JMdict 1575640 (uk), 1622290 (柏槙 びゃくしん) and 1809220 are correct.
- **樺**
  - Kanjipedia gives カ and かば, with the senses ①かばのき and ②かば色, 赤みを帯びた黄色. Its 下つき entry is 白樺.
  - Jitsū gives 声符 華.
  - Daijisen says かば is a general term for birches, especially シラカバ, and that かんば is a variant pronunciation.
  - JMdict 1208890 gives かば/かんば (uk). These sources support the declarations かば and かにわ/かには as extra readings.
- **檀**
  - Kanjipedia gives タン, ダン and まゆみ. Its senses are ①まゆみ, ② fragrant woods such as 栴檀 and 白檀, and ③ a Sanskrit transliteration meaning 布施 (檀家, 檀徒). The construction is 木 + 亶. These sources support every claim and the ダン/タン quiz.
  - JMdict 1788160 (檀家) is correct, and 仏檀 is search-only in JMdict 1502200.
- **犬槙**
  - Daijisen 犬槙 describes a マキ科 evergreen planted in gardens. Its name comes from disparaging the tree relative to 杉, then called マキ.
  - JMdict 1627900 lists 犬槙/犬槇 (uk). Both examples (gate, garden) are natural and correctly translated.
- **白樺**
  - Nikkoku 白樺 gives しらかば ① as a カバノキ科 deciduous tree, and しらかんば as its 異名.
  - JMdict 1475060 lists しらかば (news1/nf24) and しらかんば.
  - The typing cue "four kana" correctly excludes しらかんば. The examples (lake, forest) are natural.
- **白檀**
  - Daijisen says the wood is fragrant and used for 仏像, 扇子 and 線香. This supports both examples (incense, fan). JMdict 1628620 is correct.
- **黒檀**
  - Daijisen and Nikkoku describe a カキノキ科 tree with hard black wood used for furniture. Sense 2 is the color 赤みがかった黒色, which supports the color note.
  - JMdict 1287940 lists 黒檀 and 黒壇. The examples (desk, polishing) are correct.
- **Retained edits (03 diff)**
  - The 犬 edit adds 犬槙 to the いぬ- row.
  - The 白 edit adds 白檀 to the ビャク row and 白樺 to the しら- row.
  - The 黒 edit adds 黒檀 to the コク row.
  - The 柳 edit adds the typing hint "One kanji with 卯 on the right" and the 楊 (やなぎ) alternate-spelling sentence.
  - Each edit matches the JMdict reading allocations. For the edits, I reviewed only the edited lines and how they interact with the rest of each article.
- **Held 槻**
  - JMdict 2067380 lists 欅/槻 けやき and restricts つき to 槻, marked as out-dated kana usage. 2255390 槻の木 is archaic, and 2255380 槻欅 is rare.
  - The 18 controls show that the つき kun reading collides with the つく distractor.
  - Point 2 of the issue #60 rule requires a spelling or reading with no outdated mark. Holding 槻 is therefore justified and consistent with the agreement.

**Coverage**
- **Type results (08-type-installed)**
  - The six new or edited word targets give Exact for the headword and KanaOnly for the kana reading.
  - JMdict variants such as 楊, 楊柳, 犬槇, しらかんば, 黒壇 and こくだん are Wrong. The visible cues disambiguate them: 卯 on the right, 真 on the right, four kana, and 木 on the left.
  - This is consistent with the readme rule not to infer general interchangeability of spellings. Reverse rows (木, 松, 木材, 植木 and 黒 against the new words) resolve.
- **Reading selectors (words-reading-01)**
  - All 16 runs produce 4 options with 0 failures. The distractors are not valid readings. びゃくたん and こくだん are offered as distractors; Daijisen and Nikkoku give only びゃくだん and こくたん, so this is acceptable.
  - しらかんば is correctly not used as a distractor.
- **Missing words:** No frequent, correct word is missing from any scope, except the optional 樺太 below.

**Optional points (all low severity, no block)**
- **O1, 犬槙 and the 犬 prefix:** The article says only that 犬 is "part of an established plant name, not a dog". The 犬 card glosses the いぬ- prefix only as "useless, in vain". Daijisen explains this name as disparagement relative to 杉, which is the "inferior or false" sense.
  - Remedy: add "inferior/false" (as in 犬槙 compared with 真木) to the prefix gloss.
  - Confidence: high on the source and low on impact.
- **O2, 樺 and 樺太:** 樺太 からふと (Sakhalin, JMdict 2142050, also listed by Kanjipedia) is the most familiar word that contains 樺. The article does not mention it.
  - Remedy: optionally add one line describing it as a whole-word place-name reading.
- **O3, 黒檀 and 黒壇:** The article mentions 黒壇 neutrally. Daijisen's heading has only 黒檀, and 壇 for 檀 is generally treated as a miswriting.
  - Remedy: label 黒壇 as a common miswriting or nonstandard form.
- **O4, 樺色:** Nikkoku notes that 樺 as a color name originated as a miswriting of 蒲, and JMdict 1208900 lists both 樺色 and 蒲色. This is optional nuance only.
- **O5:** The 犬.md Dictionary or metadata line still cites only 1534290 and does not cite 1627900 for the new 犬槙 link. This is trivial.
- **O6, 楊 wording:** "This is not a rule that every tree written 柳 must be a different species" reads awkwardly.
  - Suggested wording: "This does not mean that 柳 and 楊 always name different species."

**Evidence I inspected:**
- The whole shared read list: 00, 01, 02-01, 02-02, 03, 04, 05 and 18.
- 06 family lookup, family-packets-01 to 04, 08-type-installed and words-reading-01.
- Kanjipedia: 楊, 槙, 樺 and 檀.
- Kotobank:
  - 槙 (Daijisen, Nikkoku, Jitsū)
  - 真木/まき (Daijisen)
  - 犬槙 (Daijisen)
  - 樺 (Daijisen, Nikkoku, Jitsū)
  - 黒檀 (Daijisen, Nikkoku)
  - 白檀 (Daijisen)
  - 白樺 (Nikkoku)
- Issue comment 7058679348.

**Evidence recorded only, not inspected:**
- I did not view kanji-reading and kanji-meaning slices, words-meaning-01 to 04, 07 strokes, 09 reverse screens, 10–16, 19 reciprocity, gates, inventory or 08 without-target files.
- I did not view the render captures in b215-071f654ddcd7-render.

**Limits**
- I ran no device or phone test.
- I did not fetch Jitsū for 楊, Kanjipedia for 槻 or an independent stroke-order source.
- Coverage of the kanji quiz selectors rests on 04 declarations and 18, not on the unviewed kanji result slices.
- There were no permission denials. I made no edits, posts or pushes.