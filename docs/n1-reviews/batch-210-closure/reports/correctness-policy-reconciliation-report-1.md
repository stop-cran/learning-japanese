B210 correctness: policy-reconciliation addendum (snapshot bb68643ca658ebbc8b895b06778a4246c76bdfed, unchanged). This is post-initial reconciliation, not a blind initial review. My initial report and first addendum stand except where noted below. Model: Claude Opus 5.5 (claude-opus-5.5).

Reads (strictly serial, read-only, nothing denied, no nested agents)
- All 12 files of b210-policy-reconciliation-bb68643ca658, read in full:
  - 00-scope.txt and inventory.json
  - policy-provenance.json
  - 01-original-row-justifications.json
  - the three policy comment bodies (6971336084, 7058679348, 7112026459)
  - the B159 excerpt
  - 03-b162-existing-variant-example.json and 04-b162-mechanism-introduction.diff
  - 05-bindings.json
  - 02-current-audit-excerpts.txt
- A mechanical scan of all 114 entries in the shared packet's primary-01 and families-01..05. For every spelling containing 捷, 捺, 敦, 斐 or 於, I listed ke_pri, ke_inf, and the reading's re_pri and re_inf.
- One grep of the packet for 斐 reading data:
  - catalog-kanji-15.txt:34
  - common-01.txt:192-193
  - source-characterEntries-01.txt:74

Which policy governs which question
- **B136 (comment 6971336084):** this cohort rule adds no articles and is historical as a selection rule. Only its quiz test survives, through B156 point 5: no quizzing of ateji spellings, gikun readings or name-only readings. It does not govern support-word choice.
- **B156 point 2 (comment 7058679348):** this is the governing support rule. It applies in this order:
  1. Reuse an existing article that suits, after checking its spelling, reading and senses.
  2. Otherwise prefer a tagged JMdict spelling. Use an untagged word only "where none exists", with a reviewed row justification.
  3. In all cases, no irregular, rare, outdated, ateji or gikun mark, and the reading must be a KANJIDIC2 reading of the kanji.
  4. A word showing the kanji's main meaning is preferred.
- **Owner extension (comment 7112026459):** adds news2 and spec2 as qualifying tags. That matters only for 押捺. B159's four-tag list is historical.
- **B162 mechanism (commit 4dcff959):** the audit accepts reuse through an alternate spelling of an article that has kanji when the alternate:
  - contains the card's kanji and appears in the article text;
  - shares the article's reading;
  - passes teachable_lexical_pair together with the model spelling for the mapped sense.
  The 落ちる/墜ちる precedent uses it: the alternate is untagged and only the model spelling carries ichi1/news1. The helper proves only the shared spelling, reading and sense. It does not establish usefulness, rarity or the justification, so I assess those below.

Dispositions

1. **捷 → 敏捷 1491080 (ショウ): RESOLVED.**
   - No tagged, unflagged 捷 spelling exists:
     - 捷利 1346240, 戦捷 1390310, 大捷 1414100, 必捷 1487530 and 連捷 1559560 have tags on the reading only, and each 捷 spelling is marked rarely used.
     - 捷い 1404975 is rare (the tags belong to the reading はやい).
     - 捷い/敏捷い 2009400 are both rare.
   - So the untagged route is open. Untagged, unflagged alternatives include 捷径, 捷報, 軽捷, 勁捷, 簡捷, 奇捷 and 捷し.
   - 敏捷 is unflagged in both spelling and reading. It shows 捷's main meaning (quick), and 敏 has a card.
   - The author's justification matches the family. Correctness: CLEAN.

2. **斐 → 斐然 1903740 (ヒ): RESOLVED, with a disclosed note.**
   - The only tagged spelling containing 斐 is 甲斐 1280250 (spec1), which is marked ateji, so it is excluded.
   - Note: 生き甲斐 1378550 carries ichi1 and has no form-local mark. The packet records イ for 斐 (catalog onyomi ["ヒ","イ"]; the card calls it a character-dictionary reading). A literal reading of "where none exists" could therefore count 生き甲斐 as a tagged candidate.
   - I accept the row justification for two reasons:
     - The い in いきがい exists only through the ateji 甲斐. JMdict flags that compound in its own entry, and the policy excludes ateji.
     - The policy prefers a word showing the main meaning, which is patterned beauty. 斐然 shows it; 生き甲斐 does not.
   - The card keeps イ source-only and unquizzed, which is the conservative choice.
   - Correctness: CLEAN. The 生き甲斐 point is disclosed in case the owner reads the "none exists" test literally.

3. **敦 → reused 惇厚.md through 敦厚 (1614860 sense 1, トン): RESOLVED.**
   - Point 2 checks existing articles first, and that branch carries no tag requirement. B162's 墜ちる reuse applied it with an untagged alternate.
   - No tagged, unflagged 敦 spelling exists anyway: 倫敦 is ateji and rare, and its gai1 is on the reading ロンドン. 敦朴, 敦樸 and 敦睦 are also untagged.
   - 敦厚 is unflagged and shares the reading とんこう and sense 1 with 惇厚. The irregular-usage flag on 敦煌 belongs only to that spelling.
   - The audit enforces that 敦厚 appears in the article text. My initial full read of the retained 惇厚 article and its diff found no defect; I did not re-read it this round. 敦厚 shows 敦's sincere, kindly meaning.
   - Correctness: CLEAN. Whether a 惇-titled article serves 敦 learners well is a matter for the comprehensibility and consistency facets, not correctness.

4. **於 → 正義の名において through 正義の名に於て (1887480; 於 = おい before て): PARTIAL. UNVERIFIED in policy interpretation only; linguistically CLEAN.**
   - What is established:
     - No tagged, unflagged 於 spelling exists. The spec1 of において 1009550 is on the reading, and both spellings に於いて and に於て are marked rare. ああ 1565440 has only search-only spellings. 於いて and 於て 1178920 are rare.
     - So the untagged route is open. 1887480's 正義の名に於て and its reading are unflagged.
     - The shared reading and sense with the model spelling satisfy the B162 mechanism.
     - Of the other unflagged candidates, 信頼の於ける 2584110 would mislead (the verb there is 置ける), and 全てに於いて 2853570 is a comparable, editorially optional choice.
   - What is unresolved and consequential:
     - The short written form に於て (1009550) and 於て (1178920) are marked "rarely used kanji form" in their own entries.
     - Form-local marks do not transfer, so the literal point 2 mark check passes.
     - But accepting this sets a precedent: a kanji whose every short form is rare-flagged gains support through an unflagged containing expression.
     - The row justification explicitly disclaims a waiver and asks for review of exactly this. Whether the policy means the mark check to be form-local in this sense is an owner-level interpretation that the governing text does not settle.
   - Learner impact is low. Per my initial full read, the model spelling is kana, and the article confines 於 to the dictionary variant.
   - Correctness for kanji/於.md and words/正義の名において.md: linguistic content CLEAN; policy fit stays UNVERIFIED until the owner rules on the form-local reading, or otherwise CLEAN if the coordinator applies the literal form-local reading.

5. **捺 → 押捺 1180530 (news2/nf31, ナツ):** carried as FIT under 7112026459; CLEAN.

Revised correctness verdicts
| Scope | Verdict |
|---|---|
| 捷, 敏捷 | CLEAN (was UNVERIFIED for policy fit) |
| 斐, 斐然 | CLEAN (was UNVERIFIED; 生き甲斐 note disclosed) |
| 敦; retained 惇厚 | CLEAN (was UNVERIFIED) |
| 於, 正義の名において | UNVERIFIED, policy interpretation only (partial; see item 4) |
| 捺, 押捺 | CLEAN (carried) |
| Retained 敏, 押, 然, 正, 義, 名, 速い, 押す | CLEAN (carried) |

Scoped coverage: CLEAN for all 18 scopes (carried).

Unchanged statement: quiz and consistency safety (collisions, navigation, counts) are not assigned to me and were not reviewed.

Limits
- No raw KANJIDIC2 record for 斐 is in the packet. I took イ from the card metadata and the source observations, so I have not confirmed イ against KANJIDIC2 itself; the 斐 disposition does not depend on it.
- I did not fetch the Digital Daijisen おい‐て【於て】 heading cited in the justification.
- I did not re-read the 惇厚.md and 正義の名において.md bodies this round. I relied on my initial full reads and on the audit's text-presence check.
- The comment bodies match the packet's capture (bindings: policyOriginalBodyMatchesCurrentCapture = true). I did not fetch them from GitHub.
- No dictionary entry is reproduced. I quote only short JMdict flag labels.