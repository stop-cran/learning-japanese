## Snapshot

**B175 revision `194355689b35709ee854fb4a2f0fa1d80bc52114` resolves all findings from my review of `5aa25308b8f16e25c5e719fcb3f166ffd3d8f49c`.** No new actionable defect was established in the bounded review.

## Scope

Read every `confirm-*` file, including all 13 semantically changed articles, the complete forward/reverse option diff, and the source, formatting, reading and manifest evidence. This was a read-only confirmation of consistency, meaning and reading quiz safety, and scoped coverage. General correctness and comprehensibility were not reviewed.

## Verdicts

**CLEAN for both assigned facets** across the changed passages in `kanji/司`, `是`, `朱`, `素`, `非` and `words/ぜひとも`, `不朽`, `御曹司`, `暁`, `暫定`, `朱印`, `結晶`, `軍曹`. The remaining passages retain their original bounded verdicts.

| Original finding | Disposition | Confirmation |
|---|---|---|
| `words/暁.md` could draw 時, and vice versa | **Resolved** | 暁’s `quiz_exclusions` now names 時. The symmetric selector blocks both directions; the full-pool diff removes both matchups and the reduced-pool proof agrees. “Distinctive meaning” links the broader 時／とき without implying interchangeability. Both pinned senses explicitly include “occasion”: `1239280#2` and `1315840#2`. |
| Stale constituent notes in `kanji/司.md` and `kanji/素.md` | **Resolved** | The Notes now identify 御 and 曹 in 御曹司, and 朴 in 素朴, matching the word breakdowns and JMdict `1270470#1` and `1397390#1`. |
| Missing recognition links in `kanji/是.md` | **Resolved** | The three rows link to the actual `これ`, `この` and `ここ` articles. Recognition remains separate from practice, and 是の retains の. The rare 是 forms for これ and ここ remain grounded in `1628530#1` and `1288810#1`. |
| Inherited gloss attribution in `words/ぜひとも.md` | **Resolved** | “Distinctive meaning” now uses the pinned “at all costs” gloss (`1610700#1`) while retaining the courteous-invitation caveat. |
| Unsupported `suru-verb` tag on `words/暫定.md` | **Resolved** | The tag is gone and the introduction is nominal, consistent with `1304450#1`. The 暫定的な／に examples and 臨時 guard are unchanged. |

## Findings

**Quiz regression check.** The ten-pair proof restores the actual initial tags and exclusions; 暫定 is the only tag change. All 20 reduced-pool directions go from drawable to blocked. The full-pool reverse inventory drops from 948 to 795 pairs. 覚悟 is the only newly modeled cutoff choice in the ten-pair proof: its actual article teaches “mental preparedness; resolve,” not “provisional arrangement.” 暫定 was already drawable for 覚悟 in the reverse direction. Other newly sampled labels were in their old modeled tiers; the 4,000 draws do not establish new reachability for them.

**Reading and integration.** IDs, levels, displayed titles and readings are unchanged. The reading evidence preserves the 朴／ボク zero-slot result in full, Starter and six one-holder pools; the older ハク flag still counts fallback candidates that cannot draw. The 曹／そう reverse safeguards for 候 and 姓 remain intact, and the word-reading proof reports no attested wrong key in its bounded target or reverse checks. The two explained kana-headword warnings remain, alongside 11 inherited reading-row omissions and 41 inherited warnings.

The batch still has 24 reciprocal pairs, 24 frozen reading dispositions and 12 offered keys. The adopted **110-family** count is the prior 107 plus 時／とき `1315840`, 時／じ `2020680` and 時／どき `2273940`; only the first supports the actual comparison card. The exact manifest evidence reports version `1c86ab3c8371ddab`, 10,339 matching runtime hashes, and the same project-base delta of 30 additions, 15 modifications and no removals. The CRLF restorations in `kanji/結.md`, `tools/audit_n1_batch.py` and `docs/n1-authoring-notes.md` leave normalized content unchanged from the reviewed snapshot; there is no auditor logic change.

## Optional

**Adopted:** `words/御曹司.md` now cites `1400370#1–2` for the historical room and occupant explanation. The other textual changes preserve scope: `朱` keeps あか and あけ distinct; `是` and `非` no longer infer spelling frequency from kana headwords; `朱印` separates Daijisen’s visitor-seal subentry from JMdict `1328480#1`; the revised 不朽 and 結晶 examples illustrate the existing senses; and 軍曹 separates historical ordering from current JSDF naming.

## Limits

I read the supplied pinned entries and revised text. The Daijisen and Ministry of Defense rechecks were the author’s, not my own fresh fetches. The option proofs are bounded models and samples, not exhaustive arbitrary-pool or native verification. I did not run commands, independently hash the archive, test on a device, edit files or publish anything.
