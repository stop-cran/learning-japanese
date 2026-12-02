# B189 reconciliation

Snapshot: corrected signed candidate `ac362b4a642ba9f97fc14feae4636b61cddbd013`, against initial review candidate `672c445d6ca5cef8ba9adb2582fa33a734436013` and delivery base `820171441344d381647139af76c196de3a7a0639`. No uncommitted teaching is included.

Scope: ten new kanji, sixteen new words, eleven reused articles/changes, five focused unchanged comparisons, and their source, navigation, manifest and quiz integration. Initial reviewers were blind and facet-split: actual request/dispatch/response families `claude-sonnet-5.5` (correctness), `gpt-6.2-sol` (consistency and quiz safety), and `grok-4.7` (comprehensibility), each with separate scoped coverage. Original reviewers confirmed the corrected snapshot. Reports and traces are preserved unchanged under `reports/`.

Verdicts: **correctness CLEAN; consistency/quiz safety CLEAN; comprehensibility CLEAN; scoped coverage CLEAN** within these assignments. This is bounded acceptance, not exhaustive linguistic, arbitrary-pool, native-speaker or Android certification.

## Findings and dispositions

| Initial claim and location | Disposition and evidence |
|---|---|
| Claude: minor, unresolved attestation of fragrance example in `words/芳しい.md`, Meaning | **Resolved.** Replace the invented model with a short attributed Kanjipedia 0006341500 example, expanded to 一輪の花が芳しい香りを放つ, with kana and English. JMdict 1578885 supports fragrant かんばしい. Separate かぐわしい 2073750 does not establish a comparative frequency rule. No unsupported “usual,” literary or uncommon label was added. Author retrieval supports the exact clause; reviewers inspected the supplied observation, not a fresh page. |
| GPT and Grok: minor, unexplained なかご/中心 comparison in `kanji/茎.md`, Notes | **Resolved, shared underlying defect.** Explain 茎／中子／中心 under なかご 1695530, core/sword tang, separately from linked 中心／ちゅうしん 1424550. Keep practice くき and frozen readings unchanged. Also simplify the source-only キョウ explanation. |
| GPT: minor missing navigation in `words/細菌.md`, Distinctive meaning | **Resolved.** Link 最近／さいきん; inspect and add complete family 1293780. Its temporal sense, not its nearest/closest sense, is the comparison. Equal displayed reading strings are deduplicated; this was not a demonstrated wrong reading key. |
| Grok: minor jargon in `words/薪.md:28` and `kanji/薪.md:45` | **Resolved.** Replace “kindling branch” with plain overlapping firewood uses. Complete 1365010 gives “usu. まき” for chopped/split logs and a たきぎ-restricted kindling/firewood sense; do not turn this into exclusive material categories. The kanji note also separates standard-table たきぎ from valid outside-table まき. |
| Grok: minor unexplained “stated predicate” in `words/香る.md:20` | **Resolved.** Name the 薫 spelling and explain that 風薫る describes 五月. The model is a seasonal noun phrase, not a complete assertion about May. JMdict 1589830 and attributed Kanjipedia 0001737300 support the spelling and model. |
| Grok: unverified つづらふじ in `kanji/藤.md:44` | **Resolved; missing-source inference withdrawn.** Entry 2464550 was already supplied but not located. Its sense 1 is usually-kana Chinese moonseed; 1208780 is separate conflict/discord かっとう. The corrected note distinguishes them. The original source-discovery limit remains in the report. The later full-file addendum reconfirms 2464550. |

Confidence is high in the localized wording/navigation corrections and the exact inspected family restrictions. The original fragrance concern was medium-confidence uncertainty, not proof that かんばしい was incorrect. No reviewer vote or model reputation substitutes for that evidence.

## Optional refinements

**Resolved through bounded edits:** link 香水 1283060 from 芳香; clarify 艦艇 as naval craft collectively rather than “a warship's boats”; limit 薪能 2146300 to noh at night by a fire rather than adding outdoor; qualify 舟's small/hand-propelled association as the 1602800 tendency; use Japanese 薫風 and its gloss rather than English “kunpuu”; inspect/add complete ボートレース 2004710 and retain its broad boat-race gloss without making it exclusive to motorboats; simplify source-only wording on 藍 and 藤.

**Optional, not adopted:** an unverified dated-register label for 舶来; extra explanations on retained 風, 来 and 態; an additional negative かぐわしくない contrast; exhaustive subsidiary senses for なかご or つづらふじ. Existing explicit かんばしくない teaching remains. Recognition-only and source-only allocations are disclosed, not missing practice mistakes. No frozen reading was removed and no nonexistent example was invented.

The shared 茎 observation occurs in two facets and is not counted twice as a unique discovery. Other useful observations are attributed above within their assigned scopes. Disjoint facets do not support a ranking of models.

## Review delivery and process

All three initial traces verify complete returns of the same 26 new articles. The initial Claude trace contains one response issuing two concurrent reads; that original run remains noncompliant. Its subsequent complete correctness replay was serial, not merely a diff check. All reviewer process intervals are serial.

The corrected packet contains 69 confirmation payloads and 21 common payloads. Claude returned all 21 common files; GPT returned all 69, including the unfiltered 3,668 labels and 211 complete dictionary families. Grok's first confirmation returned 20 of 21 common files completely. `confirm-families-8.txt` had a genuine unread middle, lines 251–499. The failed strict gate was retained. A bounded same-session addendum returned that whole 679-line file, with zero unsuccessful calls, and established no new finding. The verified union is 21 common files, **not** a fresh 21-file replay. `author/grok-confirmation-coverage.json` binds both trace hashes and the packet inventory.

Initial unsuccessful calls: Claude 1, GPT 14, Grok 4. Confirmation unsuccessful calls: Claude 6, GPT 1, Grok 10. The extra Grok coverage read had zero. Range errors are distinguished from denials. Initial GPT's label classification was sampled; its confirmation read/classified the complete supplied dossier.

The seven-report access audit corrects overly broad historical no-retry wording. GPT initially requested the same mistaken outside-packet `labels-29.txt` parent path twice, at different ranges; both were denied and returned no resource content. The original report's blanket denial statement is not adopted as evidence. No successful call followed a denial for the same target, no denied external URL was retried, and permissions were not expanded. Original reports, raw-log hashes, failed gates and the earlier six-report audit remain preserved.

## Mechanical evidence and limits

The correction changes 13 article bodies and **zero front matters, mappings, membership records or reused passages**. All 209 original dictionary families remain, with complete 1293780 and 2004710 added. There are 29 reciprocal mappings, 19 frozen reading rows and 13 selected reading rows/keys. Before initial review, new 艇 exposed valid 態／てい in Starter plus holder; its curated trio became 月・北・小, preserving the original comparison prose, readings, curation and six meaning exclusions. That change was explicitly reviewed initially and in consistency evidence. Claude's later “only links and metadata” shorthand does not accurately describe that original change.

Current validator and batch auditor pass. Raw legacy lint **does not**: 20 errors/40 warnings. Exact base is 2 errors/43 warnings, with 2/39 retained after reference improvements on 来, 船, 風 and 類. Eighteen new errors are obsolete fixed-schema structure/phonetic diagnostics; the sole new alias warning is the source-verified 薫る mapping to primary 香る. Current checks reconcile these exact diagnostics without weakening metadata rules.

The manifest is `e6a09a78d53641b0`, SHA256 `1dafc55c58efc61611c6f548a40d20ff96136b1ec18ff90f68f0c33f0d44da04`: 10,842 runtime hashes, 36 additions, 11 modifications, zero removals. Four deterministic local packages contain 10,843 files and 38,474,298 compressed bytes. Raw Git hashes, normalized runtime hashes and review-payload hashes remain distinct.

Bounded selector evidence covers 33 direct word pairs, 26 direct kanji pairs, 16 word-reading targets, ten reverse meaning prompts and eight reverse reading checks. The unfiltered word-meaning dossier has 39 targets, 3,900 draws and 3,668 distinct labels. No new non-name reverse collision remains; explicit name-only cases remain distinct. Python ports, samples and supplied package records are not native execution or universal semantic safety.

Kanjipedia formation and lexical observations remain author-attributed; independent reviewers did not freshly retrieve those pages. The cards distinguish cited formation accounts from separately labelled modern-shape mnemonics. Claude's confirmation shorthand conflates these two layers; it does not independently verify every historical account or replace the cited author observations. Source-only キョウ and ドウ are preserved without invented non-name examples.

No new checked rare Han occurs in the 26 new articles. No phone/native-speaker or whole-set Android acceptance is claimed. Owner-directed font additions follow completion of all N1 authoring and final reconciliation.

Acceptance is local only at this snapshot. Delivery remains 908/1,228, with 320 absent until exact-SHA CI, immutable-target ZIP integrity, public package verification, signed receipt and issue checkpoint complete. Legacy aggregate ZIP guards warn only; current package, per-file, task-media and export-safety gates remain hard.
