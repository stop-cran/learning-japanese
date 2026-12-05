Snapshot: 98790369cb1f6a32d6b6d3f6b303dcd237744721 (base 07b940e6fa74080a213b242ed3933f0698a1aae4; contentVersion 0b9ae15a0c09faaf; local, unpublished; no uncommitted changes included).

Scope:
- Assigned facets: Comprehensibility (English-speaking learner) and Scoped coverage (assessed separately). Correctness and Consistency/quiz safety were not assigned and remain unreviewed.
- Text artifacts read in full from `b200-packet-98790369cb1f`: `snapshot.txt`, `rubric-01.txt`, `format-01.txt`, `common-01.txt`–`common-04.txt` (all 26 new articles: 10 kanji `韻 須 頑 頒 頻 顧 餓 駆 駒 騎` + 16 words `余韻 必須 韻 頑な 頑固 頒布 頻繁 顧みる 顧客 飢餓 駆ける 駆る 駆使 駒 騎士 騎手`), `reused-01.txt`–`reused-02.txt` (all 12 reused articles: 10 kanji `余 使 固 士 客 布 必 手 繁 飢` + 2 words `しきりに 飢える`), `changed-01.txt` (exact diff for the 12 reused articles), `frozen-01.txt`, `primary-01.txt`, `kanji-餓.md`, and `families-01.txt` lines 1–40.
- Visual artifacts inspected in full from `b200-render-dossier`: all 38 desktop/mobile paired renders (`article-00.png` through `article-37.png`) and all 5 table-edge sheets (`table-edges-01.png` through `table-edges-05.png`, covering all 20 kanji Readings tables `mobile-00-right.png` through `mobile-19-right.png`).
- Model identity (exposed in runtime context): Gemini 4 Neon (`gemini-4-neon`).

Verdicts:
- `kanji/餓.md`: Comprehensibility **NEEDS FIX** | Scoped coverage **CLEAN**
- `words/頻繁.md`: Comprehensibility **NEEDS FIX** | Scoped coverage **CLEAN**
- Remaining 9 new kanji (`kanji/韻.md`, `kanji/須.md`, `kanji/頑.md`, `kanji/頒.md`, `kanji/頻.md`, `kanji/顧.md`, `kanji/駆.md`, `kanji/駒.md`, `kanji/騎.md`): Comprehensibility **CLEAN** | Scoped coverage **CLEAN** (all have complete learner-facing bodies, clear etymology vs. modern-shape mnemonic separation, clear recognition-only vs. practice-selected reading labels, kana support, and cleanly rendered desktop/mobile layouts and right-edge table captures).
- Remaining 15 new words (`words/余韻.md`, `words/必須.md`, `words/韻.md`, `words/頑な.md`, `words/頑固.md`, `words/頒布.md`, `words/顧みる.md`, `words/顧客.md`, `words/飢餓.md`, `words/駆ける.md`, `words/駆る.md`, `words/駆使.md`, `words/駒.md`, `words/騎士.md`, `words/騎手.md`): Comprehensibility **CLEAN** | Scoped coverage **CLEAN** (all have natural translated examples with full kana, accurate kanji/okurigana splits, clear particle/conjugation/register qualifications, and clean desktop/mobile rendering).
- All 12 reused articles (`kanji/余.md`, `kanji/使.md`, `kanji/固.md`, `kanji/士.md`, `kanji/客.md`, `kanji/布.md`, `kanji/必.md`, `kanji/手.md`, `kanji/繁.md`, `kanji/飢.md`, `words/しきりに.md`, `words/飢える.md`): Comprehensibility **CLEAN** | Scoped coverage **CLEAN** (scoped additions integrate cleanly with existing text and render without layout defects).

Findings:
1. **Minor | Comprehensibility | `kanji/餓.md:49`**
   - **Claim and learning impact:** The final bullet in `## Notes` states, `"Being outside the official standard-use reading table is not itself a claim that a reading is invalid or rare."` Unlike `kanji/韻.md` or `kanji/駒.md`, `kanji/餓.md` never mentions anywhere in `## Readings` or `## Notes` *which* reading (`う.える`) is outside the official standard-use (Jōyō) reading table. An English-speaking learner reading the card sees a floating caveat with no antecedent and must guess whether it refers to `う.える`, `ガ`, or an omitted reading.
   - **Remedy:** Name `う.える` explicitly in that bullet (e.g., `"う.える is outside the official standard-use reading table, but that alone does not mean the reading is invalid or rare."`).
   - **Evidence:** Direct inspection of `kanji-餓.md` (lines 36–37, 48–49) and `article-16.png`.
   - **Confidence:** High.

2. **Minor | Comprehensibility | `words/頻繁.md:29`**
   - **Claim and learning impact:** `## Distinctive meaning` states, `"The dictionary also allows an incessant or continual reading, so do not claim that 頻繁 always requires pauses or that it always excludes 絶えず (たえず)."` Across this article and the card set, `"reading"` denotes pronunciation (yomi, e.g. `ひんぱん` in `## How the kanji combine`). Using `"reading"` here to mean *semantic sense/interpretation* creates avoidable lexical ambiguity for a learner.
   - **Remedy:** Replace `"reading"` with `"sense"` or `"interpretation"` (e.g., `"The dictionary also allows an 'incessant' or 'continual' sense..."`).
   - **Evidence:** Direct inspection of `common-03.txt` (`words/頻繁.md`, lines 21 and 29), `article-27.png`, and `primary-01.txt` (JMdict entry `1491050`, single `<reb>ひんぱん</reb>`, glosses `frequent`, `incessant`).
   - **Confidence:** High.

Optional:
- **Authoring/pipeline terminology in learner-facing prose:** Several new cards refer to internal authoring concepts such as `"the metadata dot"` (`kanji/須.md:36`, `kanji/頒.md:37`), `"the pinned source"` / `"the pinned dictionary"` (`kanji/須.md:36`, `kanji/餓.md:37`), `"the frozen source"` / `"frozen metadata"` (`kanji/韻.md:48`, `kanji/須.md:37–38`), and `"priority-marked"` (`words/顧客.md:29`). Because YAML front matter is hidden in the rendered page (`article-10.png`, `article-12.png`), learners see the dot in the Readings table (`すべから.く`, `わ.かつ`) rather than "metadata". Replacing these with plain learner-facing phrasing (e.g., `"the dot in すべから.く"`, `"the dictionary"`, `"common reading"`) would improve clarity without changing scope.
- **Pre-existing hard-wrapped paragraphs in retained articles:** In `article-15.png` (`kanji/飢.md`), `article-20.png` (`words/しきりに.md`), and `article-30.png` (`words/飢える.md`), pre-existing hard line breaks produce ragged mid-line breaks on mobile under GFM `<br>` rendering (not introduced by the B200 edits; `kanji/飢.md` already unwrapped its Metadata line). Unwrapping edited paragraphs in `words/しきりに.md` and `words/飢える.md` is optional polish.

Limits:
- **Visual scope:** Layout verification used the supplied headless Edge + GitHub Markdown API renders (`b200-render-dossier`, `article-00.png`–`article-37.png`, `table-edges-01.png`–`table-edges-05.png`), not an Android/native-phone WebView or live touch-scroll interaction.
- **Unreviewed facets:** Correctness and Consistency/quiz safety (including broad selector/quiz audits) were outside this assignment and remain unreviewed.
- **Supplied evidence:** Dictionary checks (`primary-01.txt`, `frozen-01.txt`) used the frozen packet snapshots rather than fresh external retrieval.