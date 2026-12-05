**B202 needs one quiz-safety fix:** directly exclude 一之宮 and 神宮 from each other’s meaning choices. Scoped coverage is **CLEAN** for all 23 articles. The other 22 articles are **CLEAN** within the assigned consistency and quiz-safety scope. I sent the finding and its evidence to the coordinating writer.

### Snapshot

Candidate `92667b1f6e4b3459db0bc38f0417984b0c548886`; integrated base `8c9644c276fef74938f5bfc3c056181ee19c94db`; selection base `301651e1f6b8dc9adce43fab0da206a3ec9a9089`; `contentVersion` `2a7f0bb8ad5cb0e3`. Exact committed objects only, with no working-tree changes included. The candidate contains an embedded signature; I did not verify cryptographic trust. The candidate is unpublished.

### Scope

One independent, read-only facet: source and metadata consistency, selected-reading support, reciprocal links, stable identities, navigation and counts, manifest and package integration, quiz labels and direct exclusions, and typing alternatives. Scoped coverage is assessed separately. Broad linguistic correctness and comprehensibility were not assigned or reviewed. No peer reports, author scorecards, or adjudication were read. Model provenance is not inferred from the launch label.

I read all ten new articles, all thirteen retained articles in full, both shards of the retained diff, and all 41 complete pinned JMdict families in `primary-01.txt` and `families-01`–`03`, cross-checked against `dictionary-index-01.txt`. I read **61 of 158** comparison articles in full, including all direct guard partners. The complete comparison reads were:

- Kanji: 且、乃、享、内、再、又、右、在、居、左、是、有、滑、伸、及、周、延、張、往、行、赴、圏、域、遍、復、繰、更、重、経. Retained guard partners 渡 and 通 are counted with the focal articles, not again here.
- Words: 寺院、流行る、潤う、神宮、神社、さくさく、するする、すんなり、とんとん、きっかり、ずっと、ちょうど、またぐ、交通、涼しい、渡る、王子、皇子、きっちり、ぴったり、まさに、栄える、盛ん、繁栄、隆盛、順調、すいすい、すっと、すらすら、儲かる、着々、豊か.

### Verdicts

| Article | Consistency / quiz safety | Scoped coverage |
|---|---|---|
| `kanji/之.md` | CLEAN | CLEAN |
| `kanji/也.md` | CLEAN | CLEAN |
| `kanji/亘.md` | CLEAN | CLEAN |
| `kanji/亦.md` | CLEAN | CLEAN |
| `kanji/亨.md` | CLEAN | CLEAN |
| `words/一之宮.md` | **NEEDS FIX** | CLEAN |
| `words/也.md` | CLEAN | CLEAN |
| `words/にわたって.md` | CLEAN | CLEAN |
| `words/心頭を滅却すれば火も亦涼し.md` | CLEAN | CLEAN |
| `words/亨通.md` | CLEAN | CLEAN |
| `kanji/一.md` | CLEAN | CLEAN |
| `kanji/却.md` | CLEAN | CLEAN |
| `kanji/宮.md` | CLEAN | CLEAN |
| `kanji/布.md` | CLEAN | CLEAN |
| `kanji/心.md` | CLEAN | CLEAN |
| `kanji/涼.md` | CLEAN | CLEAN |
| `kanji/渡.md` | CLEAN | CLEAN |
| `kanji/滅.md` | CLEAN | CLEAN |
| `kanji/火.md` | CLEAN | CLEAN |
| `kanji/通.md` | CLEAN | CLEAN |
| `kanji/頭.md` | CLEAN | CLEAN |
| `words/これ.md` | CLEAN | CLEAN |
| `words/また.md` | CLEAN | CLEAN |

For retained articles, CLEAN applies to the changed passages and their affected behavior, not to inherited prose. The new cards preserve the frozen reading arrays and select exactly の、なり、わた.る、また、コウ from supported examples. The recognition scope distinguishes provincial shrine rank from the archaic prince sense, monetary 也 from copular なり, the written に亘って variant from the kana card, the selected を-form of the proverb from other valid forms, and historical 亨通 from everyday 順調 and homophonous 交通. The typing cues identify selected spellings; they do not imply that other dictionary spellings are incorrect or automatically accepted by the client. No unsupported word JLPT level was added.

### Findings

**Minor · quiz safety · `words/一之宮.md:4,9,39–42`; `words/神宮.md:4,8,15`.** 一之宮 and 神宮 can compete as meaning choices. The per-target vector includes `神宮 — imperial Shinto shrine` (`target-一之宮-01.txt:30`, label L1055), and `reverse-meaning-01.txt:68` records 一之宮 shown for the 神宮 target. Pinned JMdict entries 2245240 and 1364500 distinguish provincial primacy from imperial association; these are **not synonyms**. But the same shrine can bear both titles: [Kashima Jingū’s official page](https://kashimajingu.jp/) identifies it as `鹿島神宮 | 常陸国一之宮` in its HTML title, which I inspected directly. That real overlap makes the bare labels plausible competing classifications without a context sentence. The two existing exclusions involving 神社 do not exclude 一之宮/神宮: the selector is symmetric but nontransitive. **Remedy:** add `神宮` to the direct exclusions on 一之宮 and add a partial-pool witness for both target orders and both meaning directions. Keep the distinct glosses. **Confidence:** high in the observed reverse exposure and shared title; medium-high in the editorial risk.

### Optional

`kanji/火.md:41` could say that **火 and 日 share the reading ひ**, not that 火 can be read ひ for both “fire” and “day.” The wording is identical at integrated-base line 40; the added proverb line correctly assigns ひ to 火. This is inherited and nonblocking.

### Limits and verification

- **Fresh Git checks:** matched all 23 article hashes and all 17 declared reciprocal link pairs; checked frozen headers and batch membership. Runtime is byte-identical to source-only checkpoint `23401635d31fedc404880a528c9fe50004366faa`. Rehashed all 11,258 committed runtime entries with canonical text normalization: no mismatches, 15 additions, 13 modifications, no removals. Manifest SHA-256: `5f6d8b2b5b58a8c551d130a4977410876e0c1bc2ec66b3667677287c0f59019b`. The supplied four-package record binds the exact candidate and lists 11,259 files including the manifest; I did not rebuild the packages. Accepted accounting remains 1,232 source rows (1,228 additions plus four retained members), 1,033 delivered (1,027 N1 plus six preserved N2), and 195 remaining name-use rows. The unpublished draft does not increment published counts.
- **Quiz evidence:** resolved the 34 individual word vectors against 1,302 distinct labels, reviewed the cutoff/sample deltas and all 244 reverse exposures, and inspected the observed labels for all 32 kanji full-pool targets. I semantically triaged large unchanged word vectors by target, not line by line across every unchanged option. The supplied proof covers 29 direct word pairs, 58 directional fixtures and 11,600 partial draws; the kanji proof covers 28 pairs, 84 partial fixtures and 32 full-pool targets × 100 draws. A guard-removed counterfactual is not an accepted-main snapshot; approximate cutoff tiers and finite samples do not exhaust reachability. The word-reading proof has an empty attested inventory for kana-headed にわたって (`b202-word-reading-proof-01.txt:12`); the pinned family supplies the reading and the inspected choices do not duplicate it, but the empty intersection is not independent evidence of alternative-reading coverage.
- **Raw diagnostics:** supplied `reading_options` and `lint` both exited 1; the other recorded gates exited 0. Exact-base lint was 10 errors and 58 warnings versus 10 and 56 here: all errors inherited, 55 common warnings, three removed, and one new heuristic warning on `kanji/亘.md:40` for the intentional kana-card `kanji: []`. The conservative 布 diagnostic flags real alternative の from fallback candidates, but in the inspected N1, All, Starter+布 and Starter+布+之 pools, curated 右・左・内 fill the three slots before fallback. That does not clear arbitrary small pools. The bounded reverse report shows no new ordinary reading collision in its scope, but shows new name-only 尚/なり and 街/また reachability in small pools; those are not taught readings.
- **Supplied execution only:** three current extracted-JVM reports bound to this runtime record 1,280 布 draws, 512 亦 attempts, and 1,856 partial plus 1,056 full word draws over the 29 guarded pairs, with zero reported failures in those cases. They use extracted parser/entity/selector code at Android revision `c253e650ab5bdab2ceb1d20d2f5183dd7f40aa07` with disclosed stand-ins; the older selector port’s bound source bytes match. This is not full Android import, UI, Type, or handset execution. The supplied 497-test log predates the citation-only checkpoint. I reran no tests or builds, opened zero render images, and verified no publication or public downloads. Publisher dictionary observations were supplied, not freshly reinspected; the fresh external read was limited to Kashima’s official title. No repository or evidence was changed.
