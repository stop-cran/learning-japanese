R4 consistency/quiz-safety and scoped-coverage review complete for 29b709eb3d963b8cdbfceff762a376fea68a0a6b, contentVersion a896e020cb4eb1df, public parent acf0e92b7597125d4f692cd39adf40eaf81367c5. My original dispositions stand. No new in-scope blocking finding. CLEAN below means the assigned article/direct-interaction scope and evidenced supported stock pools, not an arbitrary restricted-pool or handset guarantee.

| Path | Consistency / quiz | Scoped coverage |
|---|---|---|
| kanji/渚.md | CLEAN | CLEAN |
| kanji/渥.md | CLEAN | CLEAN |
| kanji/澪.md | CLEAN | CLEAN |
| kanji/熙.md | CLEAN | CLEAN |
| words/渚畔.md | CLEAN | CLEAN |
| words/優渥.md | CLEAN | CLEAN |
| words/澪つくし.md | CLEAN | CLEAN |
| words/康熙字典.md | CLEAN | CLEAN |
| kanji/畔.md | CLEAN | CLEAN |
| kanji/優.md | CLEAN | CLEAN |
| kanji/康.md | CLEAN | CLEAN |
| kanji/字.md | CLEAN | CLEAN |
| kanji/典.md | CLEAN | CLEAN |

Scope remains eight new articles in full and the changed material/direct interactions of five retained articles, not wholesale revalidation of their inherited prose.

R4 changes checked against actual diff 17 and full common article text:
- 渚 now explicitly distinguishes the selected ON ショ in 渚畔 from standalone なぎさ recognition. This agrees with unchanged quizOnyomi [ショ] and disabled kun questions; it does not pretend the learner is being asked なぎさ.
- 熙 preserves the source reading while explicitly attributing the drying gloss to KANJIDIC2, disclosing Jitsū's contrary original-meaning analysis, and directing the ordinary verb to 乾く. This does not turn a disputed source gloss into ordinary usage or delete frozen metadata.
- 優渥 now gives the imperial couple in the first Japanese example, with aligned kana/translation, and explains deferential acknowledgment without claiming royalty exclusivity. The second example still permits acknowledging gracious words while disagreeing. The two examples need not instantiate two dictionary senses. The source contexts support the distinction; these are authored adaptations, not asserted verbatim quotations.
- 澪つくし adds the attested waka association with 身を尽くし and expressly separates sound-play from the marker's derivation. The physical-marker sense, kanji/kana spelling cue, and actual selected reading remain coherent. I freshly fetched Kotobank's 優渥 and 澪標 pages: their publisher sections independently support the deferential/imperial contexts and the explicitly stated waka pun, respectively.
- All four repairs are body-only in the supplied diff; none is a runtime selector fix. The corresponding 23 article hashes agree textually with the R4 bindings; I did not independently recompute the full manifest or Git object ancestry.

Coverage/consistency retained:
Four new characters and four new words; 16 frozen reading dispositions; four selected questions (渚 ショ ON, 渥 アク ON, 澪 みお KUN, 熙 キ ON). Nine required constituent-word pairs have all 18 directions visible with correct attribution/readings: 渚/畔↔渚畔, 優/渥↔優渥, 澪↔澪つくし, 康/熙/字/典↔康熙字典. No new frozen-baseline pairs activated. The four words each have two actual Japanese examples, kana and English explanations. Meaning exclusions remain 45 for the four kanji and 18 for the four words. Common-word/synonym links do not falsely present ordinary 潤う/楽しむ spellings as containing 渥/熙. 康熙 is the era name, not a literal health-plus-brightness translation. 康煕字典 is acknowledged as the same dictionary, and all-kanji 澪標 reading restrictions are not transferred indiscriminately to printed 澪つくし.

Original residual witnesses are NOT withdrawn or claimed repaired:
- R4 20-current-kanji.tsv and 20-sparse-binding.json again show 渥 ON あく + 凹 only offering おう in 128/128 trials, and 澪 KUN みお + 滴 only offering しずく in 128/128. Publisher headings establish these as genuine same-kind readings. Supplemental/unselected status alone is not a defense against calling a valid reading wrong.
- 渚 ON trials offering す are different: the supporting 渚 す is KUN, not an alternative answer to the explicitly ON question. The raw hit counter is not by itself a semantic finding.
- The isolated two-card witnesses lack the configured stock donors. They are not N1, All, or Starter-padded sessions, nor equivalent to a two-item due queue: the pinned caller supplies stack-wide cards, with padding. The rebound stock/stocked cases report zero corresponding supplemental-reading hits across 37 arms / 2,368 finite trials; recorded donor bounds remain consistent with the earlier source inspection. I found no evidence that R4 makes those synthetic pools reachable in the supported stack flow.
- Accordingly supported-pool disposition stays CLEAN; arbitrary imported/restricted two-card-pool safety is UNVERIFIED, with a demonstrated conditional wrong-answer hazard. If that pool shape is required, the fix belongs in protection of attested reading keys or constraining/skipping that client question, not body copy, meaning-only quiz_exclusions, or silent expansion of frozen metadata.
- R4 base/current word controls preserve the same isolated 州, 広々, 止す rows, while full/reversed pools have no flagged hits. The base binding is the identical published-runtime input, not a claim that its internal candidate identifier equals the Git public-parent SHA. A separate dictionary family for a spelling still requires sense-level comparison. These controls do not establish a B218 regression; no bare 渚 word was installed.

Actual answer/finite-result distinctions retained:
08 installed Type rows show exact target spellings Exact, kana KanaOnly, and the tested near-synonyms Wrong. 澪標 and 康煕字典 are rejected under explicit spelling hints ('One kanji, then three hiragana' / 'use 熙 second'); this is not evidence that the author denied their lexical validity. 少し→ちょっと returns Alternative, so alternatives are not globally ignored. Native UI display of the hints is not established by that TSV. Word reading trials are not Type trials.
R4 result bindings name the exact head/version/manifest 8b698a4db15d96fa38e2ce5ade8bbe8367eb6cb59ea92401afa15f9e58ee8633. They record kanji meaning 45 pairs / 17,280+6,272 trials, word meaning 18 pairs / 22 targets / 13,824+13,824+5,632 trials, and word reading 16 arms / 1,024 trials, with zero flagged collisions. These remain finite recorded JVM results, not my fresh execution or exhaustive random/semantic proof. Three safe options after overlap/fallback can be legitimate; four are not intrinsically required.

Evidence read and limits:
- R4: read shared-read-list.json, then all nine named common files completely: 00, 01, 02-articles-01/02/03, 03, all 735 lines of 04 in bounded ranges, 05, and 17. Read 20-sparse-binding in full, all three raw 20 TSVs, all three 21 JSONs, 22 and 23 in full. Also directly read R4 08 installed Type TSV, 10-gates, 10-lint-scope, 19, gate-audit, the four meaning/reading result-binding JSONs, full kanji-reading-01 output, and 11 render index.
- Firsthand R4 render inspection: mobile-09 (優渥) and desktop-12 (澪つくし). Both show the repaired distinctions readably and identify a896e020cb4eb1df. These are local Python-Markdown browser layouts, not Android rendering. I do not claim firsthand inspection of all 26 R4 screenshots. Original mobile-07/table-right-edge and desktop-10 inspection remains limited to that original packet.
- Original first-hand source work carried forward where unchanged: all 45 complete families, relevant primary dictionary character pages and publisher headings; Diet speech contexts; Osaka council/city distinction; Tokyo library exhibit; three NDL image crops; pinned Android reading selector, ReadingData/ViewModel and stack caller. I did not re-investigate unchanged source families or read another reviewer's report/private history. Fresh R4 publisher fetches supplement, rather than replace, those checks. 21's no-exact-sentence-match screen covers four named pages only, not global originality/native-naturalness certification.
- 19 records 2,285 required authoring pairs and 810/810 frozen active with no missing directions. 22 separately records incremental Android parser inventory 2,339 distinct pairs / 4,678 directions / 3,079 docs, but only 13 docs and 29 directions reparsed; the inventories must not be conflated. The import receipt records R4 version, 4 packages, 11,494 entries, 2,106 kanji, 5,870 words and zero problems. I inspected these records, not a fresh importer/handset run or public delivery.
- Historical lint is NOT clean: 9 errors / 16 warnings (seven historical phonetic key/tag support errors and two inherited 優 absent literal reading rows). Do not relabel exit 1 as passing. Current canonical validation, the 526-test evidence, packaging and local restore are separate recorded evidence, not tests I reran. Original detailed review's raw-word-output limitation also remains: sparse slices 01–02 inspected, not every union slice 03–10; R4 bindings are not a claim to have read/reexecuted all raw union output.
- Snapshot/manifest/ancestry metadata and receipt hashes are accepted as recorded rather than independently regenerated; unpublished candidate was not remotely confirmable in the original API check. No full-device/font/Room/scheduler/UI guarantee, arbitrary-pool guarantee, or declaration of all N1/public authoring complete. No edits or external posts made.