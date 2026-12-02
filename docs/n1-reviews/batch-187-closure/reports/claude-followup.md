# B187 Original-Reviewer Confirmation (Correctness Facet)

## Snapshot
- Confirms B187 `7dee7e709acf242ef50523799c02bf01d68d6863` against `b4a04a61402e984d4002d4b7d054ab9ad4832148`.
- I read all common files serially:
  - the 7 article files, the diff, the comparison files and the external and source-evidence files;
  - the frozen metadata;
  - families 1–11 (the 244 families);
  - the original `sources-sources.txt`.
- No commands, edits, delegation or web retrieval.

## Scope
Correctness only: readings, allocation, restricted senses, constructions, examples, formation claims and scoped coverage. Comprehensibility and quiz-safety/consistency are not reviewed.

## Verdicts
- **Correctness: PASS.** No demonstrated defect remains in the 13 changed articles or in the full set of 30 new and 21 reused articles.
- **Scoped coverage: PASS.**
  - Frozen readings, levels and primary identities are unchanged (confirm-frozen).
  - Reading-safety additions are supported by Kanjipedia headers or JMdict:
    - 羅: あみ, つら.なる, うすぎぬ.
    - 肖: に.る, かたど.る.
    - 肢: てあし, あし.
    - 肪: ホウ, あぶら.
  - 聴す is correctly kept as a qualified, source-only explanation because JMdict 1232870 marks it search-only.

## Reconciliation
| Item | Disposition | Basis |
|---|---|---|
| **F1** 太る flagged rare | **Resolved** | `kanji/太.md` now reads "太る — gain weight" with no flag. Only 肥る is rare (JMdict 1408220). 肥 and `words/太る.md` correctly keep it on 肥る. |
| **F2** 試聴 as "spelling" | **Resolved** | `words/視聴.md` now says "different word with the same reading". JMdict 1312520 is a separate entry, and the 視聴 してい is obsolete in 1312070. |
| **U1** Kanjipedia-only claims | **Partially resolved** | Author-inspected observations, supplied in `sources-sources.txt` and the confirm-source-evidence characterEntries (see below). I did no fresh retrieval, and my denied fetch was not retried. |
| 経典 scope | **Resolved** | "Buddhist sutras or other religious scriptures" matches 1251620: "scriptures (Bible, Koran, etc.)". |
| 肝 カン disposition | **Resolved per your statement, not verified** | The quiz disposition file is not among this round's common files. |
| 肥やし pattern | **Withdrawn as a defect; optional** | も substituting for を is valid. The text is unchanged. |
| 耐震工事 | **Resolved** | It is explained as a productive combination of 耐震 (1410370) and 工事 (1278130), with no dictionary attestation claimed. Both are verified in the families. |
| 猫が少し肥えた, 忍耐 vt, 羅列 nuance, bare 耐震の | **Optional, unchanged** | Not required changes. 耐震 is adj-no per JMdict, so the bare use is valid. |

**U1 detail (attributed observations, not fresh retrieval)**
- **Supported:**
  - 羅: the Kanjipedia header lists only ラ; うすもの is independently verified by JMdict 1690510.
  - 肪: additional ホウ and あぶら.
  - 肢: てあし, with JMdict 1404630 supporting 肢/あし (the transport sense is restricted to 足).
  - 肖: additional readings, consistent with JMdict 1351450 (usually kana).
  - 聴: additional テイ and ゆるす.
- **Uncertainty preserved:**
  - The 翁 Noh-mask and ceremonial uses rest only on the supplied kotoba 0000525800 observation. JMdict 1576720 does not support them. I treat this as source-attributed and acceptable, not as a defect.
  - The 聴 "headstrong/naughty" glosses stay frozen-source-only, and the articles do not assert them.

## Findings
- **No demonstrated defects.**
- **Regression check:** none found in the 13 diffed articles.
  - 聞く/聴く "official questioning" matches 1591110 sense 3.
  - 訊く matches 2843441.
  - The 羅 textile row matches 1690510.
  - The 肖 usually-kana note matches 1351450.
  - The 肢/足 restriction matches 1404630.
- **Guarded pairs:**
  - 肝/臍: 1571170 sense 3 (center, most important part, main point) is unrestricted, and its central-bump sense 2 is restricted to へそ/ヘソ.
  - 肝心/主要: 1590870 includes "main", and 1326320 is main/principal.
  - Both are bounded by exclusions and are not asserted as synonymy.

## Per-article dispositions
**All CLEAN** for correctness and scoped coverage.
- **New kanji (10):** 羅 翁 耐 聖 聴 肖 肝 肢 肥 肪.
- **New words (20):** 四肢 忍耐 神聖 網羅 羅列 翁 耐震 聖書 聴覚 肖像 肝 肝心 肝臓 肥える 肥やし 肥やす 肥料 脂肪 視聴 選択肢.
- **Reused kanji (18):** 像 列 四 太 心 忍 択 料 書 神 網 聞 脂 臓 視 覚 選 震.
- **Reused words (3):** たえる 太る 聞く.
- **Unchanged comparisons:** 臍 and 主要 are CLEAN and match their families.

## Optional
- Add one clause in 肝 and 肝心 saying why 臍 and 主要 are excluded. They currently appear only as an exclusion and a related-entry citation.
- Reword 猫が少し肥えた to 太った.
- Add a 忍耐 vt example.
- Add an example of the bare 耐震の form.
- Add a short note that 肥やし's Nを…にする pattern also takes も.
- The kanji/太.md Readings table separator row lacks a leading pipe. This is pre-existing and unchanged.

## Limits
- No fresh independent retrieval. Kanjipedia and kotoba points rest on supplied author observations.
- The updated 肝 カン disposition is not verifiable from the common files.
- The 肥 note about the app grouping readings by shared stem こ and queuing こえる is app-behavior, not lexical, and is outside this facet.
- Frozen metadata, including the grade values, is taken as given.
- No native or device approval.
