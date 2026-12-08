# B213 R5 Independent Review — Comprehensibility & Scoped Coverage

- **Candidate:** `35939670e542be09ef1f70ef953f29a36ad849b2` (sole parent `e6cb20c88e65f8cbd538fbaeb01b2650e186e90e`, `contentVersion: 0261da39861537f1`)
- **Packet:** `b213-35939670e542-blind` (inventory SHA-256 `7742ce0b41a93d9e53aa94e1501b50a6766236439d2a435ff89474ec0a75f0b0`)
- **Actual model:** `gemini-4-neon` (Gemini 4 Neon)
- **Overall verdict:** **CLEAN** for Comprehensibility and **CLEAN** for Scoped Coverage across all 17 article scopes (10 full + 7 retained). Zero actionable findings.

## R4 → R5 Delta Recheck (`23-since-r4.diff`)

Only `words/夕暉.md` and `words/朔望.md` changed since R4 (`contentVersion: 4b430f00826cd690`); the other 15 articles have identical blob hashes to R4 and carry forward unchanged R4 CLEAN evidence.

1. **`words/夕暉.md`** — **CLEAN (Comprehensibility) / CLEAN (Scoped Coverage)**
   - **Two uses of headword & teaching vs. comparison:** `## Meaning` now teaches `夕暉` (`せっき`) with two distinct original literary examples (`夕暉が山を照らす。` and `友を見送ったあと、川面の夕暉だけが目に残った。`), moving the everyday `夕日` contrast (`In everyday speech: 部屋に夕日が差している。`) cleanly into `## Synonyms and antonyms`.
   - **Readings & provenance:** All kana readings in the new sentence (`ともをみおくったあと、かわものせっきだけがめにのこった。`) are accurate and use the modern headword reading `せっき`. `## Distinctive meaning` clearly separates `せっき` from the historical *Nihon Kokugo Daijiten* / *Taiheiki* reading `せきき` and explicitly states both examples above are original sentences, not quotations.
   - **Readability (390px & 1280px):** `mobile-11.png` and `desktop-11.png` show clean wrapping, zero overflow, clear link contrast, and clear separation between literary `夕暉` teaching examples and everyday `夕日` comparison.

2. **`words/朔望.md`** — **CLEAN (Comprehensibility) / CLEAN (Scoped Coverage)**
   - **Two uses of headword & sense coverage:** Replacing the R4 component-glossary bullet (`朔は新月、望は満月です。`, which did not use `朔望`) with `江戸城では、朔望に大名が将軍に拝謁した。` means both `## Meaning` bullets now use the compound headword `朔望` (`さくぼう`) directly—bullet 1 illustrating the traditional calendar date pair (`朔望に`, first and fifteenth of a lunar month) and bullet 2 illustrating the lunar phase cycle (`朔望の周期`, with the bold **next new moon** clarification).
   - **Readings & source/register distinction:** Full kana reading (`えどじょうでは、さくぼうにだいみょうがしょうぐんにはいえつした。`) is exact. Register shifts naturally between historical narrative (`拝謁した。`) and explanatory prose (`約二十九日半です。`), with the Edo Castle historical context explicitly linked under `Historical example:` (HTTP 200 in `15-links.json`).
   - **Readability (390px & 1280px):** `mobile-15.png` and `desktop-15.png` render cleanly with zero overflow, clear hierarchy, and legible wrapped links.

## Per-Article Verdicts

### New Articles (10 full scopes)
| Article | Comprehensibility | Scoped Coverage | Basis |
| --- | --- | --- | --- |
| `kanji/暉.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `kanji/暢.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `kanji/曙.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `kanji/朋.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `kanji/朔.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `words/夕暉.md` | CLEAN | CLEAN | Re-verified in full + R5 desktop/mobile pixels |
| `words/流暢.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `words/曙.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `words/朋党.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; full R5 text verified) |
| `words/朔望.md` | CLEAN | CLEAN | Re-verified in full + R5 desktop/mobile pixels |

### Retained Articles (7 edit/interaction scopes)
| Article | Comprehensibility | Scoped Coverage | Basis |
| --- | --- | --- | --- |
| `kanji/党.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; R5 diff/text verified) |
| `kanji/友.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; R5 diff/text verified) |
| `kanji/夕.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; R5 diff/text verified) |
| `kanji/望.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; R5 diff/text verified) |
| `kanji/流.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; R5 diff/text verified) |
| `words/友.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; R5 diff/text verified) |
| `words/暁.md` | CLEAN | CLEAN | Unchanged since R4 (carried forward; R5 diff/text verified) |

## Actionable Findings
None.

## Optional Non-Blocking Note
- In `words/夕暉.md` (`## Meaning`), bullet 1 carries the prefix `Literary description:` while bullet 2 has no label. Both are clearly literary and original (stated in `## Distinctive meaning`), so this does not impair comprehension; keeping or dropping the label is purely editorial.

## Directly Inspected Files & Pixels
- **Blind packet (`b213-35939670e542-blind`, read serially via direct `view`):** `shared-read-list.json`, `00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `17-since-prior.diff`, `22-since-r3.diff`, `23-since-r4.diff`, `11-render-index.json`, `15-links.json`.
- **R5 PNG pixels directly inspected (`b213-35939670e542-render`):** `mobile-11.png`, `mobile-15.png`, `desktop-11.png`, `desktop-15.png`.
- **Carried unchanged R4 pixel evidence (`b213-e29d14d523cb-render`, for unchanged articles):** `mobile-00.png`–`mobile-09.png`, `mobile-14.png`, `desktop-06.png`, `desktop-14.png`.

## Coverage Limits
- Local Python-Markdown/Edge renders (1280px / 390px CSS px) are preview evidence only, not native Android/device acceptance.
- External URLs (including the Tokyo Metropolitan Library link) were verified for HTTP 200 reachability via `15-links.json`, not fetched live during this review.
- Unchanged R5 screenshots outside the 4 inspected files (`desktop-11/15`, `mobile-11/15`) were not re-viewed in R5; their unchanged article blobs rely on carried-forward R4 visual evidence (and for `words/友.md`, `words/暁.md`, `words/曙.md`, `words/流暢.md`, carried-forward R2 visual evidence where unchanged).