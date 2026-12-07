B208 C1-F2 confirmation (original correctness reviewer). Read-only, serial, one tool call per response. No edits, nested reviewers or new external fetches.

SNAPSHOT: 905d3f665706fcb7c2172ce1d04af9e6022f32f0. CV 0e65ad074e7a7033 and manifest 5a6d169c…fc5b as stated in snapshot.txt and glyph-correction.json; I did not recompute either. Model actually exposed: Claude Opus 5.5 (claude-opus-5.5).

READS (complete, in place)
- snapshot.txt, inventory.json, article-bindings.json
- glyph-diff.txt, glyph-articles-01.txt (complete current 包.md and 巴.md)
- glyph-correction.json, official-pdf-source.json, glyph-probe.json, glyph-image-index.json
- prior-correctness-confirmation.txt
- Evidence closure, now actually read: prior-correctness-report1-01.txt, review-families-01.txt (all 12 families), dictionary-consolidation.json, type-publisher-observations.json, scope-and-source-delta.json
- Not read: changed-articles-01/02/03 and unchanged-articles of this packet, the other prior-* reports, native/type/render/archive/signed/lint files.
- Bindings check: 19 bodies are hash-identical to the 1c4b43ec values I read; only 包.md and 巴.md changed.

IMAGES (my own pixel observations)
- Inspected:
  - joyo-p140-match01.png: the official PDF crop.
  - notes-default.png and notes-enlarged-same-font.png: the old 1c4b43ec 巴 notes paragraph.
  - desktop-02.png: final 包.
  - mobile-05.png: final 巴.
- Not inspected: mobile-02.png, mobile-02-table-00.png, desktop-05.png, mobile-05-table-00.png.
- PDF crop (large 包 heading glyph): the inner stroke's left side starts at the middle horizontal. The top-left is open, a 己-like interior and not a closed 巳.
- Enlarged old preview: 包's interior is visibly open at top-left, the same as the standalone 己 in that sentence. The standalone 巳 there is closed. So the 1c4b43ec prose ("closed upper section") contradicted its own rendering.
  - I cannot independently confirm the Yu Gothic font identity from pixels; that is carried CDP evidence.
- Final renders: the new 包 mnemonic and the 巴 Notes/Metadata prose render as committed, with the Joyo link present. At 16px I do not claim to resolve the interior shape from the final images.

CARRIED, NOT INDEPENDENTLY VERIFIED BY ME
- Fresh official PDF download and byte match to the d9f28aeb… pin.
- PDF page index 140.
- CDP font identification.
- KanjiVG stroke-5 geometry.
- KanjiPedia 包 0006336600 observation.
- Writer publisher rechecks and type-publisher observations: 俊足 and 俊彦 in Daijisen/Nikkoku, 掲示 in Daijisen.
- My own earlier fresh retrievals (en/ja Wiktionary 包, kotobank, KanjiPedia) remain from my previous turn. I made none this turn.

C1-F2: RESOLVED, high confidence (raised from medium-high, because I have now seen the official Joyo glyph).
- 巴.md:44 now says: "[包], whose usual modern Japanese form has a 己-like interior rather than 巴. [起] also contains 己 beside 走."
  - This matches the official 2010 glyph and restores the correct round-1 contrast.
  - "Usual modern Japanese form" is an appropriate qualifier given Chinese and old-form variants.
  - "instead" was removed as I recommended.
- 包.md:22 is corrected narrowly: "In the usual modern Japanese form, picture the outer 勹 shape curling around the 己-like inner strokes…"
  - It is still labelled "mnemonic, not etymology" and adds no new etymology claim.
- The Joyo PDF citation (p.140) was added to both files. It is appropriate for the specific 包 shape claim.

VERDICTS FOR THE TWO CHANGED PASSAGES (CORRECTNESS / SCOPED COVERAGE)
- kanji/巴.md Notes (44) and Metadata (50): CLEAN / CLEAN.
- kanji/包.md mnemonic (22) and Metadata (49): CLEAN / CLEAN. This is scoped to the changed passage only; I do not certify unchanged retained 包 teaching.
- The other 19 articles carry my prior verdicts: CLEAN/CLEAN for the 11 changed-at-1c4b43ec articles and the 8 initially unchanged articles. They were not re-read.

EVIDENCE-CLOSURE NOTES (from the newly read files)
- review-families-01:
  - 1250620 = 掲示 (notice/bulletin/posting). This closes my earlier unverified note; 広報.md:33 is consistent.
  - 1340940 sense 3 has stagk 俊足 "gifted person". This confirms that the 俊彦→俊足 one-way, not-駿足 claim is linguistically correct.
  - 1349360: esp. Kansai, with an xref to 名主 (Kanto, 1752170).
  - 1882280: rare term.
  - 1622220: sense 2 is refinement and simplicity.
  - 1593040: 弘報 untagged.
  - All are consistent with my prior verdicts.
- prior-correctness-report1-01 matches my recollection; nothing changes.
- 粋 (1372410/2848938) and 頒布 (1482000) support the new 彬+粋 and 弘+布 guards as semantic near-overlaps. Their engine effect is C2's facet.

REGRESSIONS / CONSEQUENTIAL UNCERTAINTY
- None found in the two passages.
- C3-F1: my pixel observation of the enlarged old preview (an open 包 interior) is consistent with the writer's withdrawal of C3-F1. That reconciliation belongs to C3; my earlier font-fallback hypothesis is superseded for this local preview.
- Android/device font behavior is unverified (issue 147 is out of scope).

Going idle; no further review.