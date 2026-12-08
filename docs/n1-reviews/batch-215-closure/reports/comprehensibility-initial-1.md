B215 blind English-speaking learner-comprehensibility and scoped-coverage review (candidate `071f654ddcd7c796f510cf34bf9ffaa4b5bebd81`, parent `9cd728302d189544ce35767d0fb43b4db7d792d7`).

### Verdicts by scope (all 12)

| Exact article path | Scope type | Comprehensibility | Scoped coverage | Evidence summary |
| --- | --- | --- | --- | --- |
| `kanji/楊.md` | Full review | CLEAN | CLEAN | Senses, `昜` phonetic vs `やなぎ`, `楊` vs `柳` & `川柳` warning, look-alikes (`陽`/`湯`/`揚`) clear. Inspected `desktop-00.png`, `mobile-00.png`, `mobile-00-table-00.png`. |
| `kanji/槙.md` | Full review | CLEAN | CLEAN | `犬槙` vs `まき`/`高野槙`, `真`/`眞` (`槙`/`槇`) distinction, `テン` source-only vs `シン` (`柏槙`), `こずえ`→`梢` guidance clear. Inspected `desktop-01.png`, `mobile-01-table-00.png` (`槙` vs `槇` glyphs visibly distinct). |
| `kanji/樺.md` | Full review | CLEAN | CLEAN | `樺` vs `樺色` (explicitly not white bark), `かば`/`かんば` (`しらかば`/`しらかんば`) same-tree distinction, `華`/`橋`/`椰` contrast clear. Inspected `desktop-02.png`, `mobile-02-table-00.png`; fetched Kanjipedia `樺`. |
| `kanji/檀.md` | Full review | CLEAN | CLEAN | `白檀` (`びゃくだん`) vs `黒檀` (`こくたん`) voiced/unvoiced and different-tree contrast, `まゆみ` & `檀家`, `壇`/`仏壇` (`土` radical) warning clear. Inspected `desktop-03.png`, `mobile-03-table-00.png`. |
| `words/犬槙.md` | Full review | CLEAN | CLEAN | Both translated examples natural/accurate; `犬` non-literal note, `槙`/`槇` spelling, `高野槙`/`植木`/`松` contrasts, and `typing_hint` ("Second kanji has 真 on the right.") align. Inspected `desktop-08.png`, `mobile-08.png`. |
| `words/白樺.md` | Full review | CLEAN | CLEAN | Both translated examples natural/accurate; `し・ら・か・ば` vs `しらかんば` matches `typing_hint` ("Two kanji; four kana."); `一本` tree-counter note clear. Inspected `desktop-09.png`. |
| `words/白檀.md` | Full review | CLEAN | CLEAN | Both translated examples natural/accurate; `ビャク`+`ダン` breakdown, scent vs material contrast (`白檀の香り` vs `白檀の扇子`), and `typing_hint` ("Two kanji; start with 白.") clear. Inspected `desktop-10.png`. |
| `words/黒檀.md` | Full review | CLEAN | CLEAN | Both translated examples natural/accurate; `こく+たん` (not `こくだん`), `黒檀` vs `黒壇` matches `typing_hint` ("Second kanji has 木 on the left."), `黒い机` vs `黒檀の机` contrast clear. Inspected `desktop-11.png`. |
| `kanji/犬.md` | Edited passages & interactions | CLEAN | CLEAN | Added `[犬槙](../words/犬槙.md) いぬまき (yew plum pine; a plant name)` in `いぬ-` row cleanly separates the plant name from `犬死に` ("useless" prefix). Inspected `desktop-04.png`. |
| `kanji/白.md` | Edited passages & interactions | CLEAN | CLEAN | Added `[白檀](../words/白檀.md) びゃくだん` (`ビャク`) and `[白樺](../words/白樺.md) しらかば` (`しら-`) fit table style and match linked word cards. Inspected `desktop-05.png`, `mobile-05-table-00.png`. |
| `kanji/黒.md` | Edited passages & interactions | CLEAN | CLEAN | Added `[黒檀](../words/黒檀.md) こくたん (ebony)` in `コク` row fits table style and matches linked word card. Inspected `desktop-06.png`. |
| `words/柳.md` | Edited passages & interactions | CLEAN | CLEAN | Added `typing_hint: One kanji with 卯 on the right.` and two sentences linking `[楊](../kanji/楊.md) (やなぎ)` cleanly disambiguate `柳` from `楊`/`楊柳` in reading and Type prompts. Inspected `desktop-07.png`. |

### Actionable findings
None (0 blocking or required learner-comprehensibility or scoped-coverage defects).

### Optional suggestions (non-blocking)
- `kanji/樺.md` (Readings table, `カ` row): `Kanjipedia gives 樺燭 (かしょく) as an example; 樺 is カ.` Unlike `楊枝` (toothpick) and `柏槙` (Chinese juniper) on sibling cards, `樺燭` has no English gloss (consistent with Kanjipedia itself omitting one on that page). If a cited dictionary gloss is available, adding a brief parenthetical gloss would help a beginner know what `樺燭` means.

### Evidence provenance: freshly inspected vs recorded checks
- **Freshly inspected (this review):**
  - All 8 files in `shared-read-list.json` read in full (`00-readme.txt`, `01-snapshot.json`, `02-articles-01.txt`, `02-articles-02.txt`, `03-retained.diff`, `04-declarations.json`, `05-selected-families.xml`, `18-preselection-controls.json`).
  - Supplemental packet artifacts read directly: `06-family-lookup.json`, `08-type-installed.tsv`, `09-reverse-kanji.json`, `09-reverse-word-screen.json`, `10-gates.json`, `11-render-index.json`, `15-links.json`, `16-canonical-validator.txt`, `19-reciprocity.json`, `gate-lint.txt`, `kanji-meaning-01.txt`, `kanji-reading-01.txt`, `words-meaning-binding.json`, `words-reading-01.txt`, and JMdict entries in `family-packets-01.txt` / `family-packets-02.txt`.
  - Live headed source check via `web_fetch`: Kanjipedia `樺` (`https://www.kanjipedia.jp/kanji/0000713000`), confirming `樺燭(カショク)` and both senses.
  - Actual rendered pixels inspected (18 PNGs in `b215-071f654ddcd7-render`): all 12 desktop previews (`desktop-00.png` through `desktop-11.png`), `mobile-00.png`, `mobile-08.png`, and 5 mobile overflowing-table right-edge captures (`mobile-00-table-00.png`, `mobile-01-table-00.png`, `mobile-02-table-00.png`, `mobile-03-table-00.png`, `mobile-05-table-00.png`). All inspected pixels showed clean typography, distinct glyphs (`槙` vs `槇`, `檀` vs `壇`, `柳` vs `楊`), and legible table wrapping/scrolling with no clipped text.
- **Taken from recorded checks (not re-executed here):**
  - JVM selector trials (`08-type-installed.tsv`, `kanji-meaning-01.txt`, `kanji-reading-01.txt`, `words-meaning-binding.json`, `words-reading-01.txt`), reverse screens (`09-reverse-kanji.json`, `09-reverse-word-screen.json`), pre-selection controls (`18-preselection-controls.json`), gate runs (`10-gates.json`, `16-canonical-validator.txt` 0 errors; note `gate-lint.txt` exited 1 on `phonetic`/`phonetic-compound` schema keys, outside learner comprehensibility), link reachability (`15-links.json`, 84 local links + external HTTP 200), reciprocity (`19-reciprocity.json`, 0 failed directions), and Kotobank publisher heading hashes (`04-declarations.json`).

### Limits
- Rendered previews are local responsive Python-Markdown HTML, not native Android rendering, fonts, or device acceptance.
- 13 mobile PNGs in `b215-071f654ddcd7-render` were not individually viewed (`mobile-01.png`–`mobile-07.png`, `mobile-09.png`–`mobile-11.png`, `mobile-04-table-00.png`, `mobile-06-table-00.png`); those articles were verified via full text reads and full desktop renders (plus right-edge table captures for `槙`, `樺`, `檀`, `白`).
- External publisher pages on Kotobank and Kanjipedia entries other than `樺` were not freshly fetched over the network; claims for those were checked against `05-selected-families.xml`, `family-packets-01/02.txt`, and recorded headings in `04-declarations.json`.