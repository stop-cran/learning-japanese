Snapshot: 3cd7535f5e9e4034009e0940f75f41b3a73ccaed

B236 R2 independent correctness and scoped-coverage review (base b4c3a210c112314c51c0a3b18c2c7bb7c4770ee7). Reviewer model: Claude Opus 5.5 (claude-opus-5.5).

## Material read and limits
- I read all fourteen entries in shared-read-list.json completely and in order, one direct view call each: 01-snapshot.json, 02-articles-01…07.txt, 03-retained.diff, 04-declarations.json, 05-relevant-families-01/02/03.xml and 06-publisher-evidence.json (39.5 KB, read whole with forceReadLargeFiles).
- I did not open family-index.json, families-*.xml, the preselection-* files, 07-strokes.json or word-donor-screen.json. I did not fetch live dictionary pages. Publisher claims are checked against the matchedSourceTerms excerpts in 06 plus my own dictionary knowledge, not against live entries. Where a card attributes wording that 06 does not capture, I mark it UNVERIFIED rather than wrong.
- I used no Git, commands, other agents or edits. There was no access denial.
- Location note: the rejected support candidate 靖国 is not in 04-declarations.json. It is in 06-publisher-evidence.json under rejectedSupportCandidates.

## Verdicts (correctness / scoped coverage)
1. kanji/阿.md: CLEAN / CLEAN
2. kanji/霞.md: CLEAN / CLEAN
3. kanji/靖.md: CLEAN / CLEAN
4. kanji/鞠.md: CLEAN / CLEAN
5. kanji/頌.md: CLEAN / CLEAN
6. words/阿鼻叫喚.md: NEEDS FIX (low) / CLEAN
7. words/霞.md: CLEAN / CLEAN
8. words/靖国神社.md: NEEDS FIX (low) / CLEAN
9. words/手鞠.md: CLEAN / CLEAN
10. words/頌春.md: CLEAN / CLEAN
11–19. kanji/叫, 喚, 国, 手, 春, 毬, 社, 神 and 鼻 (changed passages and direct interactions only): CLEAN / CLEAN for each.

## Actionable findings
F1. Severity: low. Confidence: medium-high. words/阿鼻叫喚.md, Distinctive meaning: "四字熟語を知る辞典 on Kotobank quotes it in novels about an atomic bombing and an air raid."
- Evidence: 06 gives the quoted works as 井伏鱒二『黒い雨』 (原爆投下) and 阿川弘之『雲の墓標』 (B 29の爆撃). 『黒い雨』 is indeed about the Hiroshima bombing. 『雲の墓標』 is about student naval aviators who become special-attack (kamikaze) pilots, not about an air raid; only the quoted passage describes a B-29 raid.
- Impact: this mildly misdescribes a cited source.
- Remedy: "quotes it from novels, in passages describing the atomic bombing of Hiroshima and a B-29 air raid."

F2. Severity: low. Confidence: medium. words/靖国神社.md, Synonyms: "護国神社 … names the shrines that *Mypedia* says were set up in each prefecture from 1939."
- Evidence: 06 captures only Mypedia's "1939年からは府県ごとの護国神社". Historically, in 1939 the existing 招魂社 were renamed and reorganized as 護国神社, with designated shrines per prefecture. They were mostly not newly founded.
- Impact: "set up" suggests new foundations.
- Remedy: "the prefectural shrines that, Mypedia says, have been called 護国神社 since 1939 (formerly 招魂社)." Alternatively, check Mypedia's live sentence and mirror its verb.

## Checks that passed (summary)
**Quotations and attributions**
- Digital Daijisen's example, in which a sudden accident turns the inside of a car into a scene of 阿鼻叫喚, matches the card exactly, and its translation is faithful. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Kanjipedia's definition 悲惨な状況に陥り、苦しみ、泣き叫ぶさま matches exactly.
- Kanjipedia's example matches as far as its opening words about the site of an explosion. The rest of the sentence (that the site became a scene of 阿鼻叫喚) is UNVERIFIED from the packet but plausible; the translation is faithful. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Daijisen's example of 霞 with たなびく matches. Daijisen glosses たなびく as clouds, mist or smoke drifting in long horizontal bands, and the card follows that. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

**Buddhist terms in 阿鼻叫喚**
- avīci and 無間と訳す (Daijisen 阿鼻) are correct.
- 阿鼻地獄 = 八大地獄の第八 (Daijisen), 最も苦しい地獄 (Kanjipedia), and 苦しみの絶え間ない地獄 (四字熟語を知る辞典) are all correctly attributed.
- Daijisen sense 1 (阿鼻地獄と叫喚地獄) and sense 2 (悲惨な状況に陥り、混乱して泣き叫ぶ) are correct.
- JMdict 1150050 is yojijukugo, which the card states correctly.
- 鼻 as a sound-only element is correct, both on the word card and in the 鼻 diff.

**Senses of 阿**
- Daijisen's 山や川の曲がって入りくんだ所, 阿世・阿諛, 阿兄, 阿吽, アフリカ and 阿波 all match.
- Kanjipedia gives 阿 as the source of katakana ア (from its left part) and as an affectionate prefix to women's names (阿国); both match. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- Daijisen lists お both as a kun reading and as a 名のり. The card states both, and they are consistent.
- JMdict: 阿蘭陀 and 阿弗利加 are ateji, rarely used; くま (2131810) lists 阿 as a rarely used form; 阿る is usually kana. All match.
- 字通: 声符は可, 大陵を阿と曰ふ and 一に曰く阿は曲れる all match.
- UNVERIFIED (minor): Shinjigen's "カ changing to ア". 06 shows only 音符可.

**霞**
- The spring season-word label, 翳み for dim sight, 霞む/翳む, 春霞 (rendaku), 霞を食う (hermits; living without an income) and Kanjipedia's note that 霞 mostly means the spring haze, the autumn one being 霧, all check out. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- The 上代 / 平安 split and 霧 as visibility under 1 km with 靄 beyond, plus 霧 as an autumn season word, are correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- JMdict's usually-kana flags on 霞 and 霞む are correct.
- Seisenban's derivation (連用形の名詞化) and 字通's 赤き雲气 are correct.
- ゲ is correctly source-only.

**靖国神社**
- Daijisen: 千代田区, 国事に殉じた人々を合祀, 東京招魂社 1869, renamed 1879, 例大祭 in April and October, みたま祭り in July. All match.
- Kyodo: 軍直轄 until the end of the war, a religious corporation after it, about 2.5 million enshrined, 14 Class-A war criminals enshrined in 1978, and the 2013 Abe visit with Chinese and Korean protests and the US "失望". All match.
- Yamakawa: 国家の管理を離れ, 閣僚の公式参拝が問題. Both match.
- デジタル大辞泉プラス: 桜の名所. Matches.
- Neutrality: every contested point is attributed to a named reference work, and nothing is editorialized. The section is within scope for a word that is often in the news.
- The yutōyomi explanation and the note that やす is not in KANJIDIC2 are correct.

**手鞠**
- Daijisen: both spellings in the heading, a ball wound with colored thread, the game of bouncing it by hand, most being rubber today, and the New Year season-word label. All match. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
- JMdict 1699030 spellings (手毬, 手鞠, 手まり) are correct.
- 平凡社: derived from 蹴鞠 with exact origin unclear, Edo-period cotton-thread balls, 五彩の絹糸, rubber balls from the Meiji 10s. Correct.
- ニッポニカ: お年玉 gifts, decorations, revival as tourist handicrafts. Correct.
- 蹴鞠 鹿革製 is correct, and the typing hint is fine.
- UNVERIFIED nuance: "core of rolled cotton" and "colored surfaces" are attributed to Daijisen, but 06 captures the cotton-core wording only from Seisenban. Likely fine.

**頌春**
- The Daijisen quotation is exact. Kanjipedia's 年賀状などに書くあいさつの語 and 賀春 match.
- JMdict glosses for 頌春, 春 sense 2 "New Year", 新春, 迎春, 賀正 and 謹賀新年 match.
- 頌 is non-jōyō, which the card states correctly.

**Senses of 靖, 鞠 and 頌**
- 靖: Daijisen's 安らかにする。世の中を安泰にする and 靖国(せいこく) match. Kanjipedia's やす.い and やす.んじる, and its radical image showing 立 no. 117, match. 字通's 立は儀礼を行う場所 and 青は聖色 match. The 名のり list matches.
- 鞠: Daijisen's 蹴鞠(しゅうきく), 鞠躬如, 鞠育 and 鞠問, and the 名のり つぐ and みつ, match. JMdict marks 鞠問 as obsolete. In 鞠躬如 the きゅう belongs to 躬 (JMdict 2568850), as the card says.
- 頌: Daijisen gives ショウ (漢) and ジュ (呉), 頌 as one of the six categories (六義) of the Classic of Poetry, hymns praising the ancestors' virtue at the ancestral temple, and gāthā; all match. Kanjipedia's ヨウ, かたち and ゆる.やか, and 字通's ショウ・ヨウ・ジュ, 公廷 and 儀容, match. JMdict 2224640 (じゅ, gatha) and 2224650 are correct. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]

**Reading allocation**
- Selected: 阿 ア (阿鼻叫喚), 霞 かすみ (霞), 頌 ショウ (頌春). These are consistent with curatedProjection.
- 靖 has no reading question because its only supported word reads 靖 as やす, which is not a KANJIDIC2 reading, and 靖国 has two valid readings (the rejected candidate).
- 鞠 has no reading question because the collision screen found まり among the wrong options of 球's たま question, plus しらべる and つぐ colliding in 128 of 128 draws. The card's Notes describe this faithfully.
- The source-only rows (阿 オ/くま, 霞 ゲ, 靖 ジョウ/やす.んじる, 鞠 キュウ, 頌 ヨウ/かたち/たた.える/ほめ.る) match their evidenceLimit text.

**Strokes, radicals and look-alikes**
- Stroke counts 8, 17, 13, 17 and 13 agree with KANJIDIC2 and 字通.
- Radicals 170, 173, 174, 177 and 181 are correct.
- Every distractor and exclusion rationale is structurally correct.

**Retained diffs**
- The new rows and common-word lines on 叫, 喚, 鼻, 国, 神, 社, 手, 春 and 毬 are accurate and correctly linked.
- 社 gains a Metadata line it lacked before.

## Optional suggestions (non-blocking)
- 頌.md: "one of the six kinds of poems in the Classic of Poetry" follows Daijisen's 六義, but strictly 頌 is one of the three genres (風・雅・頌). Consider "the hymns, one of the Classic of Poetry's three genres (one of its 六義)".
- 霞 word: "haze trails across the sky" adds "across the sky". Consider "haze hangs in long trails".
- 鞠.md Notes: the paragraph about trial runs is process detail. One learner-facing sentence would be enough ("its readings would clash with other cards' answers").
- Unverified exclusion check: if the deck has 誉 or 讃 cards titled with "praise", or a 靄 card, consider adding them to the 頌 and 霞 quiz_exclusions respectively.
- 阿鼻叫喚: Kanjipedia reads 無間 as ムゲン and Daijisen as むけん. The card's むけん is correct for Daijisen; no change needed.