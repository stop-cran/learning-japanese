## Snapshot

**CLEAN in the assigned facet.** B181 `f1c4c8e44d8c153e07854b4ed5d5b000223c4285` resolves the remaining 狩猟/狩場 wording inconsistency against `3f5d3d6752aeebb12c71fe1b98c5414340c45748`. The three original findings remain resolved.

## Scope

Read all eight supplied files serially, including both complete revised articles. Reviewed the two English body changes and their effects on consistency, quiz safety, navigation, source records, counts, and manifest integration. Unassigned facets were not reviewed.

## Verdicts

| Article | Assigned facet | Scoped coverage |
|---|---|---|
| `words/狩猟.md` | **CLEAN — resolved.** Meaning now ends its definition at “狩猟 means hunting wild animals or birds.” Removing the orphaned explanation of *game* aligns the body with the unchanged heading and quiz label. JMdict **1328760 sense 1** supports “hunting,” the reading しゅりょう, and する usage. | **CLEAN.** Examples, reading instruction, and links are unchanged. |
| `words/狩場.md` | **CLEAN — resolved.** Synonyms and antonyms now says 狩猟 “names hunting wild animals, the activity rather than the place,” preserving the distinction between activity, ground, and hunter. JMdict **1697540 sense 1** attests both 狩場 and 狩り場 as かりば, “hunting ground; hunting preserve”; `spec1` remains specific to the written form 狩場. | **CLEAN.** The reciprocal link and the かり/がり and spelling explanations are unchanged. |

**Quiz and coverage:** The diff and exact-input record show unchanged front matter, word identities, readings, displayed labels, and selector inputs. Prior bounded direct-exclusion, fallback, and reverse results therefore carry forward, **not as fresh draws**. Counts remain **42 kanji / 44 word direct pairs**, **24 frozen reading rows / 14 selected / 13 offered keys**, **41 reciprocal pairs**, and **157 unchanged dictionary families**.

**Integration:** The audit, manifest, and package records bind the final commit to content version `9558d0b7381a35d3`; the recorded manifest SHA-256 is `1b9eb75f5ca208ef957cfe0963814124a5d488080ff26dc1f1a066f252b27fb9`. Only the two article payloads changed against the preceding correction. Against the batch base, the manifest still records **35 added, 22 modified, zero removed**, with **10,540 runtime hashes** and no reported mismatches. The package record totals **10,541 files**. No publication change is established.

## Findings

- **獲 reading collision — resolved, unchanged.** The original full-pool model drew valid **とる** as wrong for **える** 13 times per 1,000 in each of N1 and All, first at seed 39. The repair still withholds the kun prompt, retains **え.る** for teaching, and inventories **と.る** separately from frozen metadata (JMdict **2854609 senses 1–2**).
- **爽 partial-pool meaning overlap — resolved, unchanged.** The direct 昭 and 朗 exclusions still block both target directions and wrong/wrong coexistence in the six retained fixtures. Those fixtures did not demonstrate a shipped depleted session or an original full-pool 爽 defect.
- **珠 alias gloss — resolved, unchanged.** The 珠 link remains “jewel; pearl; abacus bead,” with the shared bead sense taught in canonical 玉 (JMdict **1240530 senses 8 and 10**). It does not import 玉’s coin suffix into the alias gloss.

## Optional

**狩猟 label polish — adopted.** “Hunting wild animals” remains the actual quiz label; this final change only aligns the two body passages with it.

## Limits

Shipped depleted-pool reachability remains **unverified**. The earlier reading and reverse probes retain their original pool and inventory limits, including 珠’s three latent name-reading overlaps. The retained lint record is unchanged: six inherited errors, 62 inherited warnings, and one 爽 alias warning. Prior live-source denials stand; the 予 and 監獄 source observations were the author’s, not my fresh fetches. The denied sibling reads do not count as review, and this serial confirmation does not erase the initial Claude paired-call exception.

The packet reports rerun validator, audit, manifest, and package checks, not fresh selector samples. I did not independently rehash the archive or re-extract the full dictionary set. No publication, native execution, native-speaker, or device acceptance is claimed.
