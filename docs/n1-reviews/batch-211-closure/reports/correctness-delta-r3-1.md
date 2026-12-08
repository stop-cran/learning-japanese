B211 N1 confirmation (correctness) for candidate 6142f8dede2bd56ddc375ddda3f6eec88c6da8a6 (contentVersion 346231b2300e5358, manifest 99d71ea0…e857; previous correctness review 1807d9fd).

Scope
- I read these files in full, in packet b211-delta-6142f8dede2b, one at a time: snapshot.json (it includes the revised ledger reason and the source-pin note), since-correctness-r2-01.txt, family-1283210.xml and article-04.txt (kanji/昂.md).
- I did no fresh web retrieval and read no peer reports.
- Model: claude-opus-5.5. The coordinator verifies execution records.

N1 — RESOLVED
- The diff changes only one table cell: kanji/昂.md line 37, the たか.ぶる row.
- The new text says 昂ぶる and 昂る (たかぶる) mean "to become excited or elated", that JMdict also lists the spelling 高ぶる, and that in 昂ぶる 昂 writes たか while in 昂る it writes たかぶ.
- I checked it against the pinned entry 1283210:
  - 昂ぶる and 昂る are untagged kanji forms. 高ぶる carries only news2 and nf44; たかぶる has the same tags. 亢ぶる is search-only.
  - The row no longer makes any "common" claim.
  - The okurigana split is correct.
  - The intransitive godan meaning matches sense 1.
- The revised ledger reason says only 高ぶる carries news2 and nf44, and that neither tag confers the EDICT (P) mark. That matches the entry and the DTD note recorded in the pin (P tags are news1, ichi1, spec1, spec2 and gai1).
- No other part of the 昂 card changed.

Verdicts on this snapshot
- kanji/昂.md: correctness CLEAN, scoped coverage CLEAN.
- The other 17 scopes carry forward from the 1807d9fd review with no change: correctness CLEAN, coverage CLEAN. Per the packet, they have no learner delta.

New findings
- None.
- Optional, pre-existing: "elated" in the たか.ぶる cell is slightly looser than JMdict's glosses ("aroused, excited, stirred up, worked up"). The verb often means agitated rather than happy. A wording such as "become excited or worked up" would match more tightly. This is not actionable.

Carried forward
- My earlier optional wording suggestions remain optional:
  - Say the "JMdict does not list…" lines rest on the pinned snapshot.
  - Rephrase "Unlike the noun やど" on the 宿 card.
- Carried-forward limits:
  - Negative spelling claims rest on the pinned families and the reverse screen.
  - TKG and Kotobank captures are carried from the author, not fetched by me.
  - Earlier in this review, the required diff exposed peer finding labels. I did not use them.
- I did not inspect renders, Type or quiz mechanics, the Android app or other facets.
- CLEAN means no actionable defect was established. It is not exhaustive certification.