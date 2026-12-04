B195 CONFIRMATION (correctness + scoped coverage), Claude Sonnet 5.5, serial one-call-per-response, read-only.

SNAPSHOT / SCOPE
Confirmed against 78a7e23033119d306e842fc7bfc65ad1d7c92723 (c203eb8bfec93f04); initial ff8843d3, reconciliation 77ef93f4. Read in P=b195-confirm-78a7e2303311: overview.txt (complete); learner.diff lines 1-700 (all of it that was delivered through the 遮断.md hunk; I viewed 1-420 and 421-700, the last hunk ends with the 遮断 JMdict related-entries line, no further hunks seen); sources.diff (complete); reconciliation.md (complete); sources.txt (complete); correction-families.xml (complete: 1198200, 1436770, 1436780, 1497100, 1520380, 2856718); frozen-01.txt from the original packet (grep + ranges for 逐/遵/遷/kun-on lists). NOT read: P\articles.txt, integration.diff, integration-articles.txt, quiz-delta.json, integration-audit.json/.py (I did not re-check the 13/29 accounting or the guard fixtures mechanically; I only checked the prose and metadata lists). #71 not re-reviewed. Evidence is packet-based (projected pinned JMdict families, not a fresh raw XML read; no live Kanjipedia/KANJIDIC2 access this round; no device/native review).

VERDICTS
Correctness: PASS with one low/info residual (R1 below). No must-fix.
Scoped coverage (my facet: readings/senses/restrictions/source dispositions for the B195 cards): PASS. No must-fix.

FINDING DISPOSITIONS
- F1 (extra readings): RESOLVED. 逐 ジク and 遵 シュン now have explicit card notes (no JMdict word written 逐 read じく / 遵 read しゅん, so the card practices チク/ジュン); 遷 みやこがえ and 逓 かわ.る/たがいに now name their source in progress.json rows. 遇 もてなす/たまたま and 迭 かわる/たがいに were already covered by card notes; reconciliation correctly says duplicate disposition rows are optional.
- F2 (遭難 "got into distress"): RESOLVED. Now "got into serious trouble"; 遭難者 gloss "people caught in such trouble".
- F3 (逝く literary): RESOLVED. "literary" removed from 逝く row/notes; now "usual polite way to say someone died / used mainly for a person passing away, as in respectful 逝去". Consistent with 2856718 (no misc tag). 逝去 line "usual polite choice" fine.
- Supplement 遍く "literary": RESOLVED. Now "usually written in kana, あまねく", matching 1497100 (usually-kana tag).
- F4 (遭難 not for small mishaps): RESOLVED by qualification ("used mainly for life-threatening situations like these"); matches Kanjipedia scope, not turned into an absolute rule against the broader JMdict glosses.
- Supplement 遷 みやこがえ source: RESOLVED. Frozen-01 does list みやこがえ in 遷 kunyomi (うつ.る, うつ.す, みやこがえ); the reconciled wording "KANJIDIC2 lists… Kanjipedia does not; JMdict lists no word" is consistent with sources.txt and the frozen record. 逓 かわ.る/たがいに: frozen-01 lists both; "KANJIDIC2 and Kanjipedia" matches my earlier Kanjipedia read.
- Accounting correction accepted: 13 supplementary mappings / 29 reciprocal pairs (my first report's 12/28 was wrong).

SPECIFIC FOCUS CHECKS
- 逓信 vs 逓減: CORRECT. 1436780 has news2/nf22 on k_ele and r_ele, both senses "historical term" (sense 2 also abbreviation for 逓信省, dissolved 1949); 1436770 逓減 is untagged, "gradual decrease/diminution". The revised progress.json rationale (three repeated locations) accurately states a tagged candidate was found and rejected as historical; the old "no tagged 逓 spelling" error is gone.
- 逓減 prose "step by step" → "gradual": matches the JMdict glosses; contrast with 低下/下降 ("without saying how fast") is accurate. Example "gradually decreases" fine.
- 遮断 + 防止: 1520380 present (ichi1/news1/nf02), prevention; the new "防ぐ and 防止 aim to prevent harm" and the added related-entry 1520380 are correct; 防止 added to quiz_exclusions and progress.json.
- Radical bridge: "辵 (as 辶, no. 162)" and the sentence on the wrapping form are accurate; frozen-01 radical is 辵 / 162 for all checked rows; formationNotes in external-evidence.json carry the same sentence and counts/older-form counts are unchanged.
- New guards (迭:番,逓; 逓:継,番,順; 遭:被,禍,厄; 遮:隔,絶,封,覆): prose distinctions are plausible and the exclusion lists in progress.json agree with the card front matter I saw. I did not verify that every linked guard kanji has an existing article link (not in the diffs' dangling-link scope I could see) or the fixtures.
- 遭わせる gloss "put someone through a terrible experience": supported by 1198200 sense 2 (painful/danger/go through).

REGRESSIONS
- None substantive. Cosmetic only: several added Notes lines contain runs of multiple spaces (e.g. in 逓.md, 逝.md); Markdown collapses them, so no learner-visible effect. Optional tidy.

FINDINGS
R1 (low/info; facet: source attribution; learner.diff 逐.md and 遵.md Notes; evidence frozen-01.txt lines 68-71, 394-397). The new notes attribute ジク (逐) and シュン (遵) to "KANJIDIC2 and Kanjipedia". The frozen metadata in the packet lists only チク and ジュン as on readings for those two kanji, so the KANJIDIC2 half of the attribution is not supported by anything in the packet (my earlier Kanjipedia read does support the Kanjipedia half; I cannot confirm the KANJIDIC2 half without a live source). Impact: possible slightly over-attributed source name in a Notes sentence; the practice decision (チク/ジュン) is right either way. Remedy: either confirm against pinned KANJIDIC2 or say "Kanjipedia lists…". Confidence: medium (frozen record may be a filtered projection).
R2 (info): reconciliation says full frozen metadata for 逐/遵 "remains unchanged"; it is consistent with the above, i.e. the extra readings live only in Kanjipedia/notes, not frozen metadata.

LIMITS
Packet-based dictionary evidence (projected pinned JMdict families; Kanjipedia pages not re-fetched this round); did not read articles.txt, integration files, quiz-delta.json or the audit script, so no independent confirmation of the 13/29 counts, fixtures, the composed audit result or integration effects beyond the disclosed prose; raw single-batch audit rejection and other raw lint/reading limitations are as disclosed in reconciliation.md and I treat the composed audit as disclosed, not green. Inline sound-element graphics for 逐/逓/遷 not identified. No native/device review.

MUST-FIX: none.