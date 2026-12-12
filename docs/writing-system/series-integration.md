# Writing-system series: integration record

Record of the linking pass for [issue #82](https://github.com/stop-cran/learning-japanese/issues/82): the six published
articles joined into one reading sequence, and the independent review of that pass. Conventions stay in
[series-style.md](series-style.md); each article's sources and its own review are in `<slug>-sources.md`. Those six
records still say "linking pass pending" and quote pre-integration hashes; this record supersedes both statements.

## Revisions

| Revision | Commit | Status |
| --- | --- | --- |
| Base | `67a8a318719dac60d1c389885eb8d84f6dfaac41` | `main` with all six articles |
| Review snapshot 1 | `5aebcd9527ee5784f413116bb91022cc5b524087` | local commit on the base; all three reviewers read it |
| Confirmation snapshot 2 | `1c34315b26d8d93152782f7921da7a10b233ba6b` | snapshot 1 plus the fixes below and a draft of this record |

The published commit differs from snapshot 2 only in this record's text, which `git diff --stat` between them confirms. Its id
is in the #82 hand-off, because a commit cannot name itself. Snapshots 1 and 2 are local commits that were never published
(published history holds signed commits only); the *Delivered article hashes* below identify the shipped content.

## What changed

19 pages. Out of scope by design: a seventh article, app-entry metadata and manifest sections (the later `app_entry`
marker is under *App entry marker* below, and
[kanji-cards-android#194](https://github.com/stop-cran/kanji-cards-android/issues/194) owns the entry itself), the register wording
at `kanji/食.md` line 43 (separate triage), and the six pilot kana notes (`articles/kana-fu.md`, `kana-n.md`,
`kana-particles-ha-he-wo.md`, `kana-r-row.md`, `kana-sa-ki-handwriting.md`, `kana-shi-tsu-so-n-katakana.md`, with the
README paragraph and `docs/kana-notes*.md` that belong to them). `articles/kana-sounds-and-mora.md` matches the `kana-*`
file pattern but is series article 2, not a pilot note.

| Page | Change |
| --- | --- |
| `articles/japanese-writing-system-overview.md` | Assumes says it is the first of six; Next gives a forward link and a numbered, linked list of all six in reading order |
| `articles/kana-sounds-and-mora.md` | Title and slug signposts became links (Assumes, katakana mentions, "next article" mentions, small-kana pointer); Next links article 3 and the overview; romaji-label wording (see Consistency) |
| `articles/dakuten-handakuten-and-small-kana.md` | Next links article 4 and the overview |
| `articles/katakana-for-loanwords.md` | Assumes (article 3) and Next (article 5, overview) became links |
| `articles/kanji-furigana-and-okurigana.md` | Assumes (article 3), one body mention (article 4) and Next (article 6, overview) became links |
| `articles/romaji-and-japanese-input.md` | Next says the overview lists the whole series; the Kanagawa source note no longer says "long vowels dropped" |
| `articles/compound-sound-changes.md`, `articles/japanese-nouns-and-basic-particles.md` | One backlink sentence each (below) |
| `words/平仮名.md`, `片仮名.md`, `五十音.md`, `ローマ字.md`, `漢字.md`, `あ.md`, `仮名遣い.md` | One backlink sentence each (below) |
| `README.md` | New section *Writing-system series* after *N4 grammar series*; the Writing rows are unchanged |
| `docs/writing-system/series-style.md` | Linking rule (targets exist, backlink rule); romaji-label bullets and the Hepburn/Kunrei terminology row |
| `manifest.json` | Regenerated: 15 content hashes and `contentVersion` `7d8253acfd99cbab` |
| `docs/writing-system/series-integration.md` | This record |

Front matter, titles, slugs and examples of every article and card are unchanged, and the only source-list edit is the
Kanagawa note in article 6, so quiz metadata (`quiz_exclusions` on `平仮名`, `五十音`, `ローマ字`) is byte-identical.

## Reading sequence

1 overview, 2 kana sounds, 3 dakuten and small kana, 4 loanwords, 5 kanji readings, 6 romaji and typing. Articles 2 to 5
end with "Continue with" the next article and the way back to the overview, "which lists the whole series in order"; article 1
ends with the forward link and the numbered list; article 6 says it is the last, links to the overview and points to the app's
Kana section. Prerequisite links in Assumes: 2 to the overview; 3 to 2; 4 to 2 and 3; 5 to 2 and 3; 6 to 2 and 3. Every
article keeps its Assumes paragraph and first-use explanations, so it can still be read alone.

## Backlinks

Each is one sentence: a "See ..." paragraph at the end of *Distinctive meaning* on a card, a plain sentence in a lesson.
The new links use the article's exact title as link text.

| Page | Passage it supports | Links to |
| --- | --- | --- |
| `平仮名` | the script card | article 2: basic table and sounds |
| `片仮名` | loanwords as a main use | article 4: borrowed spellings; article 2: basic table |
| `五十音` | grid, gaps and ん | article 2 |
| `ローマ字` | conventions differ; the card prescribes none | article 6 |
| `漢字` | a character does not decide the reading | article 5 |
| `あ` | あっ and the small っ | article 3: cut-off あっ and drawn-out あー |
| `仮名遣い` | particles は, へ, を kept; づ in the headword | article 2: particle readings; article 3: ぢ, づ, long vowels |
| `compound-sound-changes` | dakuten and small っ in compounds | article 3 |
| `japanese-nouns-and-basic-particles` | は wa, へ e, を o | article 2: examples of the three readings |

`振り仮名` and `送り仮名` already linked article 5. Considered and not linked: `仮名` and `文字` (definitions already
routed through the neighbouring script cards), `句読点` and `括弧` (definitions of marks; no passage the series teaches),
loanword cards such as `パーティー`, `アイディア` and `ソファー` (vocabulary cards that explain their small vowels inline and are
linked from article 4), the は, が and も lesson (grammar; no reading passage), verb and adjective lessons (article 5 already
links them; no okurigana passage), the onomatopoeia lessons (self-contained) and `kanji/食.md` (left alone). No other article
or card links to the overview; the README does, and the app entry owns the in-app route.

## Consistency check

Checked across the six, the style sheet and article 6's comparison:

- Terminology (kana, mora and beat, dakuten, sokuon, particle, furigana, okurigana) and first-use explanations agree; no
  duplicate explanation contradicts another. Long vowels are spelled kana by kana (ou, ei, koohii) in all six; macrons and
  signage spellings appear only in article 6, as a comparison. Particles は, へ, を are read wa, e, o everywhere; the sentence
  私は学生です is reused on purpose in articles 2 and 6.
- **wo, di, du.** The one demonstrated conflict: article 2 said the chart labels "follow the widely used Hepburn
  romanization" while the app labels を as `wo`, and article 6 says the app uses Hepburn except を `wo` and ぢ, づ `di`, `du`,
  older spellings. Article 2 now says the labels "mostly follow" Hepburn and calls `wo` "an older spelling"; the style sheet
  says the labels are Hepburn-based and never to call `wo`, `di` or `du` modern Hepburn spellings. Verified against the app's
  `KanaCatalog.kt` at kanji-cards-android `0f1ddcd3d932e485c597e5da98aca938e920aa5e` (Hepburn labels except を/ヲ `wo`,
  ぢ/ヂ `di` with `ji` accepted, づ/ヅ `du` with `zu` accepted; ん is `n`).
- Left as is: article 6's comparison of the 2025 Cabinet rules, Hepburn variants, Kunrei and Nihon-shiki, app labels and IME
  input, and its verified exceptions (を `wo`, ぢ/づ `di`/`du`, `ji`/`zu` accepted, ん is `n`, `nn` only for typing).

## Passport sentence (closure check)

Article 6, *Long vowels in romaji*: "Passport spellings usually do not show vowel length: a family name 大野（おおの）is ONO,
though the holder can ask for OONO or OHNO." It adopted the original comprehensibility reviewer's wording after that
article's last confirmation snapshot. Closure: the correctness reviewer checked it against the Kanagawa passport-centre pages
(Hepburn page: non-final long お and long う unmarked, 大野 ONO, 佐藤 SATO, a final long お written, 高遠 TAKATOO; non-Hepburn
page: OONO or OHNO on request) and found it accurate, with "usually" keeping the final-long-o exception; the original
comprehensibility reviewer found it clear, about written length rather than vanishing vowels, and reinforced by "The spoken
length is still there" and the kana-by-kana paragraph after it; the consistency reviewer confirmed the sentence is unchanged
from the base. The matching Sources shorthand now reads "vowel length usually unmarked (SATO, ONO, but a final long お is
written: TAKATOO)". Article 6 was not otherwise reopened.

## Independent review

Blind, read-only, from the git object database (no extra worktrees: disk was nearly full). Each reviewer got the same
snapshot, the request's scope quoted, the repository report contract, and one facet. Actual models come from the local
execution records: the launch label equals the recorded model for all three sessions; no discrepancy.

| Facet | Reviewer (actual model) | Verdicts: correctness / scoped coverage / comprehensibility |
| --- | --- | --- |
| Correctness, label wording, passport, backlink accuracy | Gemini 4 Neon (`gemini-4-neon`) | CLEAN / CLEAN / not examined |
| Consistency, navigation, manifest, quiz safety, parser rendering | Claude Opus 5.5 (`claude-opus-5.5`) | CLEAN / CLEAN / NEEDS FIX (1 minor) |
| Comprehensibility, scoped coverage, backlinks in context, passport | GPT-6.2 Sol (`gpt-6.2-sol`) | NEEDS FIX (same 1 minor) / CLEAN / NEEDS FIX |

| Finding (source) | Resolution |
| --- | --- |
| Nouns lesson link said article 2 explains "where the same kana keep their usual sounds", which can suggest を has an ordinary non-particle reading (GPT, minor) | **Resolved**: "gives examples of all three readings and shows how は and へ sound in ordinary words" |
| Article 2 promised `wo` is an older spelling "explained below", but nothing below explains it (Claude, minor) | **Resolved**: "explained below" removed; the next sentence already points to article 6 |
| README overstated that every article links to the next and back (GPT, Claude, optional) | **Resolved**: articles 2 to 5 link forward and back; the last links back and points to Kana practice |
| Source note "long vowels dropped" next to the corrected passport sentence (Gemini, GPT, optional) | **Resolved**: now "vowel length usually unmarked (SATO, ONO, but a final long お is written: TAKATOO)" |
| Style sheet "the Hepburn spellings" was absolute (Claude, optional) | **Resolved**: "modern Hepburn spellings" |
| Article 6's Hepburn bullet reads looser than "mostly" (Gemini, GPT, optional) | **Optional, not adopted**: its own particles section and Next state the exceptions, nothing contradicts, and the article had closed |
| Article 4 uses di and du as sounds of ディ and ドゥ while the labels di and du name ぢ and づ (Claude, optional) | **Optional, not adopted**: article 3 already says the labels do not mean "dee" or "doo"; a note would duplicate it |
| `仮名` could point to the overview (GPT, optional) | **Optional, not adopted**: neighbouring script cards already route learners |
| This record first said the overview has no inbound link, although the README links to it (GPT confirmation, minor, record only) | **Resolved**: the Backlinks section now says no other article or card links to it, the README does, and the app entry owns the in-app route |
| Device-gate step 2 said "every link" (GPT confirmation, optional) | **Resolved**: now "each series-navigation link", naming the forward links of articles 2 to 5 and the overview returns of articles 2 to 6 |

Verified without findings: the changed-file list is exactly the 18 snapshot-1 pages; every new link resolves and uses the
target's exact title; no fragments, code-block links or parentheses in targets; the app parser at `0f1ddcd` reads the
overview list as an ordered list 1 to 6 with working links and joins wrapped lines intact; the manifest differs only in
`contentVersion` and the changed files' hashes, each equal to the SHA-256 of the LF-normalised file; backlink sentences sit
outside every structured field the quiz uses.

Limits: the app parser was read, not run on a device. The 2025 Cabinet notice PDFs were cross-checked through the source
records rather than re-parsed.

### Confirmation of the fixes

The same three reviewers read snapshot 2 as a diff from snapshot 1 (same blind, read-only method), limited to the changed
passages and the record. Their execution records again match the launch labels.

| Reviewer | Result |
| --- | --- |
| Gemini 4 Neon | correctness CLEAN, scoped coverage CLEAN, no findings; confirmed the Kanagawa source note, "an older spelling", "modern Hepburn spellings" (modified Hepburn and the 2025 Cabinet table write ヲ `o`, ヂ `ji`, ヅ `zu`), the nouns-lesson sentence, the README wording and this record's consistency, passport and review sections |
| Claude Opus 5.5 | all facets CLEAN, no findings; its finding resolved; re-verified the manifest at snapshot 2 (only `contentVersion` and the 15 content hashes differ; each equals the LF-normalised SHA-256; `contentVersion` recomputes to `7d8253acfd99cbab`; the six "After" hashes below match) and the record's revisions, page table, sequence, backlinks and consistency check |
| GPT-6.2 Sol | scoped coverage CLEAN, comprehensibility CLEAN; its finding resolved; one new record-only correctness note (the overview inbound-link sentence) and one optional wording for gate step 2, both applied above |

Edits to this record after snapshot 2 (the snapshot id, this section, the Backlinks and gate-step wording GPT-6.2 Sol asked
for, and the front-matter sentence under *What changed*) touch no learner content and were not sent for another pass. No
actionable defect or consequential unresolved claim remains in scope.

## Delivered article hashes

SHA-256 of each file with CRLF normalised to LF, as in `manifest.json`, at the integration commit `3918041`. These supersede
the hashes in the older source records. The "before" column is the base. The overview's hash after the later `app_entry`
marker is under *App entry marker* below; the marker touched no other article.

| Article | Before | After |
| --- | --- | --- |
| `japanese-writing-system-overview` | `d051b2065b1a` | `ce7cfaaf3764ca45b1d3bebce435255af2508e30504796652cf5a82552de4840` |
| `kana-sounds-and-mora` | `111c703b6c2b` | `8774e9d55f6d9984a3377e132096e49516f320b09a017114f244d7779cbd39e5` |
| `dakuten-handakuten-and-small-kana` | `9d23668e6786` | `2a8a1fd6ef73a36ec3698d1537658bb6eefe834f9728e790294a68a16da3c203` |
| `katakana-for-loanwords` | `274472172205` | `18ae27b1e9f918c0f9eca5eb0b022e5d8b28678421ee9b2ee2604e00dc007c5d` |
| `kanji-furigana-and-okurigana` | `f34a594ed50d` | `4061c8d1f279a4020d3b227194cc030410d1557a52aa50c8873dc26837c0c7de` |
| `romaji-and-japanese-input` | `2875ff5d00e5` | `21a5064e9a2abbcb6087f6ea0c487c3528965b316fca784e200b6eb3c498b8a0` |

Articles 2 and 3 have changed since that commit, so their current hashes (in `manifest.json`) differ from the *After* column:
the kana-note batches added links to their notes, three in each article in `10e306e41` (six sound and reading notes) and two
more in article 2 in `aeaafbad2` (eleven shape notes). The table stays the integration snapshot.

## App entry marker

A follow-up on its own feature branch, for contract B of
[kanji-cards-android#194](https://github.com/stop-cran/kanji-cards-android/issues/194): the app opens the series through an
`app_entry` marker that content declares, and hides the entry when the marker is absent.

- **Content:** the overview gained four lines at the top (`---`, `app_entry: writing-system`, `---` and a blank line). Its
  heading, body and links are unchanged and it has no `title` key, so every app revision since article parsing was
  introduced (`a7134df`) still titles it by its heading (`ContentParser.parseArticle` has not changed since). Its hash is
  now `78b96c60778f273026a927d5e6abc6160dc9a158141d1c376169899a27144a93`; the other five articles are untouched.
- **Contract and tools:** [content-format.md](../content-format.md#article-app-entries) defines the marker;
  `tools/validate_app_entries.py` and `tools/validate.py` enforce it and `tools/test_validate.py` covers it. There is no new
  manifest section or schema and no fixed slug, no marker stays valid for older content and forks, and the kana-note rules
  still allow only `title` and `kana`.
- **With the kana pilot:** the branch also merges main at `3be75931523c3e62bef4453ab4e756b8294b34ea`, which holds the six
  reviewed pilot notes of [#81](https://github.com/stop-cran/learning-japanese/issues/81), so one tree carries the series,
  the marker and the notes. Only `manifest.json` conflicted and it was regenerated: against main only the overview's hash
  and `contentVersion` differ, and the six notes, their sources and their manifest hashes are byte for byte main's. All six
  still pass the kana-note rules and none declares the marker. On that merge the full unit suite (539 tests),
  `validate.py`, `check_content_budget.py`, `grammar_vocabulary.py check`, `build_manifest.py` (no change) and
  `content_packages.py check` passed. Rounds 1 to 3 below read earlier commits, before the pilot was on main; round 4 read
  this merge.
- **Runtime semantics** were read from the app branch's uncommitted reader on 2026-12-11 and confirmed by its author: a
  claim is one unindented, unquoted `app_entry` key with a `[a-z0-9-]+` value, an unknown well-formed role is ignored, and
  the first slug in string order wins. Authoring is stricter only where the app accepts or stays silent: it rejects an
  unsupported role, a marker on a kana note and a missing closing `---`, which the app accepts, ignores or shows as body
  text. The app work and its tests belong to #194.
- **Independent review** by GPT-6.2 Sol (`gpt-6.2-sol`), read-only on committed objects, in rounds that the same reviewer
  reconciled. Round 1 read the merge `87d5b252e564586af8d77bae2236d5bfa0f7eb82` (net diff against main
  `a7701e71692e257097d2fee91dd51a2ef97a19a3`: 9 files): validator, tests, manifest, contract text and this record. It ran
  the committed tests and its own adversarial inputs and found the overview body byte-unchanged under the four added lines
  and the hash above equal to the manifest. Verdicts: correctness, scoped coverage and comprehensibility each NEEDS FIX,
  for four minor findings and no major one:
  1. *Missing closing `---`:* the guard missed a marker that follows a non-ASCII key and a marker whose own key is escaped
     (`"app\u005fentry"`), and a YAML error in a header that does have a closing `---` was also reported as a missing one.
  2. *Escaped key on a kanji card* was not diagnosed.
  3. *Nested path:* no test ran the claimant check through `validate.main()`, and a marked file under
     `articles/<subfolder>/` is not diagnosed.
  4. *Compatibility wording* said "since the first commit", but article parsing arrived in `a7134df`, three commits later.

  Round 2 read the fixes at `8584cb62d1dbaf3cf4233a07a02cc25348c72468` (correctness NEEDS FIX, scoped coverage CLEAN,
  comprehensibility NEEDS FIX). It resolved 2 and 4, resolved the wiring half of 3 and withdrew its nested-path half
  (neither the tools nor the app treat a nested file as content, and *Where* now says so), and found 1 only partly
  resolved: decoding each header line as YAML let a bad value (`title: 2026-99-99`) or a tab after the colon hide a marker
  line, and flagged a standalone `{app_entry: ...}` illustration. Its comprehensibility finding was this record's wording
  of 1 and 3. The next commit matched only the key of a header-shaped line (a bare identifier in any script, or a quoted
  key with escapes) and never decoded the value.

  Round 3 read that commit, `84fa8b6e18f700eb32bd49d2b087fea6f1043f38` (correctness NEEDS FIX, scoped coverage CLEAN,
  comprehensibility NEEDS FIX; nothing above minor). It resolved both regressions and found no exception or slow input
  in a 5,000-string fuzz and in quote-heavy lines of up to a million characters. It found that a marker with unbalanced
  quotes and no closing `---` (`"app_entry': writing-system`), which round 1 reported, was no longer reported, and that
  this record said every added test fails on the code it fixes, whereas the fenced illustration and the quoted-title
  neighbour are passing controls. The last commit restores a literal match of the marker line for that input and
  rewords the claim: the reproduced regressions fail on the previous implementation, the wiring test fails when `main()`
  does not call `check_app_entries`, and the controls pass throughout. The author ran that commit and the three
  reviewed ones on twenty inputs from the three rounds and their controls.

  Round 4 confirmed that commit with the same reviewer, narrowly, at
  `79f1e44dcf3700ce862c0b90f53a0c3910e86deb` (correctness, scoped coverage and comprehensibility CLEAN; no finding). Both
  round-3 findings are resolved: an unbalanced-quote marker and an unpaired opening quote each give the missing-closing-line
  error again (as at `87d5b252e`, which the two commits between had lost), a differently spelled key stays unclaimed, and the
  flow-mapping, fenced, blockquoted, prose, bad-date, tab and non-ASCII or quoted-neighbour controls behave as in round 3.
  This record's wording of the tests is accurate. From git objects it also confirmed the merge claims above: the parents
  are `25eb76427c8464db5b095aae7196df8709fa04b9` and main `3be75931523c3e62bef4453ab4e756b8294b34ea`, the net diff
  against main is the nine files, the six notes, both `docs/kana-notes*.md` files, `README.md` and `kanji/食.md` are byte
  for byte main's, only the overview hash and `contentVersion` change in the manifest, and no pilot note carries the
  marker. It reran only the seven `app_entry` tests (OK), not the recorded gates, and ran no Android or native check.
- **Native check:** the whole gate below was pending when the marker was published; the dated results are under *Native
  evidence* below. The marker makes the entry possible and proves nothing about the app by itself.

## Remaining native-device gate

Content is complete. The seven steps below are the original acceptance checklist, unchanged. A parser run or a browser proves
none of them. See *Native evidence* below for the dated observations and the remaining part of step 7.

1. Reach the overview through the app entry point that #194 adds, and check how the six articles are listed.
2. Follow each series-navigation link on a device: overview list items 2 to 6, the forward links of articles 2 to 5, the
   overview returns of articles 2 to 6, and article 6's closing text (the Kana section is named, not linked).
3. System Back after each hop returns to the previous screen in order; Back from a backlink target returns to the card or
   lesson at the same place.
4. From each of the seven word cards and two lessons above, the new link opens the named article.
5. The overview's numbered list shows 1 to 6 with the first item bold and unlinked, at about 360 dp wide and at font scale
   1.3 or more, without clipped or overlapping lines.
6. The two kana charts in article 2 scroll sideways, and the tables in articles 2 and 6 fit or scroll at 360 dp.
7. TalkBack reads the links by their full titles and the numbered list as a list.

## Native evidence

### 2026-12-11: entry and navigation

From the public records of the app work, [kanji-cards-android#194](https://github.com/stop-cran/kanji-cards-android/issues/194)
and its pull request [kanji-cards-android#197](https://github.com/stop-cran/kanji-cards-android/pull/197); this section adds
no coverage of its own. It is emulator evidence only (AVD `W194_Pixel_7`, API 35): the records name no physical phone and no
API 29 device, no APK was delivered, and TalkBack speech was read from logs, not heard. It does not say that the pull request
has landed or that its checks are green; the issue and the pull request carry that.

Against the checklist above: steps 1 to 6 were reported passed on the earlier, pre-rebase APK tree `dad7b6b3`, and later
builds re-observed the entry and Back from it. At that time the owner deferred the list portion of step 7 to
[kanji-cards-android#199](https://github.com/stop-cran/kanji-cards-android/issues/199).

- **APK tree `dad7b6b3` on content `a5cd8b08d53813cf0a7ffaf0833f6d9c334fb06e`** (the head commit of
  [#83](https://github.com/stop-cran/learning-japanese/pull/83), which `main` was fast-forwarded to when the marker was
  published; a pre-final-integration check,
  [#82 comment](https://github.com/stop-cran/learning-japanese/issues/82#issuecomment-7622976275)). The report lists steps 1 to
  6 as passed: the entry opens the overview, series links and backlinks, Back order, 360 dp at font scale 1.3, horizontally
  scrollable tables. Offline entry and Back, and entry visibility through English, Russian and English again, were also
  exercised. It does not establish acceptance of the final combined APK. Step 7: TalkBack speaks the entry buttons and opens
  the overview, but double-tap cannot open links in list items (the Links menu works) and the swipe order in lists is
  inconsistent.
- **`82b7b20d`** (tree `9cd19bfb`; debug APK SHA-256 `1066E4A7FE0993A4881694DC4000F23ED89C9B3AFE69FD627B299958CBC38E29`) on
  content `b3024d7ec3f3d5b2a1b3d9cb1ef75f6383d67131`
  ([#194 comment](https://github.com/stop-cran/kanji-cards-android/issues/194#issuecomment-7628328893), last edited
  2026-12-11T17:21:34Z and read as edited). That content is main's `8395a5ac` plus two verified commits (`e5c734c8` and the
  merge `b3024d7e` of [#84](https://github.com/stop-cran/learning-japanese/pull/84)) that change only
  `articles/ki-expressions-attention-and-feelings.md` and `manifest.json`: the kana notes, the series articles and the entry
  marker are identical to `8395a5ac`, the whole trees are not. Fresh on this build:
  - The Home Starting-guide button and the Kana-page button each open "Four ways to write Japanese", and Back returns to Home
    or Kana with the entry at identical bounds. The database holds one entry row: `stop-cran/learning-japanese`,
    `writing-system`, `japanese-writing-system-overview`.
  - The five links that article 2 gained from the kana notes (see *Delivered article hashes*) each opened their note, and
    Back restored identical paragraph bounds.
  - All 23 kana notes rendered, with one link and route return per note, not every link in every note; each opened link
    reached the expected article or word card.
  - Controls, which are main builds and not the owner's installed APK (that one is unidentified): the old reader `0f1ddcd3`
    imported `b3024d7e` and showed Home and Kana with no error banner, no entry and no notes; an upgrade from `9420e4c2`,
    run offline, showed the "Couldn't update content..." banner with the entry hidden, and the online relaunch indexed
    `b3024d7e` and showed the entry.
  - Scroll restoration did not hold: Back from a source-linked note to the Kana Study screen or to wrong-answer feedback
    came back at the top of a scrolled page, with link and route return intact. All six scrolled returns did so (five
    feedback, one Study), as did one more in a bounded recheck on ん, while 17 unscrolled returns restored identical sampled
    bounds. The earlier scrolled Back that had worked (the same APK tree `dad7b6b3`, synced to another content revision,
    `be813ba0`, a later `main` commit than `a5cd8b08d`) went from article 2 to a note and back, document to document, so it
    does not show Study restoration.
- **Carried forward from `dad7b6b3` to `82b7b20d`, not rerun:** absent and present marker fixtures, offline open, the
  no-recording check on entry and article navigation, English, Russian and English again, an earlier upgrade case and the
  TalkBack pass.
- **`30407038c75361194c3e7d95b75778f4ef84fde3`**, the owner-approved fix on top of `82b7b20d` (debug APK SHA-256
  `2d899a9d037a33a6cb68a94d739845429ae70681f5c179f8e8ad7e7e7580ae6c`; API 35, airplane mode, the same accepted content
  `b3024d7e`; [#194 comment](https://github.com/stop-cran/kanji-cards-android/issues/194#issuecomment-7629551447)). The Kana
  page now waits for the note lookup to resolve before it measures its scroll range, so a short loading frame can no longer
  clamp a saved offset to zero. Fresh, each with the same anchor before opening and after one Back: the Home Starting-guide
  and Kana-page entries; an expanded ん feedback scrolled to "More about beats…", opening "Hiragana and katakana: sounds and
  rhythm"; the カ first-study screen at 360 dp and font scale 1.3 scrolled to ニ in テニス, opening "テニス — tennis", where the
  next Back restored the top and a further Back left for Katakana. These are navigation reproductions on a disposable
  database copy with test-only seeding, not intake evidence. A test that holds the note lookup open
  (`KanaNoteReturnTest#delayedNoteRestoresStudyAndExpandedFeedbackAfterDocumentBack`) passed 1/1 and the adjacent
  `KanaIntroductionFlowTest` 8/8; the first runner launch ended in an Android startup ANR before any test status, which the
  passing rerun after dex precompilation does not erase. The 23 notes were not retested on this build.

Limits: the records do not report rerunning the series links, backlinks, the overview list at 360 dp or the tables after
`dad7b6b3`; they rest on that observation. For `30407038c` they report only the four navigation reproductions and the two
tests above. Article 3's three links to kana notes (`10e306e41`) are not among the links the records report exercising.

### 2026-12-12: list fix landed; step 7 remains PARTIAL

The list fix in
[stop-cran/kanji-cards-android#201](https://github.com/stop-cran/kanji-cards-android/pull/201) landed at
`2919dd402cf61c8c5639754a998b5493dfc6a4a2`, closing
[stop-cran/kanji-cards-android#199](https://github.com/stop-cran/kanji-cards-android/issues/199#issuecomment-7651501303).
On the API 35 emulator, the tested debug APK (tree `557738c2`, same app code as the merged head) used the offline
content cache at `c444fdca62d86e4cb1d6ce25cc7a0155ee7f7bc3`. In the [overview walkthrough](https://github.com/stop-cran/kanji-cards-android/issues/199#issuecomment-7649895511),
the sampled rows were one TalkBack stop each. Double-tapping numbered item 4 opened "Katakana for loanwords"; in the
unordered list, Actions on the Kanji row opened 朝 and 書く separately. Speech was read from logs, not heard, and no
physical phone was tested. Ordered-list item 1 was spoken once without its number during forward auto-scroll.
Both pre-fix and fixed builds skipped some blocks going forward and all four sampled
standalone linked paragraphs in reverse. Whole-article traversal remains open in
[stop-cran/kanji-cards-android#200](https://github.com/stop-cran/kanji-cards-android/issues/200); neither that traversal
nor full-title speech for every link is established by the list checks.
