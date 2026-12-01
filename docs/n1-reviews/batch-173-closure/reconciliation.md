# B173 review reconciliation

Snapshot: initial `247c12b5c0f271d2117086e4c27e03d3f3e6f62a`;
confirmed corrections `160418ccc5225d39910ef606eac43bd8eec30228`.
Publication and integration receipts are separate from these review snapshots.

Scope: ten new kanji (排 控 措 搬 搭 携 搾 摂 摘 撤), seventeen new word
articles, and the actual changes to nine reused articles. The common initial
sample was all 27 new articles. Claude Sonnet 5.5 reviewed correctness, GPT-6.2
Sol consistency/quiz safety, and Grok 4.7 comprehensibility; each also assessed
scoped coverage. All three original reviewers confirmed the eight changed
word articles. Dispatch and response models, serial process/tool ordering,
complete returned samples, original reports and packet hashes are retained.

Verdicts: **correctness CLEAN**, **scoped coverage CLEAN**, **comprehensibility
CLEAN**, and **consistency/quiz safety CLEAN** within these assignments after
the corrections below. This is bounded review, not exhaustive linguistic,
arbitrary-pool, native-speaker or device acceptance.

## Findings and disposition

| Finding | Evidence and impact | Disposition |
|---|---|---|
| Moderate; quiz safety; 搭乗 / 乗車 | "Boarding a vehicle" can answer the new plane/ship card; the initial modeled choices admit the pair both ways. JMdict 1447400 and 1355270 support the overlap, not universal interchangeability. | **Resolved.** Added a direct exclusion on 搭乗 and a linked vehicle-context comparison. |
| Minor; quiz safety; 搬送 / 配達 | 配達's "delivery" prompt can offer 搬送. JMdict 1481300 sense 1 includes delivery; 1473140 supplies 配達. | **Resolved.** Added a direct exclusion on 搬送 and a qualified comparison; retained both words' titles. |
| Minor; quiz safety; 携帯 / 電話 | "Telephone" is a defensible label for the abbreviated phone sense, alongside the intended combined carrying/mobile-phone label. Entries 1250680 sense 2 and 1443840 sense 2. | **Resolved.** Added 電話 to 携帯's exclusions and explained device versus call. |
| Minor; quiz safety; 控える / こらえる | The unqualified "hold back" label overlaps in the reachable reverse direction. Entries 1279060 sense 1 and 2827352 sense 2. Reachability confidence high; semantic ambiguity confidence medium. | **Resolved.** Added the direct pair and a restraint comparison without asserting interchangeable objects or senses. |
| Minor; quiz safety; 控え / 代わり | A reserve player can be a substitute; 1279050 sense 1 and 1590770 senses 1–2 support the concern. Medium confidence, not a claim that every reserve is already a replacement. | **Resolved.** Added the direct pair and distinguished being held in reserve from an actual replacement. |
| Minor; correctness/clarity; 摂る, second example | The English imperative sounded like advice despite the article's intended descriptive example. | **Resolved.** "We get vitamins from meals." No general prohibition on Japanese plain-form instructions is inferred. |
| Minor; comprehensibility; reused 絞る, second example | The existing lemon example silently switched to 搾る before explaining that spelling. | **Resolved.** A label now precedes the alternate-spelling example. No new lemon/絞 collocation was invented. |
| Evidence gap; printed reading audit | The retained audit counts providers before used-string deduplication. For 措置, generated そうち can cause the native scan to continue to 位置 / いち. | **Resolved for this batch by supplemental proof.** All generated pairs and distinct-string cutoff ties are enumerated for 17 targets, with 1,700 sampled draws and one relevant reverse check; no attested wrong key. The original incomplete audit is preserved, not repaired or represented as exhaustive. |
| Alleged 利用 label mismatch | The original article and audit both use "use of a service or resource." The filtered labels packet has no standalone 利用 row; mentions in exclusion lists are not labels. | **Withdrawn** by the original reviewer after reinspection. |
| Low-confidence 控え reserve-player naturalness concern | The original reviewer recognized grammaticality. A reserve player can wait for a match to start; the separate "waiting one's turn" dictionary sense does not invalidate this use. | **Withdrawn as a finding; optional** alternative context only. No unsupported correction made. |

The five direct exclusions are symmetric in the inspected native
`WordQuizBuilder.select`. Ten target directions were checked with all curated
subsets at the retained cutoff and 2,000 before/after Python draws. No new
printed-cutoff label was introduced. The sole extra sampled label was already
reachable 建設, "construction; establishment," for 配達; it is not another
answer to "delivery." These samples are not exhaustive native execution.

## Optional observations and report corrections

- **Resolved:** 携える now explains its actual second-example 訪ねてきた,
  rather than discussing the unshown 携えてきた. The suggested 乗車 comparison
  was also added.
- **Optional, unchanged:** alternate reserve-player context, a 携える register
  aside, additional 控える/控え senses, inline ケータイ, shorter source
  terminology on 摂, and dictionary readings outside the frozen metadata.
  These do not establish missing scoped prerequisites.
- **Optional, unchanged:** 汁 versus a more specific juice noun and the
  naturalness preference concerning the 控除 fee example. No contrary
  attestation established an actionable defect.
- The correctness follow-up describes the 搾る item as partially resolved.
  The label resolves the demonstrated spelling-presentation problem; its
  remaining 汁 wording preference stays optional, not an open defect.
- The original correctness report mistakenly attributed the 運搬 handakuon
  discussion to 搬送. Its author corrected this: 運搬 is うんぱん on 搬,
  whereas 搬送 is はんそう. This was a report error, not a content error.

No model ranking is inferred from disjoint facet assignments. The five
meaning-choice findings and the reading cutoff gap came from the consistency
review, the translation/direction observations from correctness, and the
pre-example spelling label from comprehensibility. Equivalent spelling
observations and later confirmations are not counted as separate discoveries.

## Evidence and limits

The complete source packet now has 57 pinned JMdict families: the original 51
and six fully inspected comparison families. The separate がわり suffix,
obsolete はいだつ and restricted こたえる were not promoted into selected
readings. Frozen membership, 21 reading dispositions, 17 selected raw strings,
15 deduplicated keys, 27 reciprocal pairs and nine reused articles are
preserved. The additional label makes 21 recorded reused edits.

Author page inspection of Kanjipedia 搾る and the actual Digital Daijisen joint
絞る/搾る entry supports the stated extraction/wringing senses and qualified
spelling preferences. No lemon-specific 絞 attestation was obtained in this
review. The unchanged reused article's lemon assertion was not newly
corpus-verified; neither reviewer treated it as a demonstrated defect.
Do not treat "especially" as an exclusive spelling restriction or a measured
frequency claim. The original reports and confirmations disclose their
actual use of supplied source observations; Grok's initial three denied web
fetches are retained, not counted as fresh verification.

All 27 new articles have zero retained-linter errors or warnings. The exact
base comparison retains 15 older reading-row errors and 31 surviving older
warnings, with three missing-Metadata warnings removed by added source
references. These are not approved or concealed. The pre-commit integration
lint can additionally include unrelated staged upstream cards; its output is
preserved and followed by a correctly scoped committed rerun.

Exact native source inspection and Python ports are not Android draws or
phone/native-speaker testing. The original word audit's full reverse meaning
inventory was not semantically reviewed in its entirety. Android
`stop-cran/kanji-cards-android#147`, arbitrary pools and final whole-set
acceptance remain outside this bounded closure.
