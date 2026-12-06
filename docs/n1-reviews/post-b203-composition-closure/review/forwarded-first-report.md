## Snapshot

**Bounded verdict: CLEAN. No must-fix findings.** This is an independent, blind editorial review of the five existing-card edits, not certification of the wider collection.

- Candidate: `549483ef6887f10b43dccea990bde2bf0f69511c`.
- Accepted base supplied: `6586265e3d0193a3f214f953492b3aa72555e182`.
- contentVersion: `e07236a3d68896a4`.
- Verified inventory SHA256: `cda79e4c0ad3e11bfcd6666c3053b6f71a4c55e34c55501dded567aa36ffb386`.
- Serial hash verification passed for all nine inventory-bound text artifacts, including byte lengths, and all ten captures against snapshot.json. The packet identifies a signed, unpublished local candidate; I did not independently verify its Git signature or publication state.

## Scope

Read snapshot.json and inventory.json first, then read all eight requiredTextFiles completely, once each: current-01.txt, baseline-01.txt, diff-01.txt, related-01.txt, related-02.txt, jmdict-01.txt, contracts-01.txt and sources.json. No required text was truncated.

Exact supplied coverage:

- All five current word cards, each L1–38, and all five baseline cards, each L1–34; complete six-file diff, including manifest.json.
- Complete related cards: kanji/合.md L1–47; 唱 L1–41; 啓 L1–41; 喚 L1–40; 喪 L1–42; 嗣 L1–39; 失 L1–49; 子 L1–73; 発 L1–50; 起 L1–48; words/コーラス.md L1–40; words/失う.md L1–35.
- Complete supplied expanded JMdict families: 1211270 L1–22; 1250040 L1–25; 1284870 L1–31; 1307030 L1–13; 1399290 L1–22.
- Actual contract excerpts: .github/instructions/content-structure.instructions.md L1–95; README.md L583–593; docs/content-format.md L160–219.

Facets: contextual constituent meaning and relation, full-card consistency, qualified usage claims, citation fit, scoped coverage, English comprehensibility, preservation, quiz-safety impact and captured layout.

Fresh source inspection: fetched the supplied URLs and inspected the actual headed Digital Daijisen entries for all ten characters and all five compounds, plus the Seisenban Nihon Kokugo Daijiten 喚起 entry. Also checked that the updated JMdict project URL resolves. These were fresh inspections of returned publisher text, not search summaries. The JMdict XML families were supplied pinned evidence, not freshly downloaded dictionary data. Unrelated page sections and long synonym/footer tails were not exhaustively read.

Model exposure: Auto routing is advertised; the concrete response model is not exposed and is not inferred.

## Verdicts per file

| File | Correctness | Scoped coverage | Comprehensibility |
|---|---|---|---|
| words/合唱.md | CLEAN | CLEAN | CLEAN |
| words/啓発.md | CLEAN | CLEAN | CLEAN |
| words/喚起.md | CLEAN | CLEAN | CLEAN |
| words/喪失.md | CLEAN | CLEAN | CLEAN |
| words/嗣子.md | CLEAN | CLEAN | CLEAN |
| manifest.json, supplied diff only | CLEAN | CLEAN | CLEAN |

Evidence behind the card verdicts:

- **合唱, L24–38:** “together/combine” modifies the singing activity, rather than being a detached pair of glosses. Daijisen’s [合](https://kotobank.jp/word/%E5%90%88-61351), ガッ・カッ branch, and [唱](https://kotobank.jp/word/%E5%94%B1-530400), sense 3, explicitly include 合唱. The [compound entry](https://kotobank.jp/word/%E5%90%88%E5%94%B1-45243), senses 1–2, and supplied JMdict 1284870 support the musical focus and contrast with solo singing. The card does not assert a technical requirement to sing one melody or in unison.
- **啓発, L24–38:** [啓](https://kotobank.jp/word/%E5%95%93-488052), sense 1, supports teaching/guiding, and [発](https://kotobank.jp/word/%E7%99%BA-602161), ハツ sense 6, supports bringing to light and explicitly lists 啓発. The explanation relates these to developing understanding, consistent with the [compound definition](https://kotobank.jp/word/%E5%95%93%E7%99%BA-489165). “Emphasizes” avoids an absolute prohibition on informational uses. This is a modern semantic explanation, not a claim to reconstruct the word’s historical formation.
- **喚起, L24–38:** [喚](https://kotobank.jp/word/%E5%96%9A-469063), sense 2, and [起](https://kotobank.jp/word/%E8%B5%B7-40152), sense 2, both list 喚起 under the selected meanings. Calling something into activity coheres with the attention/interest examples. At the [compound URL](https://kotobank.jp/word/%E5%96%9A%E8%B5%B7-469424), the separately headed Seisenban entry explicitly records waking someone by calling and supplies the 1403 蕉堅藁 example. L34 reports historical attestation without claiming that this use is common today or that it is now impossible.
- **喪失, L24–38:** Daijisen’s character entries for [喪](https://www.weblio.jp/content/%E5%96%AA), ソウ sense 2, and [失](https://www.weblio.jp/content/%E5%A4%B1), first character entry, sense 1, explicitly associate 喪失 with losing. The synonymous/reinforcing relation is clear. Selecting 喪’s loss sense does not prohibit bereavement as a possible context. The [compound’s general loss entry](https://kotobank.jp/word/%E5%96%AA%E5%A4%B1-552444), rather than the separate book-title entry, supports the citation. The card does not convert the source’s tendency toward abstract objects into an absolute restriction.
- **嗣子, L15–38:** [嗣](https://www.weblio.jp/content/%E5%97%A3), first character entry, sense 1, means succeeding and explicitly lists 嗣子; [子](https://kotobank.jp/word/%E5%AD%90-3235), シ sense 1, supports child. The role-modifier relation is explicit and matches [Daijisen’s 嗣子](https://kotobank.jp/word/%E5%97%A3%E5%AD%90-73182), 家を継ぐべき子. The full card narrows generic English “heir” to the family context without inventing an eldest-son, biological-child-only or modern-frequency restriction.

The supplied JMdict families confirm all five written forms/readings, the cited sense counts and the stated priority-tag presence/absence. They are not being used as constituent-etymology evidence.

**Rendered readability:** Individually inspected the actual pixels of desktop-00.png through desktop-04.png at 1280px and mobile-00.png through mobile-04.png at 390px, in the snapshot’s card order. All ten are CLEAN within this capture scope: headings, Japanese examples, kana, translations, added explanations and source notes remain visible; no observed clipping, overlap or missing-glyph boxes. Mobile headings and long source labels wrap without losing text. This is GitHub Markdown API plus local CSS, not Android/phone acceptance.

## Findings

**None requiring correction.** No evidence-backed correctness, preservation, scoped-coverage or comprehensibility defect was identified in this candidate. CLEAN means no actionable defect found within the stated evidence, not exhaustive certification.

## Consistency and quiz-safety impact

**CLEAN for the diff’s impact.** All five identities, front matter, titles, readings, kanji lists, tags, exclusions, examples and original reading/comparison paragraphs are unchanged. The original reading paragraph moves from baseline L24 to current L26; the comparison paragraph moves from L28 to L30 without wording changes. Only composition explanations, references and the two qualified distinctive-meaning paragraphs change.

The supplied related cards do not conflict with these additions. The existing 合唱/コーラス and 喪失/失う exclusions remain intact. Under the supplied content-format contract, the diff changes no quiz answer label or selection metadata; no new semantic conflict is introduced by the prose. This is not a new audit of the complete quiz pool or app fallback behavior.

The manifest diff changes only contentVersion and the five corresponding word hashes. Each new hash matches the candidate hash printed with that complete card; the version matches snapshot.json. I did not recompute the whole manifest hash or contentVersion algorithm from repository files.

## Optional

**Non-blocking, later enrichment:** words/喪失.md L34 could mention that 喪失 is often used for abstract losses. Daijisen explicitly says 多く抽象的な事柄についていう, and both current examples illustrate that tendency. This would improve usage guidance, not repair a false statement; retain “often,” not “only.” No edit is required for this composition-maintenance candidate.

## Limits

No supplied file/image access was denied, no image limit prevented inspection, and no consequential headed publisher entry was unavailable. One oversized web-fetch output for 合 was read through its tool-generated text output in a bounded range; no supplied artifact or capture was copied, transformed or re-encoded.

Consequential matters considered but declined to certify:

- Historical word/character etymology, including 啓発’s Analects derivation: the candidate teaches contextual meanings, and character glosses are not proof of historical formation.
- Present-day frequency, rarity or production suitability of literal waking 喚起 or 嗣子: historical examples and JMdict priority flags do not settle those corpus questions.
- Exhaustive subsidiary senses, technical choral taxonomy, or historical Chinese succession law: unnecessary for the bounded learner-card focus; musical 合唱 is not presented as an exhaustive dictionary entry.
- All unrelated assertions on the twelve context cards, all possible synonym/exclusion pairs, the historical 411-card candidate and other batches: outside this review’s coverage.
- Git signature/publication verification, full-manifest regeneration, application behavior, Android/Compose/fonts, physical-phone usability and interactive accessibility: not established by this packet or these browser captures.

No application tests were rerun for this prose-only review. Execution was serial; no subagents/background work, repository or packet edits, Git changes, publication or issue creation occurred.