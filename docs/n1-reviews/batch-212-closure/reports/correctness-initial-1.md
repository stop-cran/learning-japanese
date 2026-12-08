B212 blind CORRECTNESS review — candidate bac2bbe3 (parent 55bedc33). Model: claude-opus-5.5. Read-only; serial single-tool calls; no peer reports, author rationale, or primary checkout read.

READS: 00, 01, 02 (all five articles), 03, 04, 05, 08-type.txt, 12-gate-exits.json, gate-lint.txt, plus a directory listing. I did NOT read 06, 07, 09–11, 13, families-*.xml, the other gates/TSVs, or the render PNGs, so I have no pixel or rendering verdict. Line numbers are article-file lines that I counted from 02 or took from the 03 hunk headers (±1 for 晋/智/西晋).
FRESH FETCHES (headed entries, 2026-12-08): Kanjipedia 晋 (kanji/0003617200), Kanjipedia 晋む (kotoba/0003617800; the heading really is 晋む すすむ, with a note to write 進む), Kanjipedia 智 (kanji/0004680100), Kotobank World Encyclopedia 西晋 (-86011), Kotobank Daijisen 晋 (-536511).
CARRIED, NOT FETCHED: the JMdict entries (I used the packet's 05 XML for 1588680, 1883860, 2246360/70/80), KANJIDIC metadata (04), the Daijisen 英知/叡智/叡知 entry on Weblio, the Ryukyu tagline page, and KanjiVG strokes.

== 晋 (kanji/晋.md) ==
Correctness: CLEAN (high confidence).
- L23: the advance sense via 晋山 matches JMdict 1883860 and Kanjipedia sense ①. The state-vs-dynasty claim matches Kanjipedia sense ② and Daijisen 晋 (Daijisen also lists the Five Dynasties' Later Jin; leaving it out is not an error). The 'not advance west' framing is correct.
- L25: the Shin Jigen origin (日 plus the sound part 臸, abbreviated; the sun advancing) matches Kanjipedia's なりたち.
- L31–32: the シン row is fine. The source-only すす.む row correctly points to Kanjipedia 晋む and tells learners to use 進む; Kanjipedia's own note says the same.
- L40: the look-alike cues for 普/並/曹 are visually accurate. L42 (grade 9 = name-use category) is correct.
- Frontmatter: 10 strokes and radical 日 72 match KANJIDIC and Kanjipedia. The quiz exclusions 進/漸/昇 are sensible.
- Gate issue, not a content error: lint ERROR on tag 'phonetic-compound' (expected prefix 'structure-unclassified'), and lint exits 1 (12-gate-exits). Kanjipedia classifies 晋 as 会意形声, so the 'phonetic-compound' tag is also a simplification. Remedy: use the lint-required tag. Severity: blocking for the gate, low for content.
- Optional: L44's metadata doesn't cite JMdict 2246360, the headed entry for 晋 しん as a dynasty, even though L23/L31 teach that use. Kanjipedia ② already supports it.
Scoped coverage: CLEAN. The selected シン reading is carried by 西晋 (headed JMdict 2246370). The kun reading is disposed of as source-only, consistent with 04.

== 智 (kanji/智.md) ==
Correctness: CLEAN, with one suggestion (high confidence on the facts).
- L24–26: the meaning is right. The origin paraphrase (the top is an older 知-related part, the bottom was originally 曰 'speak', not the sun) matches Kanjipedia's なりたち. L20 hedges 'Phonetic: 知 in the modern form' appropriately: Kanjipedia gives the sound part as 𥎿, with 知 as its abbreviation.
- L32/L36: the 叡智/叡知/英知 spelling explanation is correct against the packet's JMdict 1588680. The link target (an article headed 叡知) is disclosed at L24.
- L40: the 短/矢/医 cues are correct.
- L42: ちえ and さとい are confirmed as Kanjipedia kun readings, correctly marked reference-only.
- Suggestion (low severity): L40 says 智 and 知 are 'not freely interchangeable'. Kanjipedia actually records 知 as the official 書きかえ replacement for 智, and the linked word itself shows it (叡智 → 叡知). The sentence isn't false, since you can't write 智る, but it hides the useful one-way rule. Suggested wording: 'In compounds, 知 is the standard replacement for 智 (叡智→叡知), but not the reverse; write 知る.'
- Gate issues: lint ERROR for the unknown frontmatter key 'phonetic' (L9) and for the tag 'phonetic-compound' (Kanjipedia: 会意形声). Remedy: drop or relocate the key and use the required tag. Severity: blocking for the gate.
Scoped coverage: NEEDS FIX (medium-low confidence; policy judgment).
- 智's only support is the spelling 叡智, which lives in words/叡知.md. That article's kanji list is [叡, 知], so lint warns: 'チ example 叡知 does not declare 智'. The Type harness (08) also marks typed 叡智 as Wrong.
- 叡智 has no ke_pri tag in JMdict 1588680. news1/nf22 belong to 英知 and to the reading. 04's supportMappings attaches readingPriorityTags news1/nf22 to the 叡智 mapping, which risks transferring one spelling's priority to another.
- Neither article gives an individual use case for the spelling 叡智; the Ryukyu tagline is for 叡知.
- Impact: 智's teaching rests on a word article that never shows 智 in its head, its examples, or its quiz.
- Remedy: add an attested or individually justified 叡智 use in 叡知.md (or in 智.md), remove the priority tags from the 叡智 mapping, and resolve the lint warning (declare 智 or record a sanctioned exception). The alternative is to choose a support word whose article actually contains 智.

== 西晋 (words/西晋.md) ==
Correctness: CLEAN (high confidence).
- L15: 'began in the third century' (265) is correct. L22: West + dynasty name Jin is correct.
- L24: the traditional form 晉 is confirmed as 旧字 in Kanjipedia.
- L28: 晋 as the whole dynasty matches JMdict 2246360 (carried). 東晋 as the later, successive government matches 2246380.
- L32: 'Luoyang for much of its history' and 'Jiankang, in modern Nanjing' match World Encyclopedia 西晋 (which defines Western Jin as the Luoyang-capital period, 265–316) and Daijisen 晋. 'For much of' is a correct hedge for the final Chang'an years. The readings らくよう and けんこう are correct.
- L17–18: the example sentences are natural and grammatical, and they are original (not copied from a publisher).
- L34: the citations resolve to the right headed entries. The World Encyclopedia link really is the 西晋 entry.
- The typing_hint '晋' (L8) works: 08 shows 西晉 and 東晋 rejected and 西晋 accepted.
Scoped coverage: CLEAN.

== 西 (kanji/西.md; changes only) ==
Correctness of the changes: CLEAN.
- L28 adds 西晋 せいしん to the セイ row, which is correct. L46's metadata citation (2246370) is correct.
- Low suggestion: L38 lists the untagged, specialized 西晋 under 'Common words' for an N5 kanji, beside 西口/西洋/関西. The gloss 'a period of Chinese history' partly mitigates this, but under 'recognition is not frequency' the reciprocal link at L28 is already enough. Consider dropping L38 or tolerating it.
- PRE-EXISTING, not regressions: L29 files 西日本 にしにほん under the サイ (on) row, although it uses kun にし. L43 says 'Both on readings' although three are listed.
Scoped coverage: CLEAN (the reciprocal link to 西晋 is present).

== 叡知 (words/叡知.md; changes only) ==
Correctness of the change: CLEAN.
- L28 (new): 智 writes the same final ち in 叡智, and both spellings are the same word (consistent with JMdict 1588680). The typing instruction is consistent with 08 (叡智 is marked Wrong) and with typing_hint L8.
- No conflict with the retained L15/L26. The reciprocal link to 智 is present.
Scoped coverage: UNVERIFIED as a carrier for 智. The change itself is fine, but see the 智 coverage finding: there is no 叡智 use case, and frontmatter L6 doesn't declare 智.

UNASSIGNED / NOT REVIEWED: rendering and pixel checks; stroke JSON fidelity (KanjiVG); selector and quiz-safety witnesses beyond 08; reading_exposure/options; families-*.xml discovery completeness; the 06 dependency articles.

SUMMARY: content correctness is CLEAN on all five articles. Gate blockers: lint exits 1 with three errors in the 晋/智 frontmatter (tags; the 'phonetic' key). Scoped coverage: NEEDS FIX for 智 (its 叡智 support has no individual use case, plus the priority-tag transfer in 04 and the undeclared 智). Low suggestions: the wording of 智 L40, 西 L38, and citing 2246360 in 晋 L44.