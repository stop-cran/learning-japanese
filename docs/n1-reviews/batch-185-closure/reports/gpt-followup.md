## Snapshot

**The original learner-facing findings are resolved. Bounded quiz safety and scoped coverage are CLEAN; confirmation-record consistency NEEDS FIX.** One ledger entry still points to the removed word card, and four selector-binding digests disagree with the committed manifest. Neither discrepancy demonstrates a learner-facing regression.

B185 `27c2caa71ee5ede97e2b1441149bfd18b2fd42a8`, content version `f4692e8b434c5fa9`, compared with `928316385de748adf93e4b2d4ac64ba32b3087c2`. The candidate is committed; some supplied selector proofs were generated on the corrected working tree before the freeze.

## Scope

Read all 27 retained new articles, 23 reused articles, five comparison articles, the 19-article diff including the deletion, all 180 pinned dictionary families, and every listed confirmation record. Reviewed all 3,432 unfiltered word-meaning labels and their memberships across 38 targets, including fallback promotions. This is the original reviewer’s consistency, meaning/reading quiz-safety, and scoped-coverage review. Standalone correctness and comprehensibility were not reviewed.

## Verdicts

| Articles | Assigned-facet disposition | Scoped coverage |
|---|---|---|
| New kanji: 窃、窒、窯、粛 | CLEAN in the reviewed pools | CLEAN |
| New kanji: 窮、竜、簿、粘 | CLEAN in the named reading pools; see the separate 竜 ledger defect | CLEAN |
| New kanji: 箇、篤 | CLEAN; alternate-spelling and recognition links are qualified | CLEAN |
| New words: 厳粛、窮屈 | CLEAN; direct 厳重 exclusions resolved | CLEAN |
| New words: 危篤、窒素、竜巻、恐竜、窒息、窯、篤志家 | CLEAN; revised passages and links checked | CLEAN |
| New words: 窃盗、窮地、窯業、名簿、帳簿、粘土、粘る、自粛 | CLEAN in the reviewed pools | CLEAN |
| Reused kanji: 厳、屈、帳、志、素 | CLEAN; five lists corrected | CLEAN |
| Reused kanji: 個、危、厚、名、土、地、家、巻、恐、息、所、業、盗、自 | CLEAN for the reused passages; separate digest limitation for 名、土、自 | CLEAN |
| Reused words: ねばねば、個所、厚い、極める | CLEAN for the reused passages; separate digest limitation for ねばねば | CLEAN |
| Removed `words/竜.md` | RESOLVED by removal; no word target remains | Not applicable; both selected kanji readings remain covered |

## Findings

**Resolved — the two direct strictness collisions.** `words/厳粛.md` and `words/窮屈.md` add only `厳重` to their existing `quiz_exclusions` and link to it under “Synonyms and antonyms.” The actual labels are “solemn; grave,” “cramped; constrained,” and “strict; rigorous; secure.” JMdict `1262670` s2 and `1230080` s2 include strictness; `1262660` s1 supports 厳重. The actual-corpus comparison reports full-pool hits of `100→0` in each direction for 厳粛/厳重, `0→0` for 窮屈→厳重, and `1→0` for 厳重→窮屈. All four directed partial-pool checks went `100→0`, retaining two wrong choices rather than restoring an exclusion. The selector checks either side, so 厳重 did not need an edit. These are direct pairs, not a transitive synonym rule.

**Resolved — the optional 竜 word collision and its inbound article links.** The original `dragon` prompt could show `辰 (たつ)` / “Dragon zodiac sign” in all 100 supplied partial-pool draws; JMdict `1629170` s1 and `1416290` s1 explain the ambiguity. The diff removes `words/竜.md` and its links from `kanji/竜.md`, `words/恐竜.md`, and `words/竜巻.md`; the corrected corpus and manifest omit it. The standalone footer repair and word-level exclusion are therefore **withdrawn as remedies**, not dismissed as invalid findings. The retained character-level 辰 exclusion is separate. 恐竜 and 竜巻 still teach リュウ and たつ (`1591710` s1; `1597060` s1); `1629170` s3 restricts the shogi sense to りゅう/りょう, and `1587250` supports the irregular whole word 竜蝦, not productive いせ.

**Resolved — navigation, reused lists, and article citations.** The コ row in `kanji/箇.md` links ここ explicitly as the *unrelated location pronoun* (`1288810` ss1–2 versus 箇箇 `1593190` s1). `words/窒素.md` links 酸素 (`1304350` s1 versus `1422530` s1); `words/竜巻.md` links the unchanged 台風 article, whose “typhoon” is distinct from `1597060` s1. The five reused Notes now list 粛 in 厳、窮 in 屈、簿 in 帳、篤 and 家 in 志、and 窒 in 素. 厳粛、窮屈、帳簿 are linked on introduction, and 帳 names all three linked チョウ articles instead of saying “both.” The `危篤` footer adds 重篤 `1336610` s1 alongside `1218680` s1 without imposing a universal severity ranking. The `窮屈` footer distinguishes taught senses 1/3 from recognition senses 2/4 of `1230080`.

The other changed passages introduce no in-scope regression: the `窒息` risk example marks 子ども with が and the cause with で (`1422540` s1); `篤い` is recognition-only for warmth (`1275320` s2, not physical thickness s1 or serious illness s3); `粛む` remains source-only, distinct from the usual 慎む uses and the 謹む restriction (`1598000` ss1–3). The added kana for 竈/竃、恐龍、龍巻 match `1546450`, `1591710`, and `1597060` s1 respectively; 釜 remains a separate cooking-vessel family (`1209080` s1).

**Unresolved — one stale source record, high confidence.** The 竜/リョウ row in `confirm-ledger-readingDispositions.txt` still says “the linked &竜 article uses たつ as primary.” `confirm-diff-1.txt`, `kanji/竜.md` Readings hunk, removes that exact claim and `confirm-diff-3.txt` deletes the target. Remove the stale clause from the source record. This does not require restoring the card or changing the selector.

**Unverified — exact binding of four pre-freeze evidence records, high confidence in the discrepancy.** `confirm-selector-binding.json` → `runtimePaths` and `confirm-manifest.txt` → `changes.after` give different SHA-256 prefixes for the same paths: `kanji/名.md` `8987c936` vs `2dd59f34`, `kanji/土.md` `18ab6ba8` vs `ac69f850`, `kanji/自.md` `5500020b` vs `43c2818e`, and `words/ねばねば.md` `b6b61263` vs `30405ed7`. The packet does not establish whether normalization explains the difference. Reconcile or regenerate those bindings from the committed archive. This is not a demonstrated header change or a failed package check.

**Bounded selector and integration results.** The 26 direct word pairs remained excluded in the reviewed directions and short pools. I checked promoted choices, not just cutoffs: `乱暴` (“violent; rough; reckless”) is a promoted 厳粛/厳重 foil, and `接続` (“connection; joining”) was sampled outside the cutoff for 継続; neither supplies the target meaning. The 34 direct kanji pairs were checked against targets and between wrong choices; no new kanji reached the ten documented reverse meaning fallback prompts. Exact word-reading enumeration found no attested wrong key for the 17 retained words, including historical 名簿/みょうぶ (`2639540` s1) and the alternate 粘土 readings (`1469760` s1); reverse 缶/かま stayed unreachable (`2085390` s1). The four kanji reading probes—窮/グウ、竜/リン、簿/ホ、粘/デン—were unreachable in every corrected named case across the 64 two-state cases and 6,400 draws: curated choices filled all three slots. The three raw `reading_options` flags remain in the record and overestimate reach in those pools. グウ is an attributed sensitivity probe, not an established lexical reading. Reverse 雄/よう was newly reachable only as a **name** reading in the named Starter extension; 益/よう was not newly reachable.

The corrected records show 10 new kanji, 17 new words, 10 stroke assets, 23 reused articles, 41 mapped reciprocal pairs, and 13 selected keys out of 27 frozen rows, with no source-only key offered as a correct answer on those cards. Reuse preserves N2 個所 `[個, 所]`, N5 厚い `[厚]`, kana-first ねばねば `[]`, and 極める/きわめる; the alternate-spelling boundaries match `1590250` ss1–2, `1275320` ss1–3, `1600180` ss1–2, and `1591970` ss1–3. The committed manifest reports 37 additions, 23 modifications, no removals **against the accepted base**, 10,687 verified runtime entries and 10,688 packaged files including the manifest. The unpublished 竜 word is a deletion only against the initial candidate. Publication accounting remains 868/1,228: 862 N1 and six retained N2 placements; 360 are absent from publication, including these ten local drafts.

## Optional

**Resolved polish:** `kanji/竜.md` now points “above,” and `words/篤志家.md` calls “volunteer” and “supporter” glosses of one sense (`1455480` s1). **Still optional:** stronger visual foils for 竜 and 簿; replacing the current ones would warrant rechecking reading fallback. No standalone 竜 card or other vocabulary expansion is required.

## Limits

The author-fetched Kanjipedia 篤い example `友情に―い` and Daijisen lexical entries for 竜 support the exact collocation and recognition of たつ/りょう, respectively. They are **not** fresh reviewer retrievals or evidence of frequency, a mandatory default, or unrestricted substitution. The supplied ports and exact enumerations establish the named cases, not arbitrary future pools, native execution, phone acceptance, or publication. I did not rerun or rehash the artifacts; the raw word-option tables were supplied by hash and summary, alongside the full labels and exact reading evidence. Lint is **not green**: 11 inherited errors, 82 inherited warnings, and one explained 箇/個所 alternate-spelling warning.
