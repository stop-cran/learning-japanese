B208 N1 CORRECTNESS review, with SCOPED COVERAGE assessed separately. Blind, read-only, serial.

## Snapshot
- Commit fa197b9370bb546a22e550997e9005304c63e038; base b92566a40be1f223926e4826bd22bdc2ac0b3c2a.
- contentVersion 8d4d521d814c8152.
- Manifest SHA256 d0ef2bf9…224b, as stated by the coordinator. I did not recompute this hash or either inventory hash.

## Scope
**Model.** The model exposed to this execution is Claude Opus 5.5 (claude-opus-5.5).

**Facets.** CORRECTNESS and SCOPED COVERAGE only. Quiz-engine/manifest acceptance and comprehensibility are not reviewed; dependencies on them are noted only.

**Process.** One tool call per response. No subagents, run_program or edits. No permission denials.

**Common packet read in full, in place:**
- snapshot.txt, rubric-01, format-01, accuracy-agent-01
- common-01 (6 cards) and common-02 (6 word articles)
- changed-01 and reused-01 (all 7 retained bodies)
- primary-01, frozen-01, families-01, families-02, families-03, families-04
- dictionary-index-01, source-publisherObservations-01, source-characterEntries-01
- n1-contract-01, level-policy-01, support-policy-original-01, scope-readingDispositions-01

**Common packet partly read:** I used targeted grep for line numbers in common-01/02 (already read in full).

**Not read:**
- reverse-donor-families-01, stroke-evidence-01
- comparison-01..26, confusable-registry-*, catalogs, content-contract-*, level-policy-02/03, the other scope-* and source-* files
- The whole mechanical packet

Because of these gaps, interactions with comparison articles and the confusable registry were not checked.

**Fresh retrieval (web_fetch, text only, no images):**
- kotobank 文質彬彬 (Daijisen, Nikkoku, 四字熟語 sections)
- KanjiPedia character pages for 彬, 彦, 巽 and 庄

All other publisher facts are the writer's carried observations, including:
- KanjiPedia 巴 and 弘 pages
- KanjiPedia 広報/弘報 kotoba pages
- Nikkoku やまひこ
- 字通 on 彦
- kotobank 俊彦 and 庄屋

## Frozen readings and allocation
- All 18 frozen KANJIDIC2 reading rows are present and in source order.
- Six are selected: ともえ, ソン, ショウ, コウ, ゲン, ヒン. Each is backed by its primary entry (1470870, 2842460, 1349360, 1593040, 1882280, 1622220).
- The 12 source-only rows are correctly qualified:
  - ハ via 巴豆 はず (2461070)
  - たつみ (1581580)
  - ソウ as a suffix (2249280, "usu. そう when a suffix")
  - グ via 弘通 ぐずう/ぐつう (2271640)
  - ひろ.い, a search-only form in 1278410
  - ひこ via 山彦 (1303130)
  - Dictionary-less rows: うずまき, ソ, ホウ, フン, うるわ.しい, あき.らか
- Strokes and radicals match KANJIDIC2: 巴 4/己, 巽 12/己, 庄 6/广, 弘 5/弓, 彦 9/彡, 彬 11/彡.
- The fresh KanjiPedia pages agree on strokes and radical for 彬, 彦, 巽 and 庄.
- The formation statements I checked match the fresh Shinjigen text:
  - 彬: 形声, 彡 + 棼 フン→ヒン, 林 as the abbreviated form.
  - 彦: 形声, 彣 + 厂 カン→ゲン.
  - 巽: 形声, 丌 (共 as the altered shape) + 𠨎 セン→ソン.
  - 庄: 会意, 广 + 土.
- Fresh KanjiPedia also lists 巽 ゆずる, and 庄 いなか/むらざと with ショウ・ソウ only. Omitting these is not a defect, because the cards follow the frozen KANJIDIC2 arrays.

## Verdicts

| Article | CORRECTNESS | SCOPED COVERAGE |
|---|---|---|
| kanji/巴 | CLEAN | CLEAN |
| kanji/巽 | CLEAN | CLEAN |
| kanji/庄 | CLEAN | CLEAN |
| kanji/弘 | CLEAN | CLEAN (see O2) |
| kanji/彦 | CLEAN | CLEAN |
| kanji/彬 | NEEDS FIX (minor, F1) | CLEAN |
| words/巴 | CLEAN | CLEAN |
| words/巽位 | CLEAN | CLEAN |
| words/庄屋 | CLEAN | CLEAN |
| words/広報 | CLEAN | CLEAN (see O1) |
| words/俊彦 | CLEAN | CLEAN (see O3) |
| words/文質彬彬 | NEEDS FIX (minor, F1) | NEEDS FIX (minor, F1) |
| retained 位, 俊, 報, 屋, 広, 文, 質 (changed passages only) | CLEAN | CLEAN |

**Notes on the CLEAN verdicts:**
- **words/巴 (correctness):** the Pali claim at original line 34 is now verified. JMdict 2840349 has 巴 read パ, marked abbreviation, "Pali language", cross-referenced to パーリ語 (2243090 巴利語).
- **kanji/彬 (coverage):** CLEAN apart from F1.
- **Retained kanji:** the changes add rows, bullets and metadata only. In 報, "quite different" became "different", which is harmless. The 屋 や row now includes 庄屋, which is consistent with its mixed-reading note.

## Findings

### F1 — Minor; CORRECTNESS and SCOPED COVERAGE
**Location.** Original line numbers:
- words/文質彬彬.md lines 16, 26, 40 (packet common-02 lines 218, 228, 242)
- kanji/彬.md lines 24, 47 (common-01 lines 279, 302)

**Claim.** The articles say 文 is "outward refinement" and 質 "concerns inner substance", and that this contrast "is essential".

**Evidence:**
- **Cited source.** JMdict 1622220, which the article cites as senses 1–2, has two senses:
  - sense 1: "harmony of beauty and substance; balance of looks and character"
  - sense 2: "harmony of refinement and simplicity"
- **Fresh kotobank retrieval.** Daijisen supports the outward-beauty/inner-substance reading. Nikkoku and the 四字熟語 dictionary give as their first sense the harmony of the cultivated and the plain: 文明的なもの・素朴なもの, with 質 = 質朴.

**Impact.** Learners get one interpretation of 質 presented as the only one. It contradicts a sense the article itself cites. Low risk, but the "essential" wording overstates it.

**Remedy.** Add one clause, in both files, that 質 can also be read as plain simplicity (質朴), giving "refinement and simplicity in harmony".

**Confidence.** High.

### No other defects found
The following were checked without finding a defect:
- 庄屋 Kansai vs 名主 Kanto: JMdict 1349360 and 1752170.
- 巽位 = southeast, cross-referenced to 辰巳.
- 巽 trigram: 2232360 and 2870200.
- 三つ巴 senses.
- 公報 homophone: 1274700.
- 弘 ぐ only in Buddhist words (弘通, 弘誓, 弘法 ぐほう) and 弘 not substituted in 弘報.
- 俊彦 rare: 1882280.
- 俊 "gifted person": 1340940 sense 3, restricted to 俊足.
- 彦: 2264660 ひこ "boy", 彦星.

## Optional
**O1 — words/広報.** The article cites JMdict senses 1–2 (sense 2 is suru "publicizing") but does not mention 広報する. You could add one example.

**O2 — kanji/弘 line 34 and words/広報 line 27.** The coverage and policy status of this row:
- The コウ practice row is carried by the spelling 弘報.
- In JMdict 1593040, 弘報 is untagged; news1/nf03 belong only to 広報 and do not transfer.
- It has no rare or outdated marks, so the original support policy allows it as an untagged word with a reviewed justification.
- The article already calls 広報 the "familiar spelling" and cites KanjiPedia's 書きかえ (rewritten form).

Optionally say outright that 弘報 is the older, less common spelling.

**O3 — 俊彦 policy dependency.** No qualifying tag, and the sense carries misc "rare term". The original support policy forbids rare marks on the spelling or reading (ke_inf/re_inf). 1882280 has none, so this is a sense-level label, which the articles disclose. No JMdict alternative in the inspected families gives 彦 ゲン without rarity: 諸彦 is also rare. The policy interpretation is for the writer to record. It is not a correctness defect.

Untagged 巽位 and 文質彬彬 likewise rely on reviewed justification. 庄屋 (news2) qualifies under the current N1 contract, and 巴 and 広報 (news1) qualify.

## Limits
- CLEAN means bounded, not exhaustive.
- The comparison articles, confusable registry, reverse-donor families, stroke evidence and mechanical packet were not read. Cross-article consistency and stroke-order data are unreviewed.
- **Consequential claims left unresolved, because they rest only on carried observations:**
  - Nikkoku やまひこ for 山彦 (JMdict lists やまびこ only). This is a source-only row, so impact is low.
  - KanjiPedia 弘 formation (弓 + 厷→厶).
  - KanjiPedia 巴 formation (an open-mouthed snake).
  - 字通's competing account for 彦.
  - KanjiPedia's 広報/弘報 書きかえ statement.
- The JMdict text checked is the packet's committed copy. I did not compare it against EDRDG.
- I did not verify the inventory or manifest hashes.