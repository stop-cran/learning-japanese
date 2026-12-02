**Verdicts:** Consistency **CLEAN**; bounded meaning and reading quiz safety **CLEAN**; scoped coverage **CLEAN**. Both remaining findings are resolved. No learner content changed.

**Snapshot and scope:** Read all seven supplied correction files for `a38134d2bd1b64bce6fe844b1db3b570bc0b92eb` against reviewed learner snapshot `27c2caa71ee5ede97e2b1441149bfd18b2fd42a8`. The only change is one source-record reason. Learner files and manifest bytes are identical; no new learner-content review was performed.

**Findings**

- **Resolved — stale 竜/リョウ reference.** `docs/n1-sources/batch-185-progress.json:1653` now says “Source-only recognition here; no standalone word article is selected.” The row still cites JMdict `1629170`: dragon in sense 1, promoted rook in sense 3, which permits りゅう/りょう but not たつ. リョウ remains unselected, and 恐竜 and 竜巻 still support リュウ and たつ. The deleted word card was not restored.
- **Resolved — digest binding; prior binding concern withdrawn.** The recomputation covers all 50 articles. The raw and canonical hashes match for 46; the other four are `kanji/名.md`, `kanji/土.md`, `kanji/自.md`, and `words/ねばねば.md`, with 49, 47, 47, and 36 CRLF pairs respectively. `tools/build_manifest.py:18–19` hashes bytes after replacing CRLF with LF. Both sets of digests are correct for their inputs; no file was rewritten. The supplied committed check records 10,687 verified runtime hashes with no mismatches and 10,688 files in the deterministic packages. Content version `f4692e8b434c5fa9` is unchanged.

**Carry-forward:** The prior direct exclusions for 厳粛/厳重 and 窮屈/厳重, the removal of standalone 竜, the actual-label and fallback/reverse findings, and the navigation and citation corrections stand. Selector evidence remains attributed to the learner snapshot and carries forward by byte equality, not by a fresh run. Coverage remains 10 new kanji, 17 new words, 23 reused articles, 41 reciprocal pairs, and 13 selected reading keys out of 27 frozen rows, with no source-only key offered as a correct answer.

**Optional:** More plausible visual foils for 竜 and 簿 remain optional; changing them would warrant rechecking reading fallback.

**Limits:** The three legacy `reading_options` flags and lint’s 11 inherited errors, 82 inherited warnings, and one explained alternate-spelling warning are unchanged. This confirmation relies on the supplied artifact checks, not independent execution or rehashing. It establishes no native, phone, publication, or arbitrary-pool acceptance.
