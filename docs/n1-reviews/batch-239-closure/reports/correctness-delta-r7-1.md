Snapshot: fb4a1be83919c3fa3c5e67fbea9638f9bbcc5a44
Model: Claude Opus 5.5 (claude-opus-5.5)

B239 r7 delta recheck: correctness and scoped coverage, against r5 bb724476. Read-only.

RESULT: no actionable findings. All 16 paths are CLEAN for correctness and for scoped coverage. Two optional notes follow.

1. RECONCILIATION OF MY r5 OPTIONAL NOTES
- Hint capitalization: RESOLVED / MOOT. The hints on 錯綜 and 栄耀 are removed. 聡明 keeps "first kanji in 14-stroke form", which I had accepted, and it matches the 遥拝 precedent. 栄華's new hint, "Use the spelling with 華.", follows the 亮察, 倭人 and 匡正 precedents.
- 栄曜 not mentioned on 栄耀: OPTIONAL, unchanged. This is acceptable as before.

2. REGRESSION CHECK OF EVERY CHANGED PASSAGE (08-article-delta.diff, and the r5-r7.diff articles plus the ledger)

words/錯雑.md (new)
- Definitions are faithful:
  - Digital Daijisen: まとまりがなく入りまじっていること (I confirmed this live).
  - Seisenban: いろいろなものが秩序なくまじっていること (confirmed live).
  - Kanjipedia: 複雑に入り混じること。こみ入っていること。 (supplied capture).
- JMdict 1298430 has the glosses "complication; intricacy", is n/vs/vi and is untagged. The card's noun and する usage is correct.
- The example 錯雑した国際情勢 is Digital Daijisen's (confirmed live). Its translation and the gloss of 国際情勢 (JMdict 1935560) are fine.
- 字通 gives 複雑に入りまじる and quotes 白居易's 琵琶行 (confirmed live: the line with 錯雜して彈ず). "Tang poet" is correct.
- The Seisenban's earliest example is 古文真宝桂林抄 (1485頃). "A commentary written around 1485" is fine.
- The claim that Digital Daijisen and the Seisenban each end their 錯雑 definition with 錯綜 and their 錯綜 definition with 錯雑 is supported:
  - I confirmed both 錯雑 endings live (DD 錯綜さくそう; Seisenban また、そのさま。錯綜。).
  - The 錯綜 endings come from supplied captures (DD 錯雑。; Seisenban 交錯。錯雑。).
- Kanjipedia's 類 icon for 錯綜 rests only on the supplied capture (synonymMarkedByIcon, from page markup).
- The news2 statement is correct: JMdict 1298440 has news2/nf43 and 1298430 has no pri.
- The illustration sentence is correct: DD illustrates 錯綜 with reports, Kanjipedia with reports and human relationships, and DD illustrates 錯雑 with 国際情勢.
- The Typing quiz paragraph does not overclaim interchangeability.

words/栄華.md (new)
- JMdict 1173880:
  - Spellings 栄華 (news2, nf34) and 栄花 (unmarked), reading えいが.
  - Glosses as quoted on the card.
- Digital Daijisen (confirmed live):
  - Heading 【栄華／栄花】 with 〔‐グワ〕.
  - Definition 権力や財力によって世に時めき、栄えること。また、ぜいたくをすること.
  - Examples: the headword with the verb 極める, and the four-character phrase 栄耀栄華. [Publisher text paraphrased for redistribution; the reviewer's original report quoted the clause.]
  - Sense 2: 清華家に同じ.
- Seisenban (confirmed live):
  - Heading 【栄華・栄花】.
  - Sense 1's earliest example is 続日本紀‐天平宝字元年（757）閏八月, so "an entry dated 757" is correct.
  - Sense 2's example is written 栄花を、すれども (三体詩素隠抄 1622), so "quotes an example written that way" is correct.
  - Sense 3 is 摂関家に次いで、大臣家の上に位する高い家格。清華, so "just below the regents' houses" is correct.
- 字通 gives 草木の花。花咲く。さかえ時めく。 (confirmed live). This matches the card's "first … flowers of plants and blossoming, and then … prospering".
- Kanjipedia's definition and its example ありし日の―をしのばせる rest on the supplied capture. The translations are fine.
- "華's カ is voiced to が" is consistent with DD えい‐が〔‐グワ〕 and with 華's selected カ. "Both are on readings" is correct.
- The Synonyms claims are supported:
  - DD gives both words the senses of prospering and of luxury. DD 栄耀 was verified at r4.
  - 字通 glosses 栄耀 as 栄華.
  - 栄耀栄華 appears as an example in DD 栄華.
- 映画 えいが (JMdict 1173720) is correctly described as a different word.

words/錯綜.md
- The hint is removed and typing_alternatives: [錯雑] is added.
- 錯雑 is now linked with its title.
- The Synonyms paragraph is otherwise unchanged from r5, which I verified then.
- The Typing quiz paragraph ("define each word through the other") is supported, as shown above.
- No regression.

words/栄耀.md
- The hint is removed and typing_alternatives: [栄華] is added.
- 栄華 is linked with its title.
- The news2 sentence is correct: 1173980 has no pri, and the r_ele えよう is ok.
- The remaining text is the same as r5.
- No regression.

Retained 錯, 栄, 華 and 雑
- Each change adds one link in the reading row and/or Common words, plus a Metadata ID:
  - 1298430 on 錯 and 雑.
  - 1173880 on 栄 and 華.
- The front matter is untouched on all four.
- The 華 カ-row sentence is correct.
- 栄's ヨウ qualification is intact: 栄華 is added only under エイ.

Ledger
- The new mappings and reasons are consistent with the cards.
- The 栄耀 Type-prompt wording now correctly omits "spelling hint", since the hint is removed.
- The other ledger changes are accounting edits only.

Unsupported new claims: none found.

3. VERDICTS (correctness / scoped coverage)

Changed or new since r5, checked this pass:
- words/錯雑.md: CLEAN / CLEAN
- words/栄華.md: CLEAN / CLEAN
- words/錯綜.md: CLEAN / CLEAN
- words/栄耀.md: CLEAN / CLEAN
- kanji/錯.md: CLEAN / CLEAN
- kanji/栄.md: CLEAN / CLEAN
- kanji/華.md: CLEAN / CLEAN
- kanji/雑.md: CLEAN / CLEAN

Byte-identical to r5 (09-revision-bindings), r5 verdict carried forward:
- kanji/綜.md, kanji/綸.md, kanji/耀.md, kanji/聡.md: CLEAN / CLEAN
- words/聡明.md, words/経綸.md: CLEAN / CLEAN
- kanji/明.md, kanji/経.md: CLEAN / CLEAN

4. NEW ACTIONABLE FINDINGS
None.

5. OPTIONAL SUGGESTIONS
O1 (Low; a learner-facing gap only). The ledger records that 栄華's reading quiz can offer えいか as a wrong option, although 字通 heads 栄華 えいか（くわ）・えいが（ぐわ） (confirmed live). Every modern source (JMdict, DD, Seisenban, Kanjipedia) gives only えいが, so the card is correct to teach えいが. Two options:
- Add one clause under How the kanji combine, for example "字通 also gives the reading えいか; modern dictionaries read えいが."
- Leave it as the recorded limit.

O2 (trivial). On 華 and 雑, the Metadata line reads "entries 1173880" and "entries 1481970, 1298430". The singular/plural wording follows the existing house pattern on 雑 and 栄. No change needed.

Withdrawn: my earlier idea of a note on the one-way quiz_exclusions (錯綜 and 栄耀 do not list their partners). content-format.md says an exclusion declared on one card applies in both directions, and 錯雑 and 栄華 declare them.

6. MATERIAL READ AND LIMITS

Read in full from F\b239-fb4a1be83919-blind\:
- shared-read-list.json
- 01-snapshot.json
- 02-articles-01 through 02-articles-09.txt
- 03-retained.diff
- 04-declarations.json
- 05-relevant-families-01.xml and 05-relevant-families-02.xml
- 06-publisher-evidence.json, in full in ranges, ending at line 1611: nearSynonymRepairHeadings, variantSpellingEvidence, deferredWindowRows (耶), jitsuReadingFields, collisionReadingProvenance, glyphImages, additionalSourceContexts, rejectedSupportCandidates
- 08-article-delta.diff
- 09-revision-bindings.json

Read from F\b239-fb4a1be83919-delta-evidence\:
- revision-sources.json, in full
- jmdict-entries.xml, in full (11 entries)
- r5-r7.diff: lines 1–592 (ledger and all article hunks) read directly. The article hunks were confirmed by hunk index to match 08.

Also read F\b239-research\r7-eika-spelling.json.

Live pages I checked myself:
- kotobank.jp/word/栄華-442979: DD, Seisenban and 字通 sections.
- kotobank.jp/word/錯雑-509582: DD, Seisenban and 字通 sections.

Relied on supplied captures only (06 and revision-sources), not checked live:
- Kanjipedia 錯雑 and 栄華, including the 類 icon.
- Weblio DD 錯雑 and 栄華. These match Kotobank DD.
- DD and Seisenban 錯綜 cross-references.

Not verified:
- Type grading (71 cases, Alternative rows).
- Selector outputs.
- Lint counts (26/18).
- Link checks (221/68).
- Reciprocal pair counts (2451→2455).
- Native rendering.

No rendered images were inspected this pass. No Git, commands, other agents or other reviewers' reports were used.