B195 R1 CONFIRMATION on 2b25bc17b11d565c6683d2bce9ae79d79c09f74b (b4e676e19df1aa28). Claude Sonnet 5.5, serial, read-only.

SCOPE: read P=b195-confirm-2b25bc17b11d overview.txt (lines 1-400, complete, 8 lines) and attribution.diff (lines 1-200, complete). Did not open proof-equivalence.json, quiz-delta/audit files or the cumulative diff (not required).

R1: RESOLVED. Both Notes bullets now read "Kanjipedia also lists the on reading ジク" (逐) / "…シュン" (遵), dropping the KANJIDIC2 attribution I flagged as unsupported by frozen-01 (which lists only チク/ジュン). The Kanjipedia attribution matches my earlier source read (supplement) of the 逐 and 遵 entries. The practice rationale (no JMdict word written 逐/じく or 遵/しゅん → card practices チク/ジュン) is unchanged and correct. The Metadata line still cites KANJIDIC2 only as the frozen source of the primary readings, which is accurate.

REGRESSIONS: none. The diff is exactly two single-line replacements; surrounding lines (遂/豚/述 guards, 逐う→追う, 遵 したがう→従う, comparison bullets, metadata/lexical evidence links) are untouched; no reading, key, exclusion or link changed. Overview states quiz inputs/word articles/source records are byte-identical; I only confirmed that claim from the diff content, not by hashing.

VERDICTS: Correctness: CLEAN. Scoped coverage (readings/senses/dispositions for B195 cards): CLEAN. No must-fix.

RETAINED LIMITS (from my prior confirmation): packet-based projected pinned JMdict families, no live Kanjipedia/KANJIDIC2 re-fetch; did not independently re-verify the 13/29 accounting, quiz fixtures, composed integration audit, or #71 effects; the raw single-batch audit rejection is disclosed, not green; inline sound-element graphics for 逐/逓/遷 not identified; no native/device review; cosmetic multi-space runs in some Notes remain optional.