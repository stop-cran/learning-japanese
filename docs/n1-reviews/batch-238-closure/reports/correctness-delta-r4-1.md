Snapshot: 0fd8178ab3f4903f843f7ad8f78c5eb2c6ee7d3c
Model: Claude Opus 5.5 (claude-opus-5.5)

B238 r4 delta recheck: correctness and scoped coverage. Read-only. Base 314cc2cd; prior reviewed revision r2 d1a4767a. r3 was not reviewed, because it was superseded.

## Reconciliation of my R2 optional items

**1. 黎's sound-element wording and the ledger glyph limit: RESOLVED.**
- New text: "written with 禾 on the left and 勿 on the right; in 黎 the 勿 is shortened to 勹 with one stroke inside."
- I viewed the writer's enlargements:
  - jt-119eb7-big.png, 字通's gaiji: clearly 禾 with 勿 on the right.
  - kp-3483-big.png, Kanjipedia's 省略形 image: 勹 enclosing a single slanting stroke, that is, 勿 less one stroke. This matches the upper-right element of 黎.
- The wording is faithful to both sources as images.
- One nuance, not an error. Kanjipedia's text says the image "は省略形", meaning a shortened form of 音符𥝢. The image shows only the right-hand part, because 禾 is shared with 黍. Reading this as "the 勿 is shortened" is a fair and accurate description.
- Not printing 𥝢 (because of RareHanTest) and not calling it the 古文 of 利 (which neither cited page says) are both acceptable.
- The ledger's glyphImages.limits now correctly says that Kanjipedia prints 𥝢 as text and that 字通 shows it as an image. The correction field records the change accurately.

**2. Surname note on 黛: decline ACCEPTED; item withdrawn.**
- The card makes no claim about names.
- Digital Daijisen's 黛 entry has no 名のり field. The only surname evidence is the Wikipedia section on Weblio (shortClause 日本人の姓のひとつ).
- This was a nice-to-have, not a correctness gap.

**3. 翠黛's register: RESOLVED.**
- "come from literary works … quotes the poetry anthology 新撰朗詠集" describes the provenance of the examples without assigning the word a register label that no cited dictionary gives. That is the right call.
- I checked the live Weblio/Digital Daijisen 新撰朗詠集 page: 平安後期の詩歌集。2巻。藤原基俊撰。鳥羽天皇のころ成立か。朗詠用の和歌・漢詩を集め…
- So "poetry anthology" is fair. "Early twelfth century" agrees with the Seisenban's 12C前 and with Toba's reign (1107–1123).

**4. Sunburnt nuance of 黎黒: decline ACCEPTED; item withdrawn.**
- 字通 says only 黎黒の意があり、それで農民をいう語となった. "Sunburnt" would be an inference.

**R2 limit on relative links: closed on supplied evidence.**
- According to the author's link check (b238-0fd8178ab3f4-links.json, which I did not open), all 78 relative links resolve and all 33 external links return 200.
- 明's unlinked 夜明け is in an unchanged passage and outside scope.

## Changed passages: regression check

All 5 changed scopes match between 08-article-delta.diff and r2-r4.diff. 明.md is byte-identical (09-revision-bindings.json).

- **黎.md**, Meaning and origin ¶3. See item 1. The rest of the paragraph is unchanged, and "share the 禾 at the top left" is still consistent with the new wording. No regression.
- **黛.md** ¶1: 青黛 (せいたい), "blue eyebrow ink".
  - Supported by Digital Daijisen 青黛 sense 1, 青いまゆずみ (supplied capture clause), and by JMdict 2631380 sense 1, "blue eyebrow makeup" [obs] (pinned XML, which I read).
  - The sentence still parses correctly: 翠黛, 青黛 "…", and 粉黛 "…", hence makeup.
  - No regression.
- **黎明.md** Meaning: 夜明け (よあけ) and 明け方 (あけがた). Both readings match JMdict 1537150 and 1532300 in the pinned XML. No regression.
- **翠黛.md** Distinctive meaning, plus a new Dictionary-line link to [新撰朗詠集](weblio). I verified the link live: it resolves to the Digital Daijisen entry. The sentence is otherwise unchanged. No regression.
- **翠.md** Meaning and origin: "Read 翠 as スイ in 翠玉 and 翠黛".
  - Both are linked on the card and read すいぎょく and すいたい (JMdict 2736090 すいたい).
  - This fixes r2's now-incomplete "the gemstone name".
  - No regression.
- **Ledger** (docs/n1-sources/batch-238-progress.json):
  - The new changedReusedPassages entry for 翠 matches the article diff.
  - The "reason" strings of three sibling 翠 entries were updated to mention the Meaning and origin change. That is consistent.
  - The supplementaryWordHeadings binding for 新撰朗詠集 matches the live page.
  - glyphImages.limits and correction: see item 1.
- No front matter, readings, quiz data, exclusions or stroke data changed (revision-sources frontMatterChanged: []; the diff touches no front matter).
- **No new claim is unsupported.**

## Verdicts (correctness / scoped coverage)

- kanji/黎.md: CLEAN / CLEAN
- kanji/黛.md: CLEAN / CLEAN
- words/黎明.md: CLEAN / CLEAN
- words/翠黛.md: CLEAN / CLEAN
- kanji/明.md (byte-identical to r2): CLEAN / CLEAN
- kanji/翠.md (changed passages): CLEAN / CLEAN

## New actionable findings

None.

## Optional suggestions

None new.

## Material read

**Packet b238-0fd8178ab3f4-blind**, each file in full, one call per file:
- shared-read-list.json
- 01-snapshot.json
- 02-articles-01.txt, 02-articles-02.txt, 02-articles-03.txt
- 03-retained.diff
- 04-declarations.json
- 05-relevant-families-01.xml
- 06-publisher-evidence.json (full)
- 08-article-delta.diff
- 09-revision-bindings.json

**b238-0fd8178ab3f4-delta-evidence**, each in full: revision-sources.json, jmdict-entries.xml and r2-r4.diff.

**Images** (the writer's enlargements, hashes listed in revision-sources.json; I did not re-hash them):
- b238-research\glyph-images\kp-3483-big.png
- b238-research\glyph-images\jt-119eb7-big.png

I did not view the original-size kp-3483.png or jt-119eb7.gif.

**Live page checked in this recheck:** Weblio 新撰朗詠集 (Digital Daijisen).

**Carried over from my R2 live checks:** Kotobank 翠黛 and 黎明; Kanjipedia kanji 黎 and 黛; Kanjipedia kotoba 黎明.

## Limits and reliance on author-supplied evidence

- The 青黛 Digital Daijisen clause comes from the supplied capture, not a live check. JMdict support for it rests on the pinned XML.
- The link-check results are the author's; I did not open b238-0fd8178ab3f4-links.json.
- I did not open b238-r4-revision-comparison.json or b238-r4-revision-allowed.json. My statement that no selection, quiz or stroke data changed rests on those files' description and on the diff, which shows no front-matter change.
- I did not inspect the rendered pages.
- No Git, commands or other reviewers' reports were used.