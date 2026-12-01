# B171 review reconciliation

**Snapshots:** initial `7ec982034f0d9b1e8add4c90f83921eb867cc336`; corrected and
confirmed `3460524449213393dde54edca395a526e0e5bd8f`; integrated
`9fc694f969c4621df3be8a0e301558143f279233`.
The integration incorporates upstream `24790bd68d88ac9a7aaa8dfefefefe85762c92a9`
and preserves all 39 reviewed runtime blobs byte for byte. `selectionBase` stays
`beca991c03d66578b2abccce7f29de1c4a2ab983`; both batch `baseCommit` fields now
identify the integrated upstream.

**Scope:** ten new kanji (戒, 戯, 扉, 扶, 抄, 把, 抑, 披, 抹, 露), ten new word
articles and nine changed reused articles. The blind initial reviewers shared
the complete twenty-article sample, source access and rubric. Claude Sonnet 5.5
reviewed correctness; GPT-6.2 Sol reviewed consistency and quiz safety; Grok 4.7
reviewed comprehensibility. Each also reviewed scoped coverage. All three original
reviewers then read the complete twelve changed articles, actual diff and bounded
confirmation evidence in their own sessions.

**Verdicts:** correctness **CLEAN**, scoped coverage **CLEAN**, comprehensibility
**CLEAN**, and consistency/quiz safety **CLEAN** within the explicitly modeled
paths. The complete reports retain the initial findings and evidence-access
limits. These are bounded judgments, not exhaustive linguistic or app acceptance.

## Findings and dispositions

| Observation | Disposition and evidence |
|---|---|
| 把握 can draw the control branch of 抑制 or 支配 | **Resolved.** Four directed checks reproduce the two pairs; one-sided exclusions on 把握 block both orientations. Complete families 1470910, 1547290 and 1310270 support the overlap, not unrestricted Japanese interchangeability. |
| 扶養 can draw support/maintenance labels from 応援 or 維持 | **Resolved.** Direct exclusions retain the dependent-support lesson. Before/after checks cover both orientations; the demonstrated ambiguity was Japanese-to-English. Families 1496990, 1179840 and 1158450 support the finding. |
| 本 cited common-noun JMdict 1755110 for the existing 山本 surname | **Resolved.** The citation is removed from common-word evidence; the separate names entry supports やまもと【山本】 as a surname. The existing example and metadata remain. The JMdict-only scanner still finds the homograph and is explicitly not treated as a missing surname source. |
| 握's KANJIDIC2 date was separated from its source | **Resolved.** The date is adjacent to KANJIDIC2 again. |
| 曲's script allocation lacked independently accessible evidence | **Resolved from supplied exact-entry evidence.** The author inspected Daijisen's character entry, sense 7, with 戯曲 as an example. The Chinese-opera sense is explicitly outside this article. The reviewer hypothesis did not establish a false allocation. |
| 把's exact Joyo row was not fetched by reviewers | **Resolved from supplied official-table evidence.** Physical page 124 has 一把（ワ）, 三把（バ）, 十把（パ）. These identify 把's reading within each expression, not the whole pronunciation. No teaching change was necessary. |
| 抹's powder sense was not independently fetched | **Resolved from supplied exact-entry evidence.** Daijisen sense 3 names 抹茶. A narrower KANJIDIC2 English keyword list is not a contradiction. The word article now identifies sense 3. |
| 戒's precept sentence lacked a matching reading gloss | **Resolved.** The existing 戒め いましめ row adds the precept sense, with a plain explanation, supported by 1609250 sense 2. |
| Reused 曲 introduced 戯曲 without bridging from bend/music | **Resolved.** A concise script-sense paragraph explains the new example. |
| Reused 養's constituent inventory omitted 扶 | **Resolved.** The inventory now includes 扶 in 扶養. |
| 暴露's peripheral physical/specialist discussion was unillustrated | **Resolved by narrowing.** The lesson retains two disclosure examples and dictionary recognition of 曝露. The original qualification did not establish a strict spelling-to-field split; this review does not endorse that characterization. No specialist terminology prescription or invented technical example is added. |
| ざれる's old refinement gloss and 披露's reading warning were hard to parse | **Resolved.** The old, restricted meaning is stated in plain English; ひろう explicitly has a long final vowel. |
| Manifest integration and reverse-kanji paths were missing from the first packet | **Resolved within supplied evidence.** The confirmation includes exact local archive/manifest hashes, actual legacy meaning fallback ties, and bounded reverse reading checks. This is not a live-loader or arbitrary-pool claim. |

Shared observations are deduplicated across findings, optional notes and limits:
the surname citation and source date were noticed by Claude and GPT; the precept
and 曲 bridge by Claude and Grok; the character/table source-access limits overlap
across reports. GPT identified the four useful direct word pairs and requested
the missing mechanical evidence; Grok identified the 養 inventory and proposed
narrowing 暴露. The assignments differ, so this is not a model ranking.

**Optional, not blockers:** Russia/あらわ on 露; extra outside-metadata readings;
a different 抄本 example or legal-name expansion; qualifying its appearance on
the N5 本 card; a papermaking example on 抄; shorter tables; citation consolidation;
removing mirrored exclusions. The reviewer's rarity description of 開扉 is not
an independently established frequency claim and is not added to teaching.
警戒–防止 and 披露–通知 remain non-findings, not manufactured exclusions.

## Evidence and integration

Initial and confirmation reports and sanitized execution traces are preserved
unchanged. All six runs used the requested family in both dispatch and responses;
process intervals do not overlap and each response made at most one tool request.
All twenty original sample files were returned completely to every initial
reviewer. All required bounded confirmation files were returned completely.
These observations establish coverage and attribution, not comprehension.

The integrated tree passed the content validator, all 485 tooling tests, exact
batch audit, bounded quiz checks, budget guard and grammar vocabulary check.
New B171 articles have zero lint errors or warnings. The two full-legacy-lint
omissions, 曲 `くま` and 警 `いまし.める`, reproduce unchanged at the integrated
upstream and remain baseline limitations. Metadata scanning has the intentional
山本 homograph report plus four substring-only reports.

The word-option, reading-exposure, reading-option and meaning-safety outputs
are byte-identical before and after integrating upstream. The combined local
archive verifies 10,203 runtime hashes: 30 additions, nine modifications and
no removals relative to the integrated upstream. Its content version is
`b639dc08911cdace`. The newly adopted package builder also passed its two-build
reproducibility and full verification check. Exact remote CI, legacy ZIP and
package-release receipts are separate publication gates, not assumed here.

## Limits

The initial reviewer web fetches were denied; the author's later dictionary and
official-table inspections are supplied evidence, not fresh reviewer fetches.
Raw execution logs stay in the session; published traces omit private runtime
instructions and copyrighted page bodies.

Reverse reading coverage is limited to the retained ports, modeled pools and
available KANJIDIC2/JMdict inventory, not a fresh character-dictionary sweep of all
old cards. Name-only cases remain outside the nanori scope: forward 露 cases and
the additional-holder 納/ろ case are disclosed. Nine latent forward collisions
are not drawable in the tested pools. No newly drawable non-name collision was
established.

No native-speaker, phone, Android or whole-set acceptance is claimed. The twenty
new articles contain no characters in the checked RareHan ranges; this does not
resolve the earlier font/test gap in
[stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147).
Before publication, delivery remains 728 of 1,228 additions, with 500 absent.
