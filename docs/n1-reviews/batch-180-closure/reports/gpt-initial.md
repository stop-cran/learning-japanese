**Snapshot:** `99e6afab4651cd1398513557e6a81125a1a9c158`, compared with `ad3976c0581ae9f7421909a0507a9c9bcacebfc6`. The packet contains no uncommitted changes. **Needs fix:** one reachable meaning-quiz ambiguity, one source-record omission, one stale navigation note, and one gap in headword coverage.

**Scope:** Independent, blind, read-only review by GPT-6.2 Sol. Read all 30 new articles and all 17 changed reused articles and their diffs. Reviewed consistency, meaning and reading quiz safety, and scoped coverage. Reused verdicts apply only to changed passages and their direct effects. General linguistic correctness and comprehensibility were not assigned.

**Verdicts:** Each name below is a separate article verdict; identical verdicts are grouped.

| Articles | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| New kanji: 漏, 漸, 潟, 潤, 潮, 濫, 炉, 烈, 煩, 爵 | CLEAN | CLEAN |
| New words: 伯爵, 利潤, 干潟, 強烈, 暖炉, 漏る, 漏れる, 漏出, 潟, 潤う, 潤す, 潤む, 潮, 潮流, 濫用, 煩雑 | CLEAN | CLEAN |
| New words: 漸次, 漏らす | NEEDS FIX | CLEAN |
| New word: 煩う | CLEAN | NEEDS FIX |
| New word: 煩悩 | UNVERIFIED — meaning fallback only | CLEAN |
| Reused kanji: 伯, 出, 利, 坊, 干, 強, 悩, 次, 流, 用, 納, 雑; reused words: うるさい, やや, ようやく, 激しい | CLEAN | CLEAN |
| Reused kanji: 暖 | NEEDS FIX | CLEAN |

**Findings:**

1. **Moderate · Meaning quiz · `words/漸次.md:4,8,15`.** The target is **“gradually; incrementally”**, but the current model actually draws 着々 **“steadily; step by step”** (`meaning-full-tiers-3.txt`; `meaning-pair-checks-2.txt`, 漸次 against ぼちぼち). JMdict **1394650 sense 1** includes “little by little” and “incrementally.” Without sentence context, “step by step” is a defensible answer for the tested sense. The shared option builder affects both quiz directions when 漸次 is the target; I did not establish the converse with 着々 as target. Add 着々 to 漸次’s exclusions—the builder enforces the pair symmetrically—and inspect the replacement choices. **High confidence in modeled reachability; medium-high in ambiguity.**
2. **Minor · Source record · `words/漏らす.md:32–34`, `quiz-1.txt` support mapping.** The article teaches “wet one’s pants,” which is JMdict **1605320 sense 4**. Both the footer and mapping list senses 1, 2, 3, 5 and 6 only. Add sense 4 to both records; the teaching claim itself is supported. **High confidence.**
3. **Minor · Navigation consistency · `kanji/暖.md:51–55`.** Adding 暖炉 makes the retained note “The other kanji in the common words are [温] … and [房] …” incomplete. JMdict **1419900 sense 1** supports 暖炉, and its word card already links 炉. Add 炉 to the note or make the list explicitly selective. **High confidence.**
4. **Minor · Scoped coverage · `words/煩う.md:15–20`.** The article introduces standalone “worry” and the verb-stem attachment, but both examples are compounds: 思い煩う and 言い煩う. The first is a separate JMdict headword (**1852700 sense 1**); the supplied Digital Daijisen observation attests the second under **煩う sense 4**. Neither demonstrates standalone 煩う as taught in JMdict **2861485 sense 1**. Add one attested standalone example and retain a compound for the attachment contrast. **High confidence.**

The inspected Android `Words.kt` at `7b547e97af1ed611681a2ae58f92f34ddc352f8e`, lines 169–206, applies symmetric exclusions before accepting curated or fallback meaning choices. The 50 direct pairs were checked both ways against actual labels: for example, 利益 **“profit; benefit; interests”** cannot draw 利潤 **“profit; financial return”** after exclusion, and 潟 **“lagoon; inlet; tidal flat”** and 干潟 **“tidal flat; tideland”** are blocked both ways. The four-word cases leave two wrong choices rather than restore the excluded answer.

The word-reading builder at lines 256–267 seeds deduplication with the correct reading and deduplicates exact strings across mutations and corpus choices; it does not use meaning exclusions. The 20 modeled word targets yielded no attested alternate wrong key: 潮’s attested **うしお** (JMdict **2866951**) is not drawable against **しお**, and **がた** can appear as a mutation for standalone 潟 but is bound in 干潟, not a second standalone reading. The examined kanji pools likewise blocked 漸/ざん, 潟/がら, 爵/さく, 坊/ぼん and 納/ろ. In particular, 漸’s 新・車・木 fill the modeled slots before a ざん provider can enter. The 11 exact-base reverse kanji meaning prompts and 14 reverse kanji reading checks found no newly drawable option in the cases examined.

The 31 reciprocal constituent links reconcile as 20 on new kanji plus 11 on reused kanji; the four alternate-spelling recognition links are separate and preserve card identities. The frozen ledger reconciles **33 rows = 20 selected + 13 source-only**, yielding **17 kanji prompts** after stem deduplication. No new word card claims a JLPT level. 濫用 is justified under the row-specific exception (`untagged-contract.txt:633–637`): JMdict **1549120 sense 1** records unrestricted 濫用 without spelling priority tags, which are not inherited from 乱用 or the reading. The supplied headings corroborate that use; the qualifying alternative found, 氾濫, requires 氾, which has no card and is outside the frozen set.

`manifest-1.txt` and `manifest-delta-1.txt` tie version `099dcbb455291b5c` to this snapshot and account for **40 additions, 17 modifications, no removals**, and **10,505 runtime hashes** with no recorded missing or mismatched paths. The 10 drafts are not deliveries: **818 of 1,228** are published (812 N1 + 6 N2), leaving **410** (10 drafts + 400 not started). The exact-base lint comparison shows no new lint issues among the 30 new articles; inherited issues are not findings against this batch.

**Optional:** None.

**Limits:** 煩悩’s broad meaning fallback remains unresolved: it has no direct pair in the dedicated regression set, and I could not inspect its complete legacy cutoff inventory. That is not evidence of a collision. I used the pinned JMdict extracts and supplied heading observations; fresh access to the cited 濫用/濫 pages was unavailable, and I did not independently verify every comparison family or rehash the packet. Printed meaning cutoffs approximate selection; the supplied draws are bounded, and the exclusion-removal and padding counterfactuals are not historical snapshots. No native execution, device, live ZIP, or importer verification was performed.
