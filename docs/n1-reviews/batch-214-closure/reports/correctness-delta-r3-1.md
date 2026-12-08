B214 R3 confirmation — linguistic correctness + scoped coverage — candidate e50f7302f24b61d49603df70199fb5cee45bbdd3 (parent 73b48cf3d57f, version 312738cfbb8e419c). Model: Claude Opus 5.5 (claude-opus-5.5).

Reads: shared-read-list.json plus all 15 listed files (00, 01, 02-01..04, 03, 04, 05, 17, 18, 19, 20, 24, 23), each read completely, one direct view per response. No denials, peers, agents, edits or publication. One fresh external check: raw HTML of kotobank 牴牾-574142 (curl), sections Daijisen / Seisen Nikkoku / Jitsū.

| `kanji/杜.md` | CLEAN | CLEAN | Name-use line now correct and plain (杜 is a jinmeiyō kanji; in 鎮守の杜 it names a grove). Readings ト/トウ/ズ/もり/ふさぐ/やまなし and shape 木+土 (形声) carried from R1. Option 6 (社 as distractor) not adopted; still optional. |
| `kanji/柊.md` | CLEAN | CLEAN | ひいらぎ is the practiced reading and ひらぎ is acknowledged as a dictionary reading. This matches JMdict 1922100 (ひらぎ re_restr 柊) and Daijisen's separate ひらぎ heading (carried). Wording "how the model is written in kana" is a little stiff (optional). |
| `kanji/柾.md` | CLEAN | CLEAN | "KANJIDIC2 lists no on reading" is accurately scoped. Option 5 (state 国字; Jitsū/Kanjipedia, carried) not adopted; still optional. |
| `kanji/梧.md` | CLEAN | CLEAN | Unchanged since R1. The parts gloss of 抵梧 is confirmed fresh against Nikkoku (触れる/さからう). |
| `kanji/椰.md` | CLEAN | CLEAN | Unchanged since R1 (carried). |
| `words/杜仲茶.md` | CLEAN | CLEAN | Tea name is now consistently "tochū tea", and "put … in my water bottle" correctly renders 水筒に入れた, so R1 option 3 is resolved. The Weblio Daijisen link is acceptable; packet 19 shows the とちゅう‐ちゃ heading with publisher credit, and my R1 carried evidence shows Weblio carries it. The previous kotobank 686935 link was also valid (F1 withdrawn in my supplement). Either link is fine. |
| `words/柊.md` | CLEAN | CLEAN | "Four kana ひ・い・ら・ぎ" practice vs attested ひらぎ is resolved accurately: the hint steers to the model reading without denying ひらぎ. 04 declares ひらぎ under kanji and word additional readings. Limit: this packet has no Type/Reading grade row for submitted ひらぎ, so acceptance is declared, not observed. |
| `words/柾.md` | CLEAN | CLEAN | Unchanged. Optional: 04 wordAdditionalReadings also accepts まさ and まさめ for the まさき plant card. まさ is attested only for the grain sense, and まさめ standalone only in KANJIDIC2 (柾目 is the attested spelling). This is lenient acceptance of another sense, not a wrong rejection; low priority. |
| `words/抵梧.md` | CLEAN | CLEAN | The new paragraph accurately describes the one-way grading in 24, including kana-only credit on the broad prompts and no reverse allowance. Freshly checked Daijisen and Nikkoku entries support mismatch and incompatibility; Daijisen's related terms include 矛盾. Nikkoku heads both spellings and cites a 1916 Ōgai use. The reviewer did not open the NDL witnesses. R1 options 1 and 4 are moot or acceptable because the illustrations are not presented as models for conversation. [Editorial paraphrase of publisher evidence.] |
| `words/椰子.md` | CLEAN | CLEAN | Unchanged (carried). |
| `kanji/仲.md` | CLEAN | CLEAN | Added row 杜仲茶 とちゅうちゃ (仲 = チュウ) is correct; JMdict 2153390 added. |
| `kanji/子.md` | CLEAN | CLEAN | 椰子 やし under シ is correct; 1568330 added. |
| `kanji/抵.md` | CLEAN | CLEAN | 抵梧 ていご "discrepancy (dated)" under テイ is correct; matches JMdict "dated term". |
| `kanji/茶.md` | CLEAN | CLEAN | 杜仲茶 under チャ is correct; 2153390 added. |
| `words/森.md` | CLEAN | CLEAN | 森/杜 wording and order are now good. A gloss ("when もり means the grove around a shrine, it can also be written 杜") precedes the 鎮守の杜 example, which is natural, as is its translation. "杜 is especially associated with this sense" matches JMdict 1362490 sense 2 s_inf "esp. 杜". Nikkoku 鎮守の森［杜］ is carried. R1 option 2 (awkward road-sign sentence) is resolved by deletion. The hint "One kanji made of three 木" correctly separates 森 from 杜. |
| `words/相違.md` | CLEAN | CLEAN | Fresh assessment: allowing 抵梧 is warranted. The prompt includes "discrepancy", 抵梧 = mismatch (Daijisen/Nikkoku), and both are formal and kango. The prose labels 抵梧 dated, and 意見の相違 is a correct modern recommendation. Existing examples are natural and modern. |
| `words/矛盾.md` | CLEAN | CLEAN | Fresh: best-supported of the three. Daijisen lists 矛盾 among 牴牾's 類語, and Nikkoku's "mutually incompatible" corresponds to inconsistency. "Between two provisions" in older writing is consistent with the sources (NDL witnesses not opened). The modern-usage steer is correct. |
| `words/違い.md` | CLEAN | CLEAN | The prose is accurate: it flags older writing and steers everyday use to 違い. Open concern O1 below is optional, not blocking. |

Open concern O1 (optional, low; confidence moderate). The grading on words/違い.md frontmatter `typing_alternatives: [抵梧]` (03 diff hunk @@ -7) implies more than the senses warrant.
- 違い's core is a neutral difference or distinction; the article itself says it need not judge either side.
- 抵梧 in Daijisen and Nikkoku is specifically a clash or incompatibility; neither lists 違い/相違 as a 類語, while 不一致 and 食い違い are listed.
- Per 20/24, the dated 抵梧 earns Alternative on the 違い head, while the far closer everyday synonym 相違 typed for 違い stays Wrong. A learner could infer 抵梧 is a better substitute for 違い than 相違 is.
- The "discrepancy" half of the shown prompt makes acceptance defensible, so this is not a correctness error.
- Remedy options:
  - (a) Keep 抵梧 only on 相違 and 矛盾; drop it from 違い and adjust the sentence in words/抵梧.md that names 違い.
  - (b) Keep as is. The prose already disclaims everyday substitution.
- I lean (a), but either is acceptable.

Dispositions:
- F1 (tea Daijisen link) was withdrawn in the supplement. The new Weblio link is also valid; CLEAN.
- Option 1 (食い違い exclusion): moot. The reverse prompt "discrepancy in older writing" justifies Wrong.
- Option 2 (森 wording): resolved.
- Option 3 (tea naming / flask): resolved.
- Option 4 (抵梧 example register): acceptable as framed; optional.
- Option 5 (柾 国字): open, optional.
- Option 6 (社 distractor): open, optional.
- Option 7 (ひらぎ graded Wrong): addressed by declaration (04 additional readings) and article prose. Grade acceptance is not observed in this packet; UNVERIFIED as runtime behavior.
- New optional: 柾 word-card acceptance of まさ/まさめ (see row).

Fresh vs carried:
- Fresh: all packet content; kotobank 574142 raw sections (Daijisen core sense and 類語, Nikkoku heading 牴牾・抵梧 with parts gloss and 1916 citation, Jitsū).
- Carried from R1/supplement: kotobank 686935 Daijisen section; Weblio とちゅうちゃ; JMdict 1362490/1922100/1735280/1568330/2153390/2572440 (05 matches); Daijisen ひいらぎ/ひらぎ, まさ/まさき, 杜仲; Nikkoku 鎮守の森［杜］; Kanjipedia/Shin Jigen なりたち for all five kanji; strokes 7/9/9/11/13.
- Not verified: NDL pid 1366085 and 786210 scans; the Shin Jigen print edition; runtime grades for ひらぎ and for 柾 まさ/まさめ; renders/captures in -render (not in read scope); device behavior.