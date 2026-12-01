# Noun-derivation article: independent reviews and reconciliation

Retained on 2026-12-01 from the original reviewers' complete response histories.
The six report bodies below reproduce their responses, including limitations and
optional findings. Follow-up prompts are not included. Reviewer model identifiers
in the table are from tool execution metadata; individual reviewers sometimes
identified only their model family.

## Review identity and scope

| Facet | Agent ID | Runtime model |
|---|---|---|
| Correctness | 30305264-b706-4a4a-b759-2912f8e90cd2 | claude-opus-5.5 |
| Consistency and quiz safety | 9c091618-fff5-4efb-876c-0e6ac327466d | gemini-4-neon |
| Comprehensibility | 3afcd498-aa08-419f-9022-4ee1ecb3ef07 | gpt-6.2-sol |

Primary artifact: `articles/nouns-from-verbs-and-adjectives.md`.
Integration: `README.md`, `articles/tendency-and-noun-suffixes.md`, and `manifest.json`.
The separate card-authoring session owns linguistic reviews of `kanji/安.md` and
`words/安らぎ.md`; this record does not replace those reviews.

- Review base: `a112475de1ebf82d0857d6f7fe19f0ccb6092adf`.
- Initial article raw SHA-256: `B240B4B2E1517CF1E755864ACCCB4C67537E68A1A8FA88E052CAE73FF1FF6C60`.
- Final article raw SHA-256: `8761BEFA87F7157DBC6D389A11A542D8FD4EAFBFC20E3E764595BF29E4273F07`.
- Final article LF-normalized SHA-256: `76587fc9031a004e4dc8332c136aa1de4a7c1eb11b94a98e43937ca41e7567a3`.
- Reviewed combined manifest contentVersion: `25068530b0430416`.
- Reviewed combined manifest raw SHA-256: `F8DE511EA7B20EB61029A03F4EA6EFA073DD92187E6EDBD408634181AA1AFC3E`.

## Coordinator reconciliation

Final correctness, comprehensibility, consistency/quiz-safety, and scoped-coverage
verdicts are CLEAN. The initial comprehensibility NEEDS FIX verdict is preserved
below rather than replaced with its follow-up verdict.

| Finding | Disposition |
|---|---|
| Formal-sounding 約一千メートル | Changed to 約千メートル and corrected its kana. |
| Ambiguous 痛い -> 痛み suffix exemplar | Replaced by independently sourced 重い -> 重み. This does not claim that every account of 痛み as adjective-related is wrong. |
| Checklist privileging word existence over meaning | Revised to require an established word with the intended sense. |
| Unexplained plain form and recap jargon | Added 本を読む / 本を読みます contrast; replaced "proposition" with "whole action or situation." |
| Inclusive 以上 translated as "more than" | Changed to "at least one hundred metres." |
| Optional kana support | Added readings of 安らか and 見える. |
| Optional README placement and reciprocal related link | Moved the article entry after the Grammar group and added the related-article link in the suffix overview. |
| Optional 静けさ note | Not added: 静かさ remains a valid example of the pattern being taught. |
| Optional 実感 translation change | Not applied: the reviewer accepted "appreciated" as written. |
| Optional additional link from the article's さ section to the methods guide | Deferred as nonblocking navigation enrichment. |

The final integration review applies to the combined authoring snapshot above,
not automatically to a subsequent publication worktree. The publisher reported
that upstream main advanced to `24790bd6` and that the isolated
`publish-yasuragi` worktree would preserve the article byte-for-byte but regenerate
the manifest. That new integration needs its own final manifest/link validation;
a different contentVersion after incorporating upstream changes is expected.

The later assessment of potential references on other cards did not change files
and is not part of this reviewed publication batch.

## Correctness: initial report

**Snapshot**

- The file at `repo\articles\nouns-from-verbs-and-adjectives.md` matches the expected SHA-256 hash (B240B4B2…6C60).
- The pasted copy is not identical to the file. At line 117, the file has 「まいにち **すこし** よむことが」, and the pasted copy leaves out すこし. The file is correct, so this doesn't affect the review.

**Scope / reviewer / model**

- This was a blind, read-only review of linguistic correctness, plus a check of whether the article covers its stated scope.
- Model: Claude, Anthropic family.

**Verdicts**

- **Correctness: CLEAN, with minor optional fixes.** None of the issues below is a blocking error.
- **Scoped coverage: CLEAN.** The article covers what it promises: verb stems used as nouns, ～さ, ～み, and the difference between の and こと. It also warns readers not to overgeneralise each pattern.

**Findings**

1. **Low, example naturalness, line 72.** 「約一千メートル」 is grammatical, but 一千 sounds formal or written. In everyday speech and prose, 約千メートル or 約1000メートル is more usual.
   - Fix: write 約千メートル (やく せんメートル).
   - Basis: native usage; I did not check a dictionary for this. Confidence: medium-high.
2. **Low, lexical choice, lines 93 and 137.** 痛み is listed as 痛い + み, but it is usually treated as the noun form of the verb 痛む (the same form as 痛みます).
   - Evidence: Daijisen lists いたみ【痛み／傷み】 with the senses "damage" and "spoilage", which only make sense as coming from the verbs 痛む／傷む. This also links it to section 1, so it is an unclear example of ～み.
   - Fix: replace it with 重み or 弱み, or add a note that it also matches 痛む.
   - Confidence: medium. The Daijisen entry I fetched did not state the etymology outright.
3. **Optional, lexical, line 62.** 静かさ is correct, but 静けさ is the more common established noun.
   - Fix: a brief note would help learners recognise 静けさ.
   - Confidence: high.
4. **Optional, translation, line 77.** 「実感しました」 is translated as "appreciated". A closer rendering is "I really felt / experienced firsthand how useful…". This is acceptable as it stands.

I found no problems with the other material:

- **Forms and readings:** 休み, 帰り, 動き, 安らぎ, 安らか, the な-adjective + さ rule, よさ (not いさ), and 深み meaning "a deep place". The 休み, 帰り, 安らぎ and 深み sense claims match their cited Kotobank entries; the rest I checked from my own knowledge.
- **の vs こと:** the claim that の is required with perception verbs (見える) is correct.
- **Other examples and translations:** 昼休み, 帰りに…寄ります, 深みのある味, 甘みが強い, and の／こと with 好き and 大切 are all natural and correctly translated.

**Limits**

- I fetched only Daijisen's 痛み entry, through Weblio; an attempt to reach it on Kotobank pulled up an unrelated page. I did not open the article's cited sources or the other articles it links to.
- Everything else is based on my own knowledge of Japanese.

## Correctness: follow-up report

**Follow-up review of the revised article (read-only): no regressions found**

**Snapshot:** The file hash matches `8761BEFA87F7157DBC6D389A11A542D8FD4EAFBFC20E3E764595BF29E4273F07` at base commit `a112475…`. Reviewer: Claude (Anthropic family).

**Original findings**

1. **約一千メートル — resolved.** Lines 66–67 now read 「約千メートル」 / 「やく せんメートル」. The sentence is natural and the reading is correct.
2. **痛み — resolved.** There is no 痛 left in the file. Line 88 now has 重い → 重み, "weight; significance or importance". The cited Kotobank page (line 150, 精選版日本国語大辞典) confirms 重み is 「形容詞『おもい』の語幹に接尾語『み』の付いたもの」. It also gives the senses weight (①) and importance or seriousness (④), so the row and the source are accurate.
3. **静かさ / 静けさ — optional, unchanged.** Line 59 is still correct as written.
4. **"appreciated" for 実感しました — optional, unchanged.** Line 70 is still acceptable.

**Changes you didn't list**

- **Line 96:** the translation now says "at least one hundred metres" instead of "more than…". 以上 includes the number itself (100 or more), so "at least" is the more accurate rendering. This is fine.
- **Line 139:** the checklist step now says "a whole action or situation" instead of "an entire action or proposition". This matches the wording in section 4 and is fine.

**Revised verdicts**

- **Correctness: CLEAN.** No regressions.
- **Scoped coverage: CLEAN.**

**Limits:** I only rechecked the edited lines and the new 重み source. I did not re-audit the rest of the article.

## Comprehensibility: initial report

**Snapshot:** HEAD `a112475de1ebf82d0857d6f7fe19f0ccb6092adf`; article SHA-256 `B240B4B2E1517CF1E755864ACCCB4C67537E68A1A8FA88E052CAE73FF1FF6C60` matched before review.

**Scope / reviewer:** Blind, read-only learner-comprehension review. OpenAI GPT family; exact model variant not exposed.

**Verdicts:** Comprehensibility **NEEDS FIX**. Scoped coverage **CLEAN**: all four patterns are introduced and distinguished without promising exhaustive rules.

**Findings** — references are to `articles/nouns-from-verbs-and-adjectives.md`:

- **Medium · Choice · :131–136.** “Is there already a vocabulary word? Use it” makes existence sound decisive. Both 深さ and 深み exist, but the lake and coffee examples (:90–100) show why meaning matters. Start with what the learner wants to express; recommend an established word only if its meaning fits. **High confidence.**
- **Low · Jargon · :112–123, :136.** を helps explain what stays inside the clause, but “plain-form” is never unpacked and “proposition” introduces new jargon in the recap. Label 読む as the plain counterpart of 読みます, and reuse “whole situation” in the recap. **High confidence.**
- **Low · Example accuracy · :94–96.** 百メートル以上 includes exactly 100 metres; “more than” excludes it. Use “at least one hundred metres deep.” **High confidence.**

**Optional:** The Japanese examples read naturally and the kana lines generally support them well. Add readings for 安らか（やすらか） at :47 and 見える（みえる） at :127.

**Limits:** No learner testing or external source/link verification. No files edited or other reviews consulted.

## Comprehensibility: follow-up report

**Snapshot:** Base `a112475de1ebf82d0857d6f7fe19f0ccb6092adf` and SHA-256 `8761BEFA87F7157DBC6D389A11A542D8FD4EAFBFC20E3E764595BF29E4273F07` both verified. No edits.

**Verdicts:** Comprehensibility **CLEAN**; scoped coverage **CLEAN**. OpenAI GPT family; exact variant not exposed.

References are to `articles/nouns-from-verbs-and-adjectives.md`:

| Original finding | Status | Evidence |
|---|---|---|
| Quick-guide choice | Resolved | :135–136 requires a word with the intended meaning and gives distinct glosses. |
| Jargon | Resolved | :112–113 contrasts plain 読む with polite 読みます; :139 replaces “proposition” with “whole action or situation.” |
| Translation | Resolved | :94–96 uses “at least,” correctly including exactly 100 metres. |
| Kana support (optional) | Resolved | :47 and :128 supply both readings. |

**Regression:** None in the checked passages. At :66–68, 約千メートル, やく せんメートル, and the English translation agree.

## Consistency and quiz safety: initial report

**Snapshot:**
- Base commit: `a112475de1ebf82d0857d6f7fe19f0ccb6092adf` (confirmed via `git rev-parse HEAD`).
- Uncommitted working-tree changes: `articles/nouns-from-verbs-and-adjectives.md` (untracked), `README.md` (modified), `articles/tendency-and-noun-suffixes.md` (modified), `manifest.json` (modified).
- Sample hash confirmed: `articles/nouns-from-verbs-and-adjectives.md` raw SHA-256 is `B240B4B2E1517CF1E755864ACCCB4C67537E68A1A8FA88E052CAE73FF1FF6C60` (matches prompt); LF-normalized SHA-256 is `75edb9ec28b3c84be19a9f9f9316a98138b966762a8691cf06cd7f94a8732193` (matches `manifest.json`).
- Manifest confirmed: `manifest.json` `contentVersion` is `a53023e34c67efce`, matching a read-only recomputation via `tools/build_manifest.py` (`exact match: True`). `python tools/validate.py` passed (`0 error(s)`).
- Note on prompt paste vs. disk file: the pasted sample in the prompt omits `すこし` in the kana line of `毎日少し読むことが大切です。` (`まいにち よむことが たいせつです。`), whereas the disk file matching the SHA-256 hash has `まいにち すこし よむことが たいせつです。` at `articles/nouns-from-verbs-and-adjectives.md:119`.

**Scope / reviewer / model:**
- Blind, read-only review of `articles/nouns-from-verbs-and-adjectives.md` and its workspace integration (`README.md`, `manifest.json`, `articles/tendency-and-noun-suffixes.md`, linked companion articles, and related `grammar/*.json` exercise files).
- Primary facet: consistency and quiz safety; secondary verdict: scoped coverage.
- Reviewer/model: Google Gemini family (independent blind reviewer).

**Verdicts:**
- **Consistency & quiz safety:** **CLEAN**
  - **Quiz content:** Explanatory-only article; no quiz/exercise content is present in `articles/nouns-from-verbs-and-adjectives.md`, and no `grammar/` or `curriculum/` files were added or modified.
  - **Cross-quiz safety:** Checked against existing `grammar/productive-descriptions.json` (`さ` formation and `名詞` vs. `動作修飾` items) and `grammar/tendency-noun-suffixes.json` (`み` vs. `さ` items: `楽しみ`, `痛み`, `強み`, `赤み`, `深さ`, `重さ`). Claims in `articles/nouns-from-verbs-and-adjectives.md:53-76,90-108,126-129` and `articles/tendency-and-noun-suffixes.md:111-112` align with the existing keys and rationales without introducing answer ambiguity.
  - **Internal links & anchors:** All 4 outgoing anchors resolve to exact headings (`ease-methods-and-descriptive-forms.md#2-かた-turn-an-action-into-a-method-noun`, `tendency-and-noun-suffixes.md#3-み-and-さ`, `noun-descriptions-and-activities.md#5-give-an-activity-a-noun-like-role`, `koto-wake-and-formal-nouns.md#こと-the-action-event-fact-or-content`), and the reciprocal link at `articles/tendency-and-noun-suffixes.md:112` resolves cleanly.
  - **Index & manifest:** Listed in `README.md:13`; `manifest.json` hashes and `contentVersion` (`a53023e34c67efce`) are deterministically in sync.
  - **Sources:** All 7 external URLs (`articles/nouns-from-verbs-and-adjectives.md:142-148`) were fetched and verified against their attributed entries and claims.
- **Scoped coverage:** **CLEAN**
  - Directly answers its stated title and `README.md:13` question ("How do verb stems, adjective suffixes and clause nominalizers form different kinds of nouns?") across all four overview patterns (`articles/nouns-from-verbs-and-adjectives.md:7-12`), with clear formation rules, contrastive examples, productivity/lexicalization boundaries, a practical 4-step summary (`:131-138`), and links to deeper companion guides.

**Findings:**
- None (no actionable consistency, quiz-safety, or scoped-coverage defects found).

**Optional:**
- `README.md:13` places this cross-level standalone overview between `Japanese adjective foundations` (`README.md:12`) and `Japanese actions, states and time` (`README.md:14`), splitting the four initial N5 foundations guides referenced in `README.md:57` ("begins with these four focused guides"). Moving it after the N5/N4 series or near `koto-wake-and-formal-nouns.md` (`README.md:34`) would keep the four N5 foundations guides contiguous.
- `articles/nouns-from-verbs-and-adjectives.md:51-76` (Section 2, `Adjective + さ`) could optionally link to `ease-methods-and-descriptive-forms.md#4-さ-name-the-degree-or-quality` for learners wanting `さ` practice, matching the link to `#2-かた-...` in Section 1 (`:44`).
- `articles/tendency-and-noun-suffixes.md:220-231` (`## Related articles`) could optionally include `nouns-from-verbs-and-adjectives.md` alongside its inline link at `:112`.

**Limits:**
- Facet-scoped to consistency, quiz safety, and scoped coverage; full linguistic/pedagogical correctness and comprehensibility audits belong to the other blind reviewers.
- No rendered Android/web reader UI check was performed (Markdown and JSON sources only).
- Existing `words/*.md` entries were checked for existence (`休み`, `帰り`, `痛み`), not audited line-by-line beyond consistency with the article's glosses.

## Consistency and quiz safety: follow-up report

**Snapshot (confirmed):**
- Base commit: `a112475de1ebf82d0857d6f7fe19f0ccb6092adf`.
- `articles/nouns-from-verbs-and-adjectives.md` raw SHA-256: `8761BEFA87F7157DBC6D389A11A542D8FD4EAFBFC20E3E764595BF29E4273F07` (exact match); LF-normalized manifest SHA-256: `76587fc9031a004e4dc8332c136aa1de4a7c1eb11b94a98e43937ca41e7567a3` (matches `manifest.json`).
- `manifest.json` raw SHA-256: `F8DE511EA7B20EB61029A03F4EA6EFA073DD92187E6EDBD408634181AA1AFC3E` (exact match); `contentVersion`: `25068530b0430416` (exact deterministic match via read-only `tools/build_manifest.py`).
- `python tools/validate.py`: `0 error(s)`.

**Scope / reviewer / model:**
- Narrow final read-only consistency/quiz-safety and scoped-coverage recheck of `articles/nouns-from-verbs-and-adjectives.md`, `README.md`, `articles/tendency-and-noun-suffixes.md`, `manifest.json`, and incoming links from `words/安らぎ.md` and `kanji/安.md`.
- Reviewer/model: Google Gemini family (same independent blind reviewer; no other agents' reports consulted).

**Final Verdicts:**
- **Consistency & quiz safety:** **CLEAN**
- **Scoped coverage:** **CLEAN**

**Findings & Reconciliation:**
- **Prior findings:** None (no actionable defects in initial review).
- **Prior optional items resolved:**
  - `README.md:43`: article row moved to the end of the Grammar table, restoring the contiguous four N5 foundations guides at the top.
  - `articles/tendency-and-noun-suffixes.md:237`: reciprocal link added under `## Related articles` alongside the inline link at `:112`.
- **New findings:** None.

**Evidence:**
- **Quiz safety:** Explanatory-only article; no quiz/exercise files added or modified. Replacing `痛い→痛み` with `重い（おもい）→重み（おもみ）` ("weight; significance or importance", `articles/nouns-from-verbs-and-adjectives.md:88`) aligns with `articles/tendency-and-noun-suffixes.md:107` and `grammar/tendency-noun-suffixes.json` (`重さ` vs. `重み`), introducing no answer ambiguity. The other article edits (`:47` `安らか（やすらか）`, `:66-67` `約千メートル`, `:96` `at least`, `:113` plain vs. polite `本を読む`/`読みます`, `:120` verified `まいにち すこし よむことが たいせつです。`, `:128` `見える（みえる）`, `:135-136` sense-dependent checklist) remain consistent with all linked companion articles and existing quizzes.
- **New source verified:** `articles/nouns-from-verbs-and-adjectives.md:150` (`https://kotobank.jp/word/%E9%87%8D%E3%81%BF-454930`, 精選版 日本国語大辞典) fetched and confirmed: explicitly states `形容詞「おもい」の語幹に接尾語「み」の付いたもの` and gives weight (`目方。重量。また、重い感じ。`) and significance/importance (`重大さ、重要性…`) senses.
- **Links & anchors:** All 4 outgoing anchors (`articles/nouns-from-verbs-and-adjectives.md:44,108,130,131`) remain intact. Incoming links in `words/安らぎ.md:53` (`../articles/nouns-from-verbs-and-adjectives.md`), `kanji/安.md:49` (`../articles/nouns-from-verbs-and-adjectives.md`), and `articles/tendency-and-noun-suffixes.md:112,237` (`nouns-from-verbs-and-adjectives.md`) all resolve cleanly.
- **Manifest & README counts:** `manifest.json` hashes verified for `articles/nouns-from-verbs-and-adjectives.md`, `articles/tendency-and-noun-suffixes.md`, `words/安らぎ.md`, and `kanji/安.md`. Disk `words/*.md` count is `5,329` (`4,675` with `jlpt: [1-5]`, `654` unlevelled), matching `README.md:244` (`5,329`) and `README.md:481` (`654`, with `672+636+1625+1739+3+654 = 5329`).

**Optional:**
- Prior optional suggestion to link `ease-methods-and-descriptive-forms.md#4-さ-name-the-degree-or-quality` from Section 2 (`articles/nouns-from-verbs-and-adjectives.md:51-76`) remains nonblocking/optional.

**Limits:**
- Scoped strictly to consistency, quiz safety, and scoped coverage of the article/index/cross-link integration; `words/安らぎ.md`, `kanji/安.md`, and `docs/yasuragi-sources.json` were not reviewed for linguistic content (only incoming links and manifest hashes checked).
- No rendered Android/web UI check performed.
