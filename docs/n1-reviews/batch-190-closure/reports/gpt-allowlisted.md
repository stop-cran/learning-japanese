## Snapshot

**B190 `e8b355ee61730be9ef1af81db607f602fa595bfa` confirms both original meaning-quiz fixes.** The complete contract supports qualified source-only coverage for 虜 and 虞; it does not verify the eight written uses. One separate item remains unresolved: the word-meaning quiz samples 紺 for 褐色, and the supplied evidence does not establish whether the prompt disambiguates the brown reading.

This read-only confirmation compares `e8b355ee61730be9ef1af81db607f602fa595bfa` with the original review snapshot `b5c7955c2f3854b0449bcbd9271ca4828701a323`. The accepted base is `d6e1c4d7de940ce1088e31ed6c13880c8dacb6a8`. The original report is unchanged.

## Scope

Read all named packet files serially, including all 28 new and 14 reused articles, both complete comparison articles, the seven-article diff, all 177 pinned JMdict families, frozen metadata, the complete applicable contract, and the supplied selector, label, navigation and integration evidence. Reviewed consistency, meaning and reading quiz safety, and scoped coverage. Reused articles were assessed for their B190 edits only. Standalone linguistic correctness and comprehensibility were not reviewed.

## Verdicts

**Facet** is consistency and quiz safety. **Coverage** is scoped source, reading and navigation coverage. Paths below omit `.md`.

| Article | Facet | Coverage | Disposition |
|---|---|---|---|
| `kanji/藩` | CLEAN | CLEAN | Formation and enclosure sense are now separate in both passages; header unchanged. |
| `kanji/藻` | CLEAN | CLEAN | ソウ and も have linked examples; あや stays outside practice. |
| `kanji/虐` | CLEAN | CLEAN | Notes distinguish 虐める recognition from the selected しいた.げる row. |
| `kanji/虜` | CLEAN | CLEAN | とりく qualifies as lookup-only; no written use claimed. |
| `kanji/虞` | CLEAN | CLEAN | Only おそれ is practiced; グ and seven verbal rows are clearly distinguished. |
| `kanji/蛮` | CLEAN | CLEAN | バン practiced; historical 蛮／えびす is sourced recognition only. |
| `kanji/衡` | CLEAN | CLEAN | Both コウ links and the frozen empty kun list are preserved. |
| `kanji/衰` | CLEAN | CLEAN | サイ is not drawable in the 26 tested pools. |
| `kanji/衷` | CLEAN | CLEAN | チュウ support and direct meaning guards are unchanged. |
| `kanji/褐` | CLEAN | CLEAN | カチ is attributed as *go-on*, not promoted to practice. |
| `words/均衡` | CLEAN | CLEAN | Direct 平衡 guard; バランス also independently blocked by title equality. |
| `words/平衡` | CLEAN | CLEAN | Revised compound explanation preserves へいこう and the existing guards. |
| `words/恐れ` | CLEAN | CLEAN | Keeps `[恐]` and the rare 虞 recognition link. |
| `words/折衷` | CLEAN | CLEAN | Mixing guards and せっちゅう links preserved. |
| `words/捕虜` | CLEAN | CLEAN | 虜 and 囚人 guarded; ほりょ links verified. |
| `words/海藻` | CLEAN | CLEAN | 藻’s one-sided declaration protects both directions. |
| `words/藩` | CLEAN | CLEAN | はん entry and domain links preserved. |
| `words/藩主` | CLEAN | CLEAN | G1 resolved; 諸侯 is directly excluded. |
| `words/藻` | CLEAN | CLEAN | 海藻 protected; freshwater and marine senses remain distinct. |
| `words/虐げる` | CLEAN | CLEAN | Both mistreatment guards effective; しいた／げる allocation preserved. |
| `words/虐待` | CLEAN | CLEAN | Direct mistreatment and misuse guards preserved. |
| `words/虜` | CLEAN | CLEAN | Archaic りょ is attested but not drawable as a wrong reading. |
| `words/蛮勇` | CLEAN | CLEAN | 乱暴 guard and ばんゆう links preserved; model-clause attribution remains supplied evidence. |
| `words/衰える` | CLEAN | CLEAN | G2 resolved; しぼむ added without removing any prior guard. |
| `words/衰退` | CLEAN | CLEAN | すいたい links and decline guards preserved. |
| `words/衷心` | CLEAN | CLEAN | Feeling guards preserved; the supplied source observation supports the cited model. |
| `words/褐色` | **UNRESOLVED** | CLEAN | Wrong-reading keys are clean in the model; see the 紺 meaning-label issue below. |
| `words/野蛮` | CLEAN | CLEAN | 乱暴 guard and やばん links preserved. |
| `kanji/主` | CLEAN | CLEAN | 藩主 backlink and citation. |
| `kanji/勇` | CLEAN | CLEAN | 蛮勇 backlink and citation. |
| `kanji/均` | CLEAN | CLEAN | 均衡 backlink and citation. |
| `kanji/平` | CLEAN | CLEAN | 平衡 backlink and citation. |
| `kanji/待` | CLEAN | CLEAN | 虐待 backlink and citation; one prior metadata warning removed. |
| `kanji/心` | CLEAN | CLEAN | 衷心 backlink and citation. |
| `kanji/恐` | CLEAN | CLEAN | 恐れ backlink and citation. |
| `kanji/折` | CLEAN | CLEAN | 折衷 backlink and citation. |
| `kanji/捕` | CLEAN | CLEAN | 捕虜 backlink and citation. |
| `kanji/海` | CLEAN | CLEAN | 海藻 backlink and citation; inherited CRLF accounted for. |
| `kanji/色` | CLEAN | CLEAN | 褐色 backlink and brown-reading citation. |
| `kanji/退` | CLEAN | CLEAN | 衰退 backlink and citation; one prior metadata warning removed. |
| `kanji/野` | CLEAN | CLEAN | 野蛮 backlink and citation; one prior metadata warning removed. |
| `words/いじめる` | CLEAN | CLEAN | 虐める recognition backlink; kana identity, level and `kanji: []` preserved. |

The unchanged comparison articles `words/諸侯` and `words/しぼむ` are **CLEAN for their G1/G2 roles**. They are evidence articles, not new or reused coverage additions.

## Findings

**G1 — 藩主／諸侯: resolved.** `words/藩主.md` front matter now declares `[諸侯]`. Its *Synonyms and antonyms* passage distinguishes a lord identified by their domain from the collective term. The actual labels are **“domain lord; daimyo”** and **“feudal lords.”** JMdict **1481780 s1** gives *feudal lord; daimyo*, and **1344250 s1** gives *feudal lords; barons; princes*. The English number difference did not disambiguate the bare prompt.

**G2 — 衰える／しぼむ: resolved.** `words/衰える.md` appends `しぼむ` to its exclusions. Its *Synonyms and antonyms* passage preserves the withering overlap without suggesting that 衰える describes a balloon deflating. Actual labels are **“weaken; decline”** and **“wilt; shrivel; deflate.”** JMdict **1372430 s1** includes *become weak; decline; wither*; **1427460 s1** includes *wither; wilt; shrivel; deflate*.

`confirm-meaning-delta.txt` compares the actual initial and corrected 5,633-word selector corpora. Full-pool hits per 100 draws went **2→0** for 藩主, **17→0** for 諸侯, **9→0** for 衰える and **14→0** for しぼむ. All four directions went **100→0** in the partial pools, leaving two wrong choices rather than restoring the forbidden one. No new label entered the printed modeled tier; the only newly sampled label in that actual delta was 藩主 → 患者, **“patient receiving medical care,”** which is not an alternative answer.

**G3 — source-only coverage: original coverage finding withdrawn; lexical attestations unresolved.** The scoped kanji-card rule calls for a real written example for each kun row. The existing *Large card expansions* paragraph explicitly allows a **qualified source-only explanation** when auditing frozen readings. Read together, the example rule governs taught uses; the qualification covers retained lookup rows that explicitly lack verified examples. `kanji/虜.md` already says this in its とりく row. `kanji/虞.md` now says it before the table, in each of the seven rows, and again in *Notes*. No policy was changed, metadata removed, example invented or practice key added.

JMdict **2843210 s1** attests **屠戮／とりく**, not a 虜-written word. The 虞 comparisons likewise attest other spellings: **1553100 s1** 慮る, **1600650/1600660 s1** the はかる families, **1588580 s1–2** 憂える and its variants, **1225420 s1** 欺く, **1271300 s1** 誤る, **1519630 s1** 望む, and **1207270 s1** 楽しむ. These are not attestations for 虞-written verbs, nor proof that no such uses exist. In contrast, **1236660 s2** supports rare 虞／おそれ for the usually-kana risk sense, not search-only 虞れ; **1245270 s1** supports the unpracticed 虞美人草／ぐびじんそう example. The exact invariants retain **25 raw rows, 14 selected rows/keys, and zero source-only keys offered**.

**Separate unresolved meaning item — 褐色／紺.** `confirm-labels-5.txt` records 紺’s actual **“navy blue; deep blue”** label as both modeled and sampled for 褐色. `words/褐色.md` correctly teaches **かっしょく**, *dark brown; tanned color* (**1208800 s1**), and its *Distinctive meaning* correctly identifies the same spelling’s dark-indigo readings (**2723690 s1**, all three permitted with 褐色). A spelling-only prompt would make **“deep blue”** defensible. Reachability is demonstrated; learner-visible ambiguity remains unresolved because the supplied selector evidence does not show whether the meaning prompt displays **かっしょく**. Confirm that cue or directly exclude 紺. This was not shown to be a correction regression. The sampled 特色 and 色彩 labels, by contrast, do not name either hue.

**Other quiz and integration checks.** The 49-target dossier supplies 1,224 actual labels, including samples outside the printed cutoff. It uses a different counterfactual from the G1/G2 delta. The 44 word pairs and 38 kanji pairs reconcile with the headers and ledgers. In particular, **均衡／バランス** was already blocked by identical **“balance; equilibrium”** titles even without its explicit edge; **均衡／平衡** depends on a direct guard. The kanji fixtures test both target roles and the pair occurring together as wrong choices. No transitive exclusions are assumed.

The raw `reading_options` result still has one conservative **サイ** diagnostic, not a pass. The deficit-aware proof shows 日・中・口 fill all three on-reading slots in all eight outcomes in each of the 26 named pools. The unsafe “initial” state in that proof is an earlier draft, not the original-review snapshot, whose kanji headers match the final ones. The 18 word-reading targets show no reachable attested alternative: 虜／りょ (**2845719 s1**) and the three dark-indigo 褐色 readings are not drawn. Reverse word 面／も stays unreachable; across 22 reverse kanji cases there is no new collision, and the Starter 面／も case for おも already existed at base (**1584680 s1–2**). The ten older kanji meaning fallback cases draw no new B190 card in the supplied model.

The changed passages show no correction-induced regression in the assigned facet. `kanji/藩.md` now separates the 艸＋潘 formation from the listed enclosure sense in both *Meaning and origin* and *Notes*. `kanji/虐.md` correctly allocates いじ to 虐 and leaves める in kana (**1195140 s1**). The attributed 褐色 lexical observation supports *go-on*, not another practice key; `words/平衡.md` retains **へいこう** and the balanced-state gloss (**1507310 s1**). The **32 reciprocal pairs** reconcile as **19 support + 13 supplementary**; the comparison links add no required reciprocal pair.

Raw lint remains **40 errors / 53 warnings**: 14 new obsolete-schema diagnostics and one new verified alternate-array warning for 虞／恐れ. Exact base is **26 / 55**; reused scope retains **26 / 52** after the 待・退・野 references resolve three warnings. Manifest **`5e153dbba8e4bb96`** records **10,880 verified runtime hashes**, **38 additions, 14 modifications, zero removals** against base; the four local packages total **10,881 files** including the manifest. Packet, raw Git and canonical manifest hashes are distinct. Published accounting stays **918/1,228** (912 N1 and six retained N2); of the 310 undelivered, ten are these local candidates and 300 are not started.

## Optional

**Resolved:** `kanji/虞.md` no longer points to the verbal rows “below”; *Notes* now refers to “the seven verbal kun rows in the table.” No remaining optional item from my initial report.

## Limits

The original partial-family evidence limit is resolved **for this packet**: all 177 supplied families were read. The original denied-path and denied-fetch limits remain; no denied target was retried. The packet’s Kanjipedia observations and model-clause attributions are author evidence, not fresh reviewer retrieval. The failed 虞美人草 fetch adds no support beyond pinned JMdict. No frequency inference was made.

This was a review of supplied source, ports and bound proof outputs, not a rerun. The selector binding distinguishes final-snapshot outputs from earlier runs carried forward with unchanged inputs. It does not certify arbitrary pools, multi-card borrowing, native execution, device acceptance, or the eventual GitHub ZIP. No files were edited or published.
