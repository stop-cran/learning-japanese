# Snapshot
Revision 194355689b35709ee854fb4a2f0fa1d80bc52114, confirmed against 5aa25308b8f16e25c5e719fcb3f166ffd3d8f49c. Facet: correctness and scoped coverage. Reviewer: Claude Sonnet 5.5.

# Scope
I read the following, serially:
- `confirm-articles-1` to `-3`, which hold all 13 changed articles (司, 是, 朱, 素, 非, ぜひとも, 不朽, 御曹司, 暁, 暫定, 朱印, 結晶, 軍曹).
- `confirm-diff-1`.
- `confirm-source-evidence.json`.
- `confirm-formatting.json`.
- The 1610700 entry in the original `primary-1.txt`, to check the ぜひとも gloss myself.

Articles with no diff keep their original CLEAN verdicts.

# Verdicts
All 13 changed articles are CLEAN for correctness. The one conditional case is 朱印.

- **words/暫定:** CLEAN.
- **words/朱印:** CLEAN on the author-supplied Daijisen recheck. I did not fetch it myself.
- **words/不朽, 御曹司, 暁, 結晶, 軍曹:** CLEAN.
- **words/ぜひとも:** CLEAN. The gloss matches JMdict 1610700, which I verified in the frozen packet.
- **kanji/是, 非, 朱, 司, 素:** CLEAN.
- **kanji/結:** CLEAN. `confirm-formatting.json` reports only a CRLF restoration with unchanged normalized content (sha ea6f…0117). That explains the whole-file diff I flagged earlier. I took the hash as supplied and did not recompute it.

# Findings
No new defects or regressions in my facet. Reconciliation of my earlier items:

| Item | Status | Basis |
|---|---|---|
| F1 暫定 suru-verb tag | **Resolved** | Tag removed. The Meaning is now nominal, "is a provisional arrangement". The 暫定的な/暫定的に examples still fit JMdict 1304450 (noun, adj-no). |
| F2 "normally kana-written" | **Resolved. Partly withdrawn.** | The wording is removed from the 是 Common words and the 非 card. 是 Notes now says "existing kana headwords" instead of "everyday". I withdraw my Verdicts row naming ぜひとも. That article never carried the claim. The author's factual kana-headword fix is better than my "often" remedy. The これ row's "normally written in kana" stays. It is supported by the これ family, which I checked in the original pass. |
| F3 朱印 shrine/temple sense | **Resolved on author evidence** | The Dictionary line now ties the visitor-seal use to a Daijisen sense-1 subentry and says it is "not a second JMdict sense". The author reports 神社仏閣, black-ink names and date, and 御朱印. This matches body line 29. My own Weblio fetch was denied earlier and I did not retry. |
| O1 不朽 example | **Resolved** | 研究者は科学の発展に不朽の功績を残した is idiomatic. The reading and translation are correct. |
| O2 軍曹 JSDF wording | **Resolved** | "軍曹 is not a current Japanese Self-Defense Forces rank name" is accurate. It agrees with the author-reported MOD table (陸/海/空曹長 and 1st/2nd/3rd-class 曹) and with my general knowledge. The 曹長 > 軍曹 > 伍長 ordering is kept and Daijisen-supported. |
| O3 曹司 citation | **Resolved** | "1400370 (曹司, senses 1-2)" is added. It matches the "room, then occupant" explanation. |
| O4, O5 | **Optional, unchanged** | 是認/是正 coverage and extra outside-table readings. Not required. |
| O6 暁 title | **Optional, unchanged** | The title's "hoped-for outcome" is narrower than JMdict's neutral "occasion". |

Checks of the newly changed passages:
- **結晶 が example:** 塩が結晶した has a correct reading and is natural. It fits JMdict sense 1, which carries both vs and vi.
- **暁/時 note:** accurate. 時 is broader, with an "occasion/when" sense. No restricted-sense conflict with 暁 sense 2.
- **是 links:** the これ/この/ここ rows link to word articles and keep their recognition-only qualifiers. 是の still keeps the kana の.
- **朱 note:** the あか and あけ distinction matches JMdict 2013900 and 1328470.
- **司 and 素 Notes:** factually correct, now including 御曹司 and 素朴.
- **ぜひとも gloss:** JMdict 1610700 is an adverb with the glosses "by all means; at all costs; absolutely". The article's "at all costs" is correct.

# Optional
- 朱印 example 2 still uses bare 朱印, where 御朱印 is more idiomatic. The body already mentions 御朱印.
- Optionally teach 暫定の.
- 結晶する is dictionary-supported, though 結晶化する is also common in science.

# Limits
- The Daijisen evidence (朱印, 暫定, 軍曹), the MOD page, the 曹司 sense contents and the 時 article reading are author rechecks. They are not my fetches.
- I fetched nothing new. I only reread packet files.
- I did not verify that the これ/この/ここ/時 link targets exist.
- I did not review quiz or meaning-tier effects, such as the 覚悟 fallback, or line endings.
- No native, device or Android verification.
- No model ranking.
