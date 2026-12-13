# N1 kanji expansion

## Frozen scope

[Issue #60](https://github.com/stop-cran/learning-japanese/issues/60) authorizes the
kanji-only expansion: **1,228 additions**, necessary supporting word articles and
the specified review, native-acceptance and publication gates. It does not
authorize the separate N1 vocabulary, grammar or listening projects.

The [source snapshot](n1-source-snapshot.json) pins the actual implementation
downloads, including JMdict created **2026-11-02** and Unicode **17.0.0**.
The [raw community response](n1-sources/community-list-20261102.json) contains
1,232 distinct characters. Preserve existing 士・奇・怪・訳 and the separately
documented 妖 exception. Expected final counts remain 2,213 kanji / 1,233
N1-labelled cards, absent explicitly reconciled intervening changes.

### Intervening N3/N2 study placements

The [2026-11-06 N3/N2 supplement](n3-n2-supplement-sources.json) deliberately
places frozen N1-source members **保・案・派・第・策・結** at N2, following the
identified secondary source while retaining the conflicting N1 evidence.
Reuse these stable cards as earlier-level knowledge; do not create duplicates
or silently move them back to N1 to satisfy a batch audit.

These are intervening source-membership dispositions, **not six accepted
issue-60 batches**. The freeze, `statusAtFreeze`, historical remaining-work
counters and publication/native receipts stay historical. The current N1
batch auditor requires N1 labels for its active batch; these six must not be
fed through that path as new N1 drafts. Future queue and whole-set
reconciliation must account explicitly for their earlier placement and any
still-required acceptance evidence.

Absent other intervening changes, completing the frozen membership plus this
supplement would yield **2,218 kanji / 1,227 N1-labelled cards**: five genuinely
additional nonmembers, and six existing source members studied earlier.
This conditional projection replaces neither the immutable freeze's nominal
counts nor actual accepted/publication totals.

The immutable [baseline inventory](n1-sources/baseline-inventory.json) records
all 985 kanji, 4,942 word articles and 985 stroke files at
`57dcc2aaedd8d6b0f141d5b4c3cb9c13f6f797b2`, including full card metadata,
Git blob identities and SHA-256 hashes of repository bytes. Its complete
baseline manifest also pins other runtime content. Existing bodies remain
available at that Git commit; inventory hashes are not a linguistic review.

The [source index](n1-sources/source-index.json) preserves source order, full
on/kun metadata order, radical mappings, stroke-count annotations and canonical
KanjiVG SVG blob identities. All 1,228 additions are **pending** at this freeze.
The index's `statusAtFreeze` and `assignedBatchAtFreeze` are historical, not
mutable completion counters. Later batch source/review records must distinguish
pending, drafted and review-closed states and record published SHAs separately.
No card is review-closed or published by this preparation checkpoint.

[Selected KANJIDIC2 records](n1-sources/kanjidic2-selected.xml) retain the complete
parsed character records for every source member plus 妖, including fields not
transported into teaching metadata. XML is reserialized, not a byte-identical
slice of the original compressed dictionary. The snapshot pins both original
compressed and decompressed hashes. Raw dictionary downloads remain outside
runtime content and outside Git; selected complete applicable JMdict families
will be retained in each batch before lexical authoring.

## Stop after B240 (2026-12-13)

At the owner's request, N1 authoring stopped once B240 was published (content `793e507a`, receipt `d40365ae`,
checkpoint `3b14e83e`). 1,203 of the 1,228 frozen additions have cards: 1,197 N1 and the six N2 placements. The other
25 are KANJIDIC2 grade-9 rows, each held by a ledger record until the owner decides how it may move
([#94](https://github.com/stop-cran/learning-japanese/issues/94)). The final whole-set reconciliation is
[#95](https://github.com/stop-cran/learning-japanese/issues/95), and the preserved maintenance proposals are
[#96](https://github.com/stop-cran/learning-japanese/issues/96). The
[2026-12-13 hand-off](n1-handoffs/2026-12-13/README.md) lists those rows, the open items and the preserved unaccepted
proposals, and gives the steps for another PC. Its non-Git inputs are assets of the
[`n1-handoff-inputs-20261213`](https://github.com/stop-cran/learning-japanese/releases/tag/n1-handoff-inputs-20261213)
prerelease.

## Continuation after the 2026-11-17 PC move

B134 紫 was merged with main and published at `2cdae679`; delivery was
**272/1,228** at the move, with **956 remaining**. Later batch sections give
the current figure. Work continues on another PC with the following
disclosed choices:

- The frozen implementation JMdict bytes are not available there. Batches
  from B135 cite the explicit [continuation pin](n1-sources/continuation-inputs.json)
  (JMdict created 2026-11-17). `tools/extract_n1_jmdict.py --pin continuation`
  checks it. The frozen snapshot record is unchanged. KANJIDIC2 card metadata
  and the KanjiVG revision stay frozen.
- Batches follow the lean B111 shape: up to 15 absent frozen members whose
  readings are already used by existing word articles. Those articles gain
  links to the new cards; no new word articles are added.
- Each frozen candidate gets an independent Claude review, then an
  independent GPT review, run one after the other. Fixes are confirmed by the
  same reviewers where possible; otherwise a fresh replacement confirms, and
  that is disclosed. Confirmations also run one after the other: in B137 to
  B141 the two confirmations of a round ran at the same time, which departs
  from the contract's one-active-reviewer rule; B141's closure record
  discloses it, and from B142 on they are serial.
- The B134-era session-binding, admission and token-forecast records are not
  continued. Each batch keeps one progress file in `n1-sources/` and one
  review record in `n1-reviews/`; `tools/n1_record_publication.py` writes
  the publication receipt. Screenshots, raw session transcripts and
  archives are not committed; the [retention note](n1-reviews/README.md)
  describes those removed from batches 17–110.
- Android JVM tests stay **not run** until a JDK is available. No native,
  device or phone acceptance is claimed.
- `bf9aa740`, `2cdae679` and `c5cdc604`, and batch 136's closure
  `1e91700e` and receipt `c79aa930`, are signed with key
  `AD3E63ADB89CAE86`, which GitHub does not associate with the account, so
  they show as Unverified there. The other commits from `afed6694` on use
  the registered key `9D94B9D311BD26A7`. History is not rewritten.

From B136, these are standing steps before a batch is frozen, adopted from
the B135 review:

- Collect every reading attested for each new kanji beyond its KANJIDIC2
  metadata: the readings Kanjipedia marks as outside the official table (外),
  Daijisen headwords marked ▽ for the kanji, and single-kanji JMdict entries,
  including okurigana variants. Pass them to the reading-exposure audit with
  `--extra`, and read its one-holder summary line as well as the hit counts.
- Where an attested reading could be drawn as a wrong answer, choose three
  curated distractors that fill every slot of the question: each of them
  offers only readings that are not the card's own, and their readings differ,
  so the random fallback never runs. Prefer providers whose readings have the
  prompt's shape (verb-like kun readings for a verb). Shape look-alikes that
  are unsafe as providers stay in Notes.
- Card text states facts about the chosen cards and sources, never what the
  quiz will or will not offer, since that depends on other content.
- Long sense lists use the B135 弾 layout: a one-line introduction, one bullet
  per dictionary sense with one example and its kana, and the remaining
  examples in a final Notes bullet. A word is glossed where it first appears.
- Packet check logs carry no reviewer attributions, so a blind reviewer
  cannot tell who asked for a check.
- From B138, adopted from the B137 review: a card's Metadata line lists the
  JMdict entry of every word the card names, and the author's `meta_scan.py`
  (kept in the [B137 confirmation packet](n1-reviews/batch-137-closure/confirm-packet/gpt/evidence/meta_scan.py))
  checks this before freeze. It checks whole runs of Japanese script that
  contain a kanji; kana-only and single-kanji words are not checked. The 19
  gaps it finds in the 31 published cards of batches 134–136 are
  [recorded](n1-reviews/batch-137-closure/meta-scan-b134-b136.txt) and left
  for a later sweep.

From B156 the remaining rows follow the
[proposal on issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7058679348),
which replaces the lean B111 shape above: one supporting word article per kanji
(an existing one where it fits, otherwise a new one), Joyo rows first in
source-row order, up to ten kanji per batch. The proposal keeps the blind
review by Claude and then GPT, one after the other. When a batch adds new word
articles, the author also adds a Grok reviewer, because the repository's review
rule for new word cards and learner articles asks for three reviewers of
different model families; no reply to the proposal has been posted on issue 60
yet.

## Desktop App review routing (2026-12-03)

B190's local candidate was `c825cd88c7d78d6e56ef4ccf05e4580426278c5a`.
Standalone reviewer launches using `-p` could not obtain an interactive owner
response for the fresh packet. The CLI help identifies `-p` as non-interactive;
removing `--no-ask-user` did not change that. A subsequent visible terminal
launch using `-i` stopped before any read with
`Model "claude-sonnet-5.5" is not available.` These are separate observed
launch failures, not proof of a general product limitation or a content exclusion.

At the owner's request, a visible Desktop App child
(`d61538a1-24c6-4d5d-9e70-8d8d92c0f81f`) read the original file in place.
The first `view` call, `toolu_01VMFqpbSsrsvEbSENrn7KNK`, started at
`2026-12-03T07:05:48.400Z` and completed successfully at
`2026-12-03T07:05:49.076Z`. It returned only lines 1-5 of
`b190-postreview-packet-c825cd88c7d7/snapshot.json`, including the matching
candidate SHA. That probe was access evidence, not a review.

The child's subsequent packet-review turn read all eight files completely
and without truncation. The execution records, rather than the report's
initial line-count estimates, establish these returned extents:

| Packet file | Returned lines |
| --- | --- |
| `snapshot.json` | 1-15 |
| `article-hakushoku.md` | 1-36 |
| `actual-diff.txt` | 1-42 |
| `quiz-contract.txt` | 1-43 |
| `prompt-source-evidence.json` | 1-39 |
| `selector-proof-summary.json` | 1-49 |
| `checks.txt` | 1-34 |
| `inventory.json` | 1-31 |

Each response made at most one tool call. The requested model and the
actual response metadata both identify `claude-sonnet-5.5`; the probe's own
report had correctly left its model provenance unverified. No separate
dispatch-model record was used. No permission card was reported, so this
experiment confirms successful App-child access under the current settings,
not the behavior of an approval dialog. Packet and earlier report files
were not copied, moved or inlined to obtain access.

For subsequent owner-visible N1 reviews coordinated in the Desktop App,
prefer this normal child-session route over a standalone CLI subprocess.
Verify reads and model provenance for each run, stop on denial, and keep
the existing serial, blind-facet and reconciliation rules. A new App child
is a fresh replacement, not a resumed original reviewer. This routing
checkpoint does not itself close a linguistic finding or approve B190.

## Continuation source recovery (2026-12-01)

Historical snapshot: later batches superseded its counts and B171 status. Take the
current state from the newest `n1-sources/batch-N-progress.json` and its
`n1-reviews/batch-N-publication/` receipts on `main`.

The takeover rechecked `origin/main` at
`74cecafa6bfdbaa2320880f76466ab7292a16001`: the frozen additions still have
728 cards (722 N1 and six retained N2), with 500 absent (305 Joyo and 195
name-use). No B171 teaching has been authored or published by this recovery.

The previous writer's documented full-dictionary and lean-cache directories
are absent on this host. A fresh EDRDG download is recorded separately in
[the dated continuation pin](n1-sources/continuation-20261201-inputs.json).
Use `tools/extract_n1_jmdict.py --pin continuation-20261201` for this source.
The original frozen pin, the 2026-11-17 continuation pin, historical batch
evidence, source membership, KANJIDIC2 metadata and KanjiVG revision are
unchanged; the extractor's default remains `frozen`.

All 81 preserved handoff inventory files match their recorded hashes and byte
counts. The eight saved B171 JMdict lookup files contain 420 records, including
repeated entries, for 141 distinct families. All saved lookup fields match
their projections from the fresh source. This is not a comparison of omitted
fields or the unavailable old full families, nor a linguistic review. Complete
current families were extracted and checked locally; inspect their full
spelling, reading and sense restrictions before using them in B171.

## Continuation state after B170 (2026-11-25)

Historical snapshot: its delivery counts and "Next" step describe 2026-11-25 only.
Its process rules still apply; take the current state from the newest
`n1-sources/batch-N-progress.json` and its `n1-reviews/batch-N-publication/`
receipts on `main`.

B170 (慈 慕 慨 慶 憂 憤 憾 懇 懲 遺) is the last published batch: content
`bb6d6682`, receipt `beca991c`. Delivery is **728/1,228**: 722 N1 cards plus
the six retained N2 cards 保 案 派 第 策 結, with **500 remaining** (305 Joyo
rows and 195 name-use rows). B171 is prepared but not drafted: its evidence,
card plan, membership file and ten stroke files exist, its content and render
scripts do not, and nothing is under review or running. Main has since gained
docs-only commits from other sessions, so fetch it and diff it against
`beca991c` before planning.

The [2026-11-25 handoff](n1-handoffs/2026-11-25/README.md) preserves what was
only on the writer PC: scratch tooling, the B171 draft files (kept off their
shipped paths), evidence and the resume steps. Where its README or this section
disagrees with the copied writer checkpoints, the README and this section win.

Where the records are: these notes have no per-batch section after B159. For
each batch N from 108 to 170 the ledger is `n1-sources/batch-N-progress.json`
and the reviews and receipt are `n1-reviews/batch-N-closure/` and
`batch-N-publication/`; B160 to B170 also keep `batch-N-membership.json`,
`batch-N-jmdict-selection.json` and `batch-N-jmdict.xml` in `n1-sources/`. The
narrative is in the issue 60 checkpoint comments. Do not infer publication from
a ledger alone: B106 and B107 keep `published: []`, yet 勅 and 勘 are cards on
main that the checkpoints
([B106](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6725961665),
[B107](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6740987966))
count as delivered. Use the publication receipt, the CI run of that exact
commit and the ZIP comparison.

Working rules (the owner's instructions where cited, otherwise the writers'
practice):

- One sequential writer authors and publishes N1 batches; no second session
  does so meanwhile.
- Blind reviews run one after the other: claude-sonnet-5.5, then gpt-6.2-sol,
  then grok-4.7, each with initial, follow-up and final stages in the same
  sessions (B168 to B170). Record the models that actually responded and the
  limits the reviewers state.
- A claim a card cannot verify is dropped and the teaching rethought, then the
  review is repeated. Two clashing cards are replaced by one card written from
  both, then reviewed again.
- New words carry no JLPT level. JMdict `news2` and `spec2` count as qualifying
  tags, recorded as owner decisions on issue 60 and applied since B160
  ([comment 7112026459](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459));
  name the tags in the ledger note, as B170 did for 慶弔.
- Quote dictionary text only as short cited clauses; never commit a full
  Digital Daijisen entry or a scraped page. Three writer checkpoints (155, 156
  and 157) were trimmed in the handoff for this reason.
- Batches and handoff docs reach `main` by signed, direct fast-forward pushes
  as `stop-cran`. The owner had asked in earlier sessions on this repository for
  pushes to the default branch as that account, and the writers' brief added
  signing and never rewriting pushed history; nothing in the repository
  enforces any of it. `b170_publish.py` pushes `HEAD:main`, then requires
  GitHub's `verified: true` and a successful CI run on that exact SHA. On
  2026-11-25 `main` had no branch protection or rulesets. Fetch first,
  fast-forward only, and never rewrite pushed history.
- **Budget — owner decision, 2026-12-01:** the
  [N1 instructions' Budget bullet](../.github/copilot-instructions.md#n1-kanji-batches)
  supersedes the old single-archive constraint. Indexed packages have hard
  [40 MiB per-package and 512 MiB / 100,000-entry set limits](content-packages.md#limits).
  Legacy ZIP aggregate guards only warn; the old 62/64 MiB retained thresholds
  are not a stop condition or an owner gate. Do not use `--strict-legacy` for N1.
  The former suggestion to seek an owner decision before crossing a legacy guard
  is withdrawn. Per-file limits, the 20 MiB task-media budget and export-ignore
  safety remain hard gates. Each publication needs exact-SHA CI, a successful
  `content_packages.py check`, a verified `publish-packages` release bound to that
  SHA's manifest, and its publication receipt. Keep the immutable ZIP name/hash
  integrity comparison and record any legacy warnings without blocking delivery.

  Historical B170 capacity figures: `f072122b` (2026-11-22) raised the retained
  guard from 56 to 62 MiB, then below the legacy Android 64 MiB cap.
  CI printed 57,070,495 retained bytes for
  `97282e43`, which leaves 7,941,217 bytes (about 7.57 MiB), and the real
  zipball (`zip-receipt.json`, 37,599,206 bytes) leaves 6,440,986 bytes (about
  6.14 MiB) under the 42 MiB compressed guard. B161 to B170 added 71,971
  retained bytes per batch on average (about 44 KB compressed), with peaks of
  130,105 (B169) and 92,984 (B170). The contemporary forecast for the next ~50
  batches was roughly 3.6 MB at the mean, 5.6 MB at the last two batches' mean or
  6.5 MB at B169's rate; the peak is an observation, not a bound, and the 195
  name-use rows may grow differently. Read headroom from CI or the receipt: a
  Windows run with `core.autocrlf=true` counts CRLF and printed 57,686,579
  retained bytes for the same tree (616,084 too many).

Pitfalls found in B167 to B170 and the B171 preparation (the handoff README has
the detail under "Integration rule" and "Pipeline pitfalls"):

- Main moves while a batch is under review. The integration merge commit must
  also set `baseCommit` in the membership file and the ledger and leave
  `selectionBase` at the old base. `tools/audit_n1_batch.py` requires the two
  `baseCommit` values to match and requires `source-index.json` and
  `baseline-word-candidates.json` to equal their versions at that commit, and
  `b170_publish.py` asserts `origin/main == baseCommit` before it closes, so
  redo the merge if main moves again. `b170_close.py` cannot close a re-rooted
  merge unchanged: it compares `origin/main` with `baseCommit`, which the merge
  commit has already moved, so it takes its no-merge branch and fails its `HEAD`
  assertion. For a merge close, replace its lines 14 to 22 with `b169_close.py`
  lines 14 and 15, keep the hand-written `integration` record and add
  `merged: true` and `upstream`, which `b170_publish.py` line 32 reads (the
  handoff README's "Integration rule" has the detail; that change has not been
  run). Reviewed article and
  stroke blobs stay byte for byte (39, 39 and 36 in B167 to B169); an upstream
  edit to a card the batch also edited is combined by hand (B168 問). Everything
  on main since `beca991c` is docs-only.
- The batch scripts hard-code the worktree name, the base commit and paths, and
  `n1lib.py` defaults `N1_REPO` to a stale clone. Adapt a copy, set `N1_REPO`,
  and never rerun a script unchanged.
- No gate checks the ledger's `accounting` block. The render writes it, the
  close script sets two of its fields, and only `tools/n1_record_publication.py`
  advances the published figures, after the content is on main. Only the receipt
  step asserts any of it (the published and undelivered counts), so a stale
  figure surfaces after publication. The B170 scripts hard-code the figures; for
  B171 the render needs 728 published, 722 N1 additions, 500 undelivered and 490
  not started, `b171_close.py` needs 738, and the receipt step needs 738
  delivered and 490 undelivered.
- The review scripts build the reviewers' `rubric.txt` from
  `.github/copilot-instructions.md` in the draft snapshot: the text before
  `## Grammar exercises`, and the text from `## Independent review and
  reconciliation` to `## Worked example`. `### N1 kanji batches` sits in that
  second range and did not exist when B170 was drafted, so a draft rooted on a
  later main gives the reviewers text that B170's did not have. Cut the slice at
  that heading or disclose the difference, and do not rename those headings.
  `b170_panel.py` also needs PyYAML and hard-codes the 26-word comparison list
  and a snapshot sentence saying that no existing word article is reused as a
  support, which is false for B171 (戯 reuses `words/悪戯.md`).
- `meta_scan.py` counts JMdict ids only on the first `Metadata:` line, so ids on
  a wrapped continuation or a `Dictionary:` line look missing. B167 閉 and 凡
  and B168 縫 collapsed theirs into one line; 握 (wrapped) and 警 (`Dictionary:`
  only) still need it in B171. The `meta_scan` and `word_quiz` gates run
  `docs/n1-reviews/batch-137-closure/confirm-packet/gpt/evidence/meta_scan.py`
  and
  `docs/n1-reviews/batch-156-closure/packet/evidence/audits/word_quiz_audit.py`;
  `n1_gates.py` in the handoff runs every gate in one command.
- Cards and words are LF in the index but CRLF in a Windows checkout
  (`i/lf w/crlf` for 悪戯, 警, 握, 暴 and 産), while this notes file is CRLF in
  the index. Writer checkpoints 155 to 157 call 悪戯.md CRLF and 158 corrects
  them. Check `git ls-files --eol` and keep the committed blob's endings.
- Quiz exclusions name exact kanji IDs, apply to meaning choices, and exclude
  only the declared direct pair, whichever card declares it
  (`docs/content-format.md`).
- PowerShell mangles kanji passed as arguments: pipe a here-string to
  `python -X utf8 -`, set `PYTHONIOENCODING=utf-8` and redirect output to a file
  before reading it.

Other open items:

- The pinned `JMdict_e.gz` (`n1-sources/continuation-inputs.json`, sha256
  `42bd8fbc…`) lives only on the writer PC, in `jmdict\`; the pin record says
  raw dictionary bytes stay outside Git. On 2026-11-25 EDRDG's current file
  (`Last-Modified` 25 Nov 2026, 10,613,343 bytes) differed from the pin, and
  EDRDG offers no dated copies, so the pinned file is not available from EDRDG
  (third-party snapshots were not searched). The author made no backup, so only
  one copy is known; the owner should choose where one may go. Never substitute
  a newer file silently; add a new pin record
  as B135 did and disclose it. The Joyo table PDF (rebuild its page text with
  pdfplumber) and the KanjiVG stroke inputs can be fetched again.
- Android's `RareHan.kt` routes 25 code points used in the cards to bundled
  fonts, and 13 of them are missing from those fonts and from `RareHanTest`'s
  `covered` set (`U+2E8C U+2E95 U+2EA4 U+2ECC U+2ECF U+2ED6 U+3404 U+342E U+4343
  U+2008A U+21C2A U+2298F U+27607`). Twenty-two earlier cards are affected
  ([comment 7138231670](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7138231670));
  B169 and B170 added none. It is a static cmap check, not a device
  observation. It does not block content publication (content CI runs no
  Android tests), but it blocks whole-set acceptance. Android's CI clones this
  repository's `main` at run time, and `RareHanTest` failed in all nine observed
  Android `main` runs (2026-11-15 to 2026-11-21). Android's log does not name
  the content commit it cloned, so the content behind each run is a candidate
  inferred from the checkout's file count and the content push times; the first
  red run's candidate held two uncovered code points (U+2EA4 in 援, U+2ECF in
  廊). See
  [kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147),
  which lists the options; extending the font subset or revising the 22 cards is
  an open owner decision. A dry run with the font tooling found a HanaMin 8.030
  glyph for all 25 code points (about 3 KB more font data); it was not applied,
  and no local Android build or device test was run for it. New cards avoid
  U+2E80 to U+2FDF and U+3400 to U+4DBF, and check any other code point in
  `RareHan.isRare`'s ranges (U+F900 to U+FAFF, U+20000 to U+2FFFF) first:
  `RareHanTest` fails on a rare code point missing from its `covered` set.
- Eleven name-use rows are blocked: 崚 彪 晟 燿 舜 赳 have no usable pinned
  spelling, and 侑 嵯 怜 滉 瑚 need out-of-scope constituents. Recheck each at
  its turn and never fabricate support.
- Limits stand: dictionary, Kanjipedia, standard-table and KanjiVG checks are
  author records, quiz checks are static simulations, and no native-speaker,
  Android, device or whole-set acceptance is claimed.

Next: write `b171_content.py` and `b171_render.py` from the B170 copies, render,
run the gates, make the signed draft commit, review, merge current `main`,
close and publish (target 738 delivered, 490 remaining), then reselect B172 on
the B171 receipt.

## Bounded reused-card quiz safeguards

B175's reverse reading check reproduced 曹 supplying そう as a wrong option for
existing 候 and 姓 in a Starter session borrowing both cards. Their original
look-alikes were absent or unusable there. Replacing those look-alikes with
three available, distinct usable choices addresses the collision without
changing source readings, practice targets, identity or earlier study level.

For a legacy batch ledger, `reusedDistractorChanges` explicitly records such a
change by exact existing `kanji/<character>.md` path, with `before` and `after`
lists and an evidence-grounded `reason`. The full textual replacements must
also appear in `changedReusedPassages`. The auditor requires an exact old list,
three distinct existing replacement cards, four distinct displayed titles,
and unchanged remaining metadata apart from separately recorded additive
meaning exclusions. An unrecorded distractor edit still fails. This is a
bounded mechanical safeguard, not evidence that the new choices are
linguistically correct; source review and actual-pool before/after checks
remain in the [batch record](n1-sources/batch-175-progress.json).

B203's native Type check rejects the taught formal spelling 伍 for the existing
五 word. Its correction requests the ordinary numeral in a Type-only cue, rather
than changing the grader or the word's identity. A reused word's exact
`changedReusedPassages` row can record one `typingHintChange` object with
`before` (`null` when absent), `after` and an evidence-grounded `reason`.
The auditor binds the old and new plain field declarations, applies the same
1–32-code-point value check as the content validator, and rejects duplicate
decisions, non-word cues and unrelated metadata edits. This is not a generic
metadata exemption or proof that a cue is pedagogically sufficient; the
[B203 record](n1-sources/batch-203-progress.json) retains the native
before/after evidence and review disposition.

Without a separate decision, the raw declarations must still match: `5` and
`05` are different cues. Standalone front-matter delimiters bound the header,
and cue text is compared outside YAML so valid punctuation is not reinterpreted
as YAML syntax. The batch's regular metadata reader uses the same handling for
valid cues.

B209's meal clues overlap for new 惣菜 and retained おかず. The real Type probe
confirms that explicit alternatives change acceptance without changing either
word's identity. A reused word's `changedReusedPassages` row can record one
`typingAlternativesChange` with `before` (`null` when absent), `after` and an
evidence-grounded `reason`. The audit permits only appending distinct, non-self
word IDs, preserves the old list's order, and requires every target in the current
manifest. Exact passage records and all unrelated metadata checks still apply;
duplicate decisions, malformed declarations and removal of old alternatives fail.
Both raw lists must satisfy the validator's shared native-string syntax check
and agree with its Android-header projection. The projection alone is not the
reader's strict string-list parser: for example, `['1e3']` and `["A'B"]` are valid
quoted strings, but `[1e3]` and `[A'B]` are not valid unquoted string lists.
Shadowed declarations of that field and YAML-equivalent invalid rewrites fail
even without a separate decision. Commas inside quoted items remain outside the
repository's format subset, although the current native parser accepts them.
The content validator separately checks the complete front-matter contract.
This records an explicit, one-directional Type decision, not automatic reciprocity
or a finding that every use of the words is interchangeable. Pairwise source and
native evidence remain required before publication.

## Batch 159: published

Batch 159 adds the cards 厘 又 叔 叙 吉 后 吏 吟 呈 呉 (source rows 135, 137, 139,
140, 146, 147, 148, 150, 152 and 153, the first ten remaining Joyo rows after
B158). Nine of them get a new support article: 厘, 叔母, 叙情, 不吉, 太后, 官吏,
吟味, 贈呈 and 呉服. 又 links the existing kana-headed articles または (spelling
又は, ichi1/news1) and また (spelling 又) under point 2 of the issue #60 rule,
and the batch audit now accepts a kana-headed support article when its mapping
names a spelling that contains the kanji and appears in the article. Two
support words take the rule's untagged route, each with a row-specific
justification: 太后 (the tagged 皇后 and 皇太后 need 皇, which has no card) and
官吏 (no 吏 word carries news1, ichi1, spec1 or gai1; 官吏 has only
news2/spec2). The existing cards 不, 味, 太, 官, 情, 服, 母 and 贈 each gain one
link line, and または and また link the 又 card. The cards 及, 堅, 暇, 狭 and 節
replace a stale "no card" remark with a link to 又, 偏 or 即. The progress file is
[`n1-sources/batch-159-progress.json`](n1-sources/batch-159-progress.json).

The draft was frozen at `1a9bb910` on the B158 publication receipt `2787e43b`.
Claude, GPT and Grok reviewed it blind, one after the other, each covering all
four facets with its own emphasis. All three returned NEEDS FIX. Claude found
that 又's untagged support 又聞き was justified by "usually written in kana",
which is not one of the rule's exclusions, and that the reason for 叔's
untagged support 伯叔 put the 叔父 and 叔母 tags on the readings おじ and おば,
whereas JMdict puts them on the spellings. GPT raised the same two support
reasons, found no direct quiz exclusion between 吟味 and 試験 or between 吟 and
検, and asked for Digital Daijisen links on the new articles. Grok found six
comprehensibility points, among them 又's sense list, 太后 without a plain
explanation and the dated sense of 官吏. The fixes in `5c04be73` replace 又聞き
with the existing articles または and また, correct the 叔 reason, widen the 吟
and 吟味 exclusions, explain 太后, 呉服, 呈 and 厘, update the 官吏 example and
link Digital Daijisen for each new word.

The families then confirmed in rounds numbered per family. c1-claude and
c1-grok confirmed `5c04be73`; c1-gpt still wanted 験 excluded from 吟 and found
that the ledger still said no tagged 叔 candidate qualified. `4f8ebea7` added
the exclusion and recorded 伯叔 as an author's exception; c2-claude confirmed
it, but c2-gpt asked for the qualifying fallback or recorded owner acceptance
before publication. `54b00e0c` replaced 伯叔 with 叔母 (JMdict 1607100: the
spelling carries ichi1/news1, and its reading しゅくぼ, restricted to that
spelling, uses シュク), withdrew the exception and restored 伯.md. 叔父 しゅくふ
was not used because 精選版 日本国語大辞典 records the variant reading しゅくぶ,
which the reading quiz could generate as a look-alike wrong option. c3-claude
confirmed `54b00e0c`, and its optional note on 母's 叔母 line became
`f85ff382`. On `f85ff382` c3-gpt resolved the 叔 finding but returned NEEDS
FIX for a stale lint count in the ledger, corrected in `0ba7df63`, which c4-gpt
confirmed; its optional note on the reading-options summary became `bad899ea`.
On `bad899ea` c5-gpt, c2-grok and c4-claude all confirmed with no findings.

The author then ran a scan for sentences saying that a kanji has no card,
which the B157 and B158 publication checks had not run. It found five such
remarks that were no longer true: 及, 堅 and 暇 said that 又 has no card, 狭
said so of 偏 and 節 of 即, both carded in B158. `33c3b582` turned each into a
link to the card followed by its title, and the scan now runs in the author's
checks. c6-gpt, c3-grok and c5-claude confirmed `33c3b582` with no findings.

After the confirmations, `origin/main` had moved from the base to `f5caf53c`
through seven owner commits: the sourced origin of 集, mnemonics for the
illness radical on 疲, 病, 症, 痛, 療 and 癖, mnemonics for the bird component
on 唯, 椎, 護, 雄 and 鳴, and a new 空 mnemonic with examples. The signed merge
`3ecba19c` brought them in. A merge proof shows that main changed no batch file,
link target or quiz field; the one changed main line naming a batch kanji is
護's new mnemonic, which calls 又 a hand shape without linking it, and the
author recorded it as reviewed. So no integration review was needed. Because
main changed 13 cards after the base, the stock batch audit stops at the
merge; `integration/audit_at_merge.py` in the closure reruns it with main's
head as the runtime baseline, and it passes with the reviewed counts.

Several optional points were declined, and the declines were accepted: 吏員 or
能吏 instead of 官吏, 居 as a 呈 exclusion, 吟味's game-abbreviation sense,
keeping 験 and 確認 as exclusions, a note that the 叔母 examples read しゅくぼ
only to illustrate the article's reading, and "also しゅくふ" for 叔父 on
the 叔 card. c2-grok's three optional points (親戚 and 親類 as 叔母 exclusions, the はくぼ
gloss in a 叔母 example, and 叔.md's gloss of 叔母) were declined, and c3-grok
accepted the declines. The closure record also discloses the run-level
limits: GPT reports recovered from final messages, a condensed copy of
r1-gpt's report given to c1-gpt, overlapping calls, and reports that do not
name their model version. It also notes that 27 older cards mention 又 without
linking the new card, left as an optional follow-up. No Android JVM test,
Kotlin cross-check or phone check was run.

At the merge `3ecba19c`, validation, the 444 host tests, the manifest
rebuild, the budget, the vocabulary check, quiz safety, the reading-options
check and the stale-remark scan pass, and the batch audit passes with main's
runtime baseline. Lint reports 11 errors and 73 warnings (3 and 44 at the
reviewed `33c3b582`). The errors are metadata readings without a Readings
row: on the reused cards 太 and 情, older than the batch, and on 疲, 病, 痛, 空
and 鳴, which lint checks at the merge because main changed them, although
main added none of those readings. Of the warnings, 42 are on reused files and
29 on main's cards and the words they list; the other two are on the new 又
card, whose kana-headed examples または and また cannot declare 又 in their
`kanji:` front matter. The closure commit `f434a60c` adds only documents to
the merge `3ecba19c`; the other checks give the same results there. It
fast-forwards main and is the published commit: the
[CI run](https://github.com/stop-cran/learning-japanese/actions/runs/45189566076)
passed and the [publication receipt](n1-reviews/batch-159-publication/provenance.json)
records 9,842 verified runtime hashes in the served ZIP. Delivery is now
**618/1,228**, with **610 remaining**. The served ZIP retains 56,286,967 bytes,
71,958 more than at the B158 receipt, under the 62 MiB guard, leaving 8,724,745
bytes. Phone acceptance is still outstanding.

The full record, including the run table, every disposition and the limits, is
in
[`n1-reviews/batch-159-closure/README.md`](n1-reviews/batch-159-closure/README.md).

## Batch 158: published

Batch 158 adds the cards 偏 偽 傍 債 勲 匠 匿 升 即 却 (source rows 63, 67, 68, 72,
120, 123, 125, 126, 131 and 132, the first ten remaining Joyo rows after B157)
and one new support article for each: 偏見, 偽造, 傍観, 負債, 勲章, 師匠, 匿名, 升,
即座 and 返却. 升 ます is the only support word without a qualifying priority
tag: it carries only news2/spec2, no entry written with 升 carries news1, ichi1,
spec1 or gai1, and the ledger records why the alternatives 升 しょう, 一升, 一升瓶
and 升目 were not chosen. The existing cards 名, 師, 座, 章, 見, 観, 負, 返 and 造
each gain one link line, and the article 片寄る links the 偏 card. The progress
file is
[`n1-sources/batch-158-progress.json`](n1-sources/batch-158-progress.json).

The draft was frozen at `60d2cd5a` on the B157 closure correction `ad1694c1`.
Claude, GPT and Grok reviewed it blind, one after the other, each covering all
four facets with its own emphasis. All three returned NEEDS FIX. They converged
on the support word 升: its missing priority tag, a "box seat" sense in its
title that no exclusion guarded against seating words such as 席 and 腰掛け, a
grid-square sense that JMdict marks as usually written マス, and tag jargon in
the Notes. They also found titles that overlapped existing cards with no quiz
exclusion (偏見 and 意見, 偏 and 側), 偽's distractor 犬, whose JMdict sense 4 is
"counterfeit", and wording to fix on several cards and articles, such as 債権
against 債券 and "order" in 勲章. The fixes in `6605a8b0` keep 升 as the one
explicit exception, retitle the 升 article "measuring box", explain box
seating with 升席 and drop the grid-square sense, add the exclusions, replace
犬 with 耳, and add Notes lines for readings the sources give but the cards do
not show.

The families then confirmed in rounds numbered per family. c1-claude confirmed
`6605a8b0` with one minor finding: the 升 article still excluded 腰掛け "seat;
bench". `ccc046bb` kept that exclusion with a stated reason. c1-grok confirmed
`ccc046bb`, but c1-gpt found the 腰掛け exclusion and the 皮 exclusion on 匿
without a direct meaning overlap in the displayed titles, which the repository's
exclusion rule requires. `348c4f70` removed both and kept the sourced contrasts
in the card bodies. c2-gpt resolved those findings but returned UNVERIFIED,
because it could not reproduce the manifest, the signed Git objects or the
app's kanji-reading builder from its packet. `ef00345d` changed only one
sentence on the 升 article, and the c3-gpt packet added the signed commit
objects, the signing key, the manifest builder, the relevant Kotlin files of
the app at a fixed commit and a read-only checker. On `ef00345d` c3-gpt,
c4-claude and c3-grok all confirmed with no findings. c3-claude needed one
follow-up prompt to complete required reads; its verdict did not change.
`origin/main` did not move during the review, so no merge was needed.

Several optional points were declined, and the declines were accepted: 返却's
"How the kanji combine" line, 隠す and 隠れる as 匿名 exclusions, the repeated
distractor sentences, splitting a Synonyms paragraph, the "not in this card's
metadata" wording, the 傍系 summary, the 意見 exclusion and 偽's distractor set.
The closure record also discloses the run-level limits: reports recovered from
final messages, overlapping calls, and model self-identification that does not
match the session records. No Android JVM test, Kotlin cross-check or phone
check was run.

At `ef00345d`, validation, the 439 host tests, the manifest rebuild, the
budget, the batch audit and quiz safety pass. Lint reports 4 errors and 59
warnings, all on reused cards older than the batch: the errors are metadata
readings without a Readings row on 師, 観 and 負. The reading-options check
reports 2 full-pool fallback problems (傍 そう, 即 しょく) that the shipped pools
never reach, as at the freeze. The closure commit `cb89cdd4` adds only
documents to `ef00345d`; the same checks give the same results there. It
fast-forwards main and is the published commit: the
[CI run](https://github.com/stop-cran/learning-japanese/actions/runs/45100387117)
passed and the [publication receipt](n1-reviews/batch-158-publication/provenance.json)
records 9,813 verified runtime hashes in the served ZIP. Delivery is now
**608/1,228**, with **620 remaining**. The served ZIP retains 56,215,009 bytes,
71,290 more than at the B157 receipt, under the 62 MiB guard, leaving 8,796,703
bytes. Phone acceptance is still outstanding.

The full record, including the run table, every disposition and the limits, is
in
[`n1-reviews/batch-158-closure/README.md`](n1-reviews/batch-158-closure/README.md).

## Batch 157: published

Batch 157 adds the cards 佐 佳 併 侍 侮 侯 俊 俗 俵 倫 (source rows 38, 40, 41, 43, 46,
47, 50, 51, 55 and 60, the first ten remaining Joyo rows after B156) and one
new support article for each: 補佐, 佳作, 併用, 侍, 侮る, 諸侯, 俊足, 俗語, 俵 and 倫理. 諸侯 is
the only support word without a qualifying priority tag; no usable word using 侯
carries news1, ichi1, spec1 or gai1 (侯補 is only a search-only form of 候補), and
the ledger records why 諸侯 was chosen over 侯爵 and 王侯. The existing cards 作, 助,
理, 用, 補, 語, 諸 and 足 gain links or reading rows. The progress
file is
[`n1-sources/batch-157-progress.json`](n1-sources/batch-157-progress.json).

The draft was frozen at `a5c6a0ff` on the B156 receipt `e2c25363`. Claude, GPT
and Grok reviewed it blind, one after the other, each covering all four facets
with its own emphasis. All three returned NEEDS FIX, and they largely agreed:
the new titles overlapped existing cards that no quiz exclusion guarded (侍 and
武士, 侮る and 見下ろす, 補佐 and 助手, 佳作 and 名作, and many kanji pairs), 侮る was taught as
"underestimate", 倫 lacked 不倫, and 併 lacked 合併. The fixes add exclusions to all
ten new kanji cards and to every new article except 諸侯, retitle 倫 and 侮る, add
不倫, 絶倫, 大佐 and 合併 (with a dictionary supplement), and tie frequency and
comparison wording to JMdict entries or remove it.

The author's own quiz-safety check also failed the frozen distractors. The
same-sound sets pushed reading questions onto fallback cards, and two sets held
excluded pairs. Every set was replaced with three everyday Starter cards far
from the card's meaning and reading, so both questions now take all three wrong
options from the curated set.

Between r1 and the confirmations the author ran four GPT-only rounds (r2-r5),
each with three parallel facet reviews on an intermediate snapshot. They found
smaller points: 俊英 and 王侯 presented as common with only news2/spec2, the rare
spellings 佐ける and 佳い, missing Readings rows on 助 and 理, and a 俊足 note that
assigned the "swift horse" sense only to 駿足 without reflecting Daijisen's 俊足
entry, which points to 駿足 sense 2. These rounds used an inherited model
(gpt-6-luna) and do not meet the three-family rule. The five pre-merge fix
commits (the r1 fixes, then the r2-r5 fixes) were later re-signed with the
batch key; the trees are identical, and the original SHAs survive only on an
unpushed local branch.

`origin/main` moved once, to `2bc61140`, which pruned raw review screenshots,
transcripts and archives. The signed merge `684d754c` brought it in, and a
merge proof adapted from B156 shows that main changed no batch runtime file or
link target. Main has not moved since.

The first confirmation round (c1, on `cd5d75d1`) confirmed every r1 item.
Claude and GPT both flagged the 五倫 gloss on 倫, and GPT judged the 仁 exclusion
on 倫理 an over-exclusion. Several reviewers found some new distractor sets easy
to reject by category. `81142e4a` removed 五倫, dropped the 仁 exclusion and
redrew the 侍, 侯, 俵 and 倫 sets. `0daebfba` replaced a generic 男 on 侍 with 雨, and
`24201899` refreshed the ledger. In the second round (c2) all three families
confirmed `24201899` with no actionable finding. Claude needed one neutral
follow-up prompt because its first pass was shallow.

Several optional points were declined, and the declines were accepted. These
include plain-language labels and quiz selection for the legacy 助 and 理
readings, the sex-service sense of 風俗 on 俗, and shortening notes on 併 and 俊足;
c2-claude's minor wording points on 倫 were not applied. The closure record also
discloses the run-level limits: some reports were recovered from final
messages, some runs made overlapping calls, and one c2 grep strayed outside the
packet without being used as evidence. No Android JVM test, Kotlin cross-check
or phone check was run.

At `24201899`, validation, the 439 host tests, the manifest rebuild, the
budget, the batch audit, quiz safety and reading options all pass. Lint reports
only the pre-existing `phonetic` key on 語 and warnings on reused files. The
closure commit `5aa7f593` adds only documents to `24201899`; the same checks
give the same results there. It fast-forwards main and is the published
commit: the [CI run](https://github.com/stop-cran/learning-japanese/actions/runs/45063731982)
passed and the [publication receipt](n1-reviews/batch-157-publication/provenance.json)
records 9,783 verified runtime hashes in the served ZIP. Delivery is now
**598/1,228**, with **630 remaining**. The served ZIP retains 56,143,719 bytes,
59,742 more than at the B156 receipt, under the 62 MiB guard, leaving 8,867,993
bytes. Phone acceptance is still outstanding.

The full record, including the run table, every disposition and the limits, is
in
[`n1-reviews/batch-157-closure/README.md`](n1-reviews/batch-157-closure/README.md).

## Batch 156: published

Review-closed at `ba44b280`, one commit on top of the second of two signed
merges with `origin/main` (`e37ad00b` and `eafee44b`). Published at `f072122b`:
the [CI run](https://github.com/stop-cran/learning-japanese/actions/runs/44979632081)
passed and the [publication receipt](n1-reviews/batch-156-publication/provenance.json)
records 9,753 verified runtime hashes in the served ZIP. Delivery is now
**588/1,228**, with **640 remaining**. Phone acceptance is still outstanding.

Ten absent frozen members: 丹 乙 亜 仁 仙 伎 伏 伐 伯 伴 (rows 7–34), the first
ten remaining Joyo rows, in the first batch under the issue 60 proposal. The
article's word should carry one of JMdict's common-word tags news1, ichi1,
spec1 or gai1; an untagged word needs a justification reviewed for its row, and
the word's other kanji must already have cards or join the batch. The batch
adds ten word articles, one per kanji: 丹念, 乙種, 亜熱帯, 仁, 仙人, 歌舞伎,
降伏, 伐採, 伯仲 and 同伴. Two existing files change in one line each:
`words/伯母さん.md` links the 伯 card, and the 潜 card links 伏 in 潜伏
せんぷく. 伯母さん is a whole-word reading, so 伯 selects ハク through 伯仲.
Each card quizzes the one on reading its new article uses (丹 タン, 乙 オツ, 亜
ア, 仁 ジン, 仙 セン, 伎 キ, 伏 フク, 伐 バツ, 伯 ハク, 伴 ハン); every quizzed
kun list is empty. 伎 わざおぎ and 伐 ハツ, カ, ボチ and そむ.く have no
checked JMdict example and are labelled source-only. The only exclusion between
two new cards is 亜/乙, declared on 亜, the later source row.

At the freeze the author also counted news2 and spec2 as qualifying tags, so no
row was flagged. 仙人 and 伯仲 both carry news2 and spec2, but neither
has a tag from the proposal's list. 亜熱帯 has news2 **and** the listed spec1.
These are JMdict priority markers on the word form and reading, not kanji
or JLPT tags. The fix `7eaf5c24`
then chose 甲乙 as the 乙 word, which also has news2 and spec2 but no listed tag,
without checking its other kanji 甲, which has no card. Rechecked against the
list, seven words carry a listed tag (丹念, 亜熱帯, 仁, 歌舞伎, 降伏, 伐採,
同伴). No reviewer had raised either error; the author disclosed both in the
last confirmation round, in statements that dated both errors to the freeze,
although 甲乙 entered in `7eaf5c24`. `ba44b280` replaced 甲乙 with 乙種 (JMdict
1862630, untagged): 乙 alone can also be read おと, 早乙女 and 乙女 are
whole-word readings that do not use オツ, and 乙種 is the first Joyo example
for 乙, with 種 already a card. 仙人 is kept, because its only candidate with a
listed tag is the city name 仙台; 伯仲 is kept, because 伯父 and 伯母 are
tagged only for their whole-word readings おじ and おば, 伯爵 needs 爵, which
has no card, and 画伯 is the alternative. All three families accepted these row
decisions. Whether news2 and spec2 should count is a follow-up for the owner.

The issue 60 proposal named the two-family review of earlier batches; because
the batch adds word articles, a Grok reviewer was added. Claude
(claude-opus-5.5), GPT (gpt-6.1-sol) and Grok (grok-4.7) reviewed the frozen
draft `c6afa163` one after the other, each without seeing the others' work and
each covering all four facets with an assigned emphasis rather than one facet
each as the repository rule assigns. All three returned NEEDS FIX. The reading
quiz of the frozen word article 乙 おつ could offer おと, which JMdict also
gives for the spelling 乙 (C1, G1, X1); the meaning quiz of the word 仁 could
offer 人物, although JMdict gives 仁 the sense “human” (G2); and the
distractors of 仙 and 伎 were concrete objects that a learner could rule out
without knowing the card (G3). The fix `7eaf5c24` replaced the 乙 article with
甲乙, kept 人物, 個人, 芯 and 中心 out of 仁's meaning options, gave 仙 and 伎
Starter cards as distractors and applied the optional wording points the author
accepted. `2c206d8f` gave 乙, 伏, 伐 and 伴 distractors from the domain of the
card's meaning and replaced 仙's 父 and 伎's 行 and 達 (JMdict gives 父 the
sense “God; Father”, and the 達 card teaches “attain skill”, both near the
cards' own meanings); `395f5364` and `3c5ef845` cited KANJIDIC2's 甲 record in
the 甲乙 article and dropped a contract-parties sense that no source gives. The
author's `meta_scan.py` then found six words named on the cards without JMdict
ids on their Metadata lines, which no reviewer had raised; `a7cc61e2` added
them.

Fresh agents of the same family confirmed the fixes in further rounds, nine
confirmations in all, although issue 60 asks for the original reviewers where
possible; the last round confirmed `ba44b280` in all three families with no
actionable finding, each raising one optional point. Declined points, accepted
by the confirmations and recorded as follow-ups: an example of /p/ after ん in
the compound-sound-changes article, which is outside the batch; the weak 中心
exclusion on 仁; the music-term reading かんおつ for any later 甲乙 article;
and the over-report of 伯 は in `reading_options.py`. GPT's request to shorten
the audit-style card text was declined, because the cards follow the batch 149
layout. Two confirmations would prefer 画伯 to 伯仲 if the row is revisited.
Four Claude runs once had two read-only calls in flight, contrary to their
reports; two Claude confirmations disclosed single commands over several files,
which may count as the combined commands their prompts forbade; `initial-grok`
disclosed one recursive listing, but its scope audit shows eleven recursive
commands; and six runs continued after context compaction. The closure
discloses all of these.

`origin/main` moved twice during the review: the owner's onomatopoeia companion
guides and their review fixes (`a6a40ef7`, `9766dbd5`), then the ねちねち
example wording and the どっと and ぶつぶつ scene images (`32f8b991`,
`0697b768`). The signed merges `e37ad00b` and `eafee44b` regenerated the
derived manifest, their only conflict, and mechanical proofs show that main
changed no batch file or link target and that no text line it changed mentions
a batch kanji or word, so no integration review was needed. Main's CI failed on
`32f8b991` and `0697b768` because the vocabulary review of
`onoma-c7-nechinechi-criticism` is stale; the batch's vocabulary check reports
the same line at closure. `32f8b991` changed only that exercise's English
instruction. `f072122b` refreshed its context fingerprint without marking
the pending exercise reviewed. The [closure record](n1-reviews/batch-156-closure/README.md)
keeps the reports, prompts, packets, dispositions, merge proofs and limits, and
the [progress file](n1-sources/batch-156-progress.json) records the gates.

Gates at `ba44b280` pass except the vocabulary check, which reports main's
stale line: 439 host tests, validation, lint (0 errors; 1 older warning on
`words/潜る.md`), quiz safety, link plan, kanji remarks, card Metadata entry
ids, manifest rebuild and budget. In the N1 and All stacks all ten reading
questions take three of three wrong options from their curated distractors; in
a Starter practice session 乙, 伏, 伐 and 伴 take all three from the fallback,
as at the freeze. The reading-exposure audit reports no production,
padded-session or one-holder hit and records ten latent collisions, all
KANJIDIC2 name readings that no audited pool can draw (丹 た; 亜 や; 仁 く, じ
and と; 伯 いき, えき, か, き and は). `reading_options.py` reports one
problem, its known over-report of 伯 は. The local closure measurement was
56,679,021 retained bytes under the then-current 56 MiB guard. At publication
the served ZIP retained 56,083,977 bytes under the new 62 MiB guard, leaving
8,927,735 bytes. The Android import cap remains 64 MiB. Android JVM tests and the
Kotlin reading cross-check were not run (no JDK); the reading audits are the
author's Python ports of the Kotlin builder, kept outside the repository; no
native, device or phone check was done, and phone acceptance is outstanding.
Follow-ups include a 甲 card and quiz exclusions for the 112 existing words
whose reading quiz can offer a reading that JMdict attests for the same
spelling.

## Batch 155: published

Review-closed at `25609582`, merged with `origin/main` in `37c71f81`, and
published at `6e9f6e97`. The
[Validate content run 44892024434](https://github.com/stop-cran/learning-japanese/actions/runs/44892024434)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,713 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-155-publication/provenance.json). Delivery is now
**578/1,228**, with **650 remaining**.

Six absent frozen members: 卑 汰 沙 沢 胡 鼓 (rows 127–1232), the remaining
rows whose existing declaring word articles use one of the kanji's KANJIDIC2
readings, under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. At the base, `coverage.py` aligned only 鼓
(太鼓). Five more rows were misclassified, because the lean alignment had no
readings for 怯, 贅, 椒 and 無, which have no cards. With KANJIDIC2's 怯
キョウ, 贅 ゼイ, 椒 ショウ and 無 ム/ブ, the articles 卑怯, 贅沢, 胡椒, 無沙汰
and 御無沙汰 use 卑 ヒ, 沢 タク, 胡 コ, 沙 サ and 汰 タ, and the pinned JMdict
marks none of these spellings as ateji and none of the readings as gikun. This
corrects batch 149, which set 胡 aside because 胡椒 seemed to use none of its
readings; こしょう uses コ. The batch 149 ledger is not rewritten. The other
six rows marked as not aligned (伯 戯 撲 皇 眼 邪) are not part of this batch.

No word article is added: six existing articles each change in one line, which
gains eight links in all, and the same line of 無沙汰 now says “無 does not
have a card yet” instead of “None of these written characters has a card yet”.
No existing kanji card changes. `n1_linkplan.py verify --remarks` checks the
links and that remark, and the author's `kanji_remarks.py` checks that no
existing card changes. Cards whose senses overlap those of other cards keep
each other out of their meaning-quiz options where the Notes say so; the only
pair of new cards that exclude each other is 汰 and 沙, declared on 沙, the
later source row.

All six cards quiz only their on reading (卑 ヒ, 汰 タ, 沙 サ, 沢 タク, 胡 コ,
鼓 コ), because the other readings have no declaring word article yet; they
are listed, not quizzed. Five of the six are in the official Joyo table; 胡 is
not a Joyo kanji (KANJIDIC2 grade 9, and Digital Daijisen labels it
［人名用漢字］). 汰 タイ, おご.る, にご.る and よな.げる, 沙 よなげる, 沢
うるお.い, うるお.す and つや, and 胡 なんぞ have no checked JMdict example
and are labelled source-only on the cards.

Before the freeze, the author checked the quoted glosses and Japanese phrases
against their sources and every mnemonic against its KanjiVG tree, and ran the
claim audits. Design changes before drafting: 汰 does not exclude 沙, because
the sibling pair is declared on 沙; a sweep of title keywords added 近 and 軽
to 卑's exclusions and 激 and 扇 to 鼓's; and 虚 was dropped from 胡's,
because no verbatim source ties 胡's sense でたらめ to 虚. The reading audits
also take, from an okurigana scan of JMdict headwords, the readings 卑
ひ.わい, 汰 ゆ.る and 鼓 こ.す and こ.する; none of them collides with a
reading another card offers. The freeze commit is `97c49eb2`.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), then
reviewed the frozen draft `97c49eb2` one after the other, each without seeing
the other's work. Claude returned CLEAN with four optional suggestions; GPT
returned NEEDS FIX for three minor points. 卑 (“lowly; despicable”) excluded
底 (“bottom; base”) only because both English glosses contain “base”, although
卑 is low in a moral sense and 底 is a physical bottom (G1). 沙 excluded 漠 by
carrying the meaning of the whole word 沙漠, “desert”, over to 沙 (G2). And
every card carried an editorial proof dossier, a dictionary-comparison
paragraph at line 23 and Notes that proved each exclusion with source names,
entry ids and Japanese definition fragments, too dense for the N5–N4 reader on
a phone (G3). The fix `25609582` removes both exclusions, keeps 沙漠 on 沙 as
a rarely used spelling of 砂漠 with a link to 漠, and rewrites line 23 and the
Notes of all six cards in plain English, with one short reason per excluded
group, the layout adopted for batch 149. The replaced text is kept verbatim in
the closure's `exclusion-proofs.md`, and sixteen Metadata ids whose words the
cards no longer name were removed. Claude's optional suggestions to give 胡
nearer distractors and to update the 御無沙汰 remark that some of its
characters lack cards are deferred to a later pass; of its other two, one was
covered by G1 and the other, on 醜 as a neighbour of 卑, asked for no change.
Fresh agents of both families confirmed the fix with no finding. The Claude
confirmation added four optional points, also deferred: 沙 does not give the
modern meaning of 沙汰, 汰 does not name JMdict for its gloss of 沙汰, 鼓 does
not make the link from 鼓動 to “pulse” explicit for its 脈 exclusion, and 卑
could give Kanjipedia's 卑見. That confirmation once had two read-only calls
in flight, and its report's statement that every response made one call is
inaccurate on that point; the closure discloses this.

After the batch's base `6cbc14fe` and before the freeze, the owner's commit
`2cb17a36` (N5 reading support: `docs/reading-n5.md`, two reading files and
the manifest) reached `main`; the batch was merged with it after review. The
signed merge `37c71f81` regenerated the derived manifest, its only conflict,
and a mechanical proof shows that main changed no batch file or link target
and that none of the non-derived files it changed mentions a batch kanji or
word, so no integration review was needed. The
[closure record](n1-reviews/batch-155-closure/README.md) keeps the reports,
prompts, packets, dispositions, the merge proof and the limits, and the
[progress file](n1-sources/batch-155-progress.json) records the gates.

Gates at the merge `37c71f81` pass: 439 host tests, validation, lint (0
errors; 2 warnings on the older, wrapped Dictionary lines of 卑怯 and 太鼓,
which gain links here), quiz safety, link plan, kanji remarks, card Metadata
entry ids, manifest rebuild and budget. 沢's タク question takes two of its
three wrong options from its curated cards and 鼓's コ question one, because
霜, 笛 and 琴 have no on reading; quiz safety fills the other slots from other
cards and reports no error or warning. The reading-exposure audit reports no
production, padded-session or one-holder hit and records one latent collision:
沢 さ, a KANJIDIC2 name reading that other cards offer but no audited pool can
draw. `reading_options.py` reports no problem. Android JVM tests were not run
(no JDK), and no native or phone acceptance is claimed.

## Batch 154: published

Review-closed at `e5c945d6` and published at `c1137b93`. The
[Validate content run 44872369258](https://github.com/stop-cran/learning-japanese/actions/runs/44872369258)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,701 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-154-publication/provenance.json). Delivery is now
**572/1,228**, with **656 remaining**.

Fifteen absent frozen members: 随 隠 隣 雄 雷 霧 項 顕 飼 飽 飾 驚 鬼 鮮 黙
(rows 1158–1230), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: nineteen existing articles each gain one link to a new card,
and no other line of them changes. Three existing kanji cards change in their
remarks: 塊's mnemonic now links 鬼, with its title, instead of saying that 鬼
has no card yet; 微's note on 顕微鏡 now says that 顕 supplies けん instead of
saying that 顕 has no card here yet; and 鏡's note on the other kanji in its
common words now links 顕, with its title, and says only that 眼 has no card
here yet. No other line of an existing card changes. `n1_linkplan.py verify
--remarks` checks the article links, and the author's `kanji_remarks.py`
checks that 塊, 微 and 鏡 change only by their declared remarks. Cards whose
senses overlap those of other cards keep each other out of their meaning-quiz
options where the Notes say so; no two of the new cards exclude each
other.

Five cards quiz only their on reading (随 ズイ, 雄 ユウ, 項 コウ, 顕 ケン, 鮮
セン) and ten only their kun reading (隠 かく.す, 隣 となり, 雷 かみなり, 霧
きり, 飼 か.う, 飽 あ.きる, 飾 かざ.る, 驚 おどろ.く, 鬼 おに, 黙 だま.る),
because the other readings have no declaring word article yet; they are
listed, not quizzed. All fifteen quizzed readings are in the official Joyo
table. 隠れる, 飽くまで, 飾り and 驚かす use the readings かく.れる, あ.く,
かざ.り and おどろ.かす, which share a stem with the quizzed かく.す, あ.きる,
かざ.る and おどろ.く; the app asks one question per stem, so these articles
are linked on their own rows, which are not quizzed.

Before the freeze, the author checked the quoted glosses and Japanese phrases
against their sources and every mnemonic against its KanjiVG tree, and ran the
claim audits. Design changes before drafting replaced four distractor
candidates: 雄 takes 柔, 飽 takes 祝 and 黙 takes 踊 instead of candidates that
overlapped an exclusion or a title, and 項 takes 預 instead of 領, whose kun
reading えり (JMdict files it under 襟, “collar”) also means “nape of the
neck”, like 項's うなじ. The titles avoid “neighbor” for 隣 (町 is excluded as
“town, neighborhood”), “raise” for 飼 (挙 is “raise; cite; hold (an event)”)
and “fall silent” for 黙 (落 is “fall down” and 陥 “fall into; cave in”).
Kanjipedia's antonyms (雌 for 雄; 微, 隠 and 密 for 顕) are neither excluded nor
used as distractors. The author's read of the drafts corrected two mnemonics
against KanjiVG (in 随, ⻌ runs under 有 only; in 雄, 厷 is described only as a
shape that ends in 厶) and replaced two exclusion reasons with sourced ones:
隣/近 now rests on 近隣 and 比隣, which Kanjipedia lists among 隣's compounds,
and 項/個 on Digital Daijisen's second sense of 項, 小分けした一つ一つ. The
reading audits also take, from an okurigana scan of Digital Daijisen
headwords, the readings 随 まま.に, 隠 いん.ぺい, こも.る and なま.る, 雷 らい.こう,
顕 あら.わ and 黙 だんま.り, もく.する and もく.とう; of these only 隠 なまる (by
鈍) collides with a reading another card offers, and no audited pool can draw
it. The freeze commit is `f8f3db8c`.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), then
reviewed the frozen draft `f8f3db8c` one after the other, each without seeing
the other's work. Both returned NEEDS FIX for two minor points. Claude found
two gaps in the common words: 雄 lacked 英雄 and 雄大, which the Joyo table
prints as examples of ユウ, and 随 lacked 随分 ずいぶん, “very; considerably”.
GPT found two missing meaning-quiz exclusions: JMdict glosses 追う with “to
follow after”, so 随 (“follow; at will”) overlaps 追 (“chase; pursue”), and
glosses 側 そば with “(place) right next to”, so 隣 (“next door; adjoining”)
overlaps 側 (“side”). The fix `e5c945d6` adds these words and exclusions.
While checking 側, the author also excluded 辺 (“vicinity; edge”) from 隣:
JMdict glosses 辺り with “(in the) neighbourhood”, the basis on which 隣
already excludes 町. 逮 (“arrest; chase”) was checked against 随 and not
added, because KANJIDIC2 gives it no sense of following. The fix also applies
optional suggestions: 隣's とな.る row now leads with 隣り合う, the Joyo
example; 飾 numbers the senses of 飾る that it quotes; 黙 adds 沈黙 and 暗黙
and notes that Kanjipedia lists もだす outside the table; 項's mnemonic names
the strokes of 頁 as KanjiVG draws them; and 飽's あ.かす row adds the form
…に飽かして, while its あ.く row notes that Digital Daijisen calls 飽く
written style. The author declined to name 英雄 in 雄's note on 英, to add
随時, 随所 or 黙祷, to replace 黙's distractor 走, which Claude said does
little work, and to shorten the notes. Fresh agents of both families confirmed
the fix, with no remaining finding. The
[closure record](n1-reviews/batch-154-closure/README.md) keeps the reports,
prompts, packets, dispositions and the limits.

Gates at the reviewed snapshot `e5c945d6` pass: 439 host tests, validation,
lint (0 errors; 3 warnings, none on the new cards: the word article 隣, which
gains a link here, and 眼鏡 and 鏡, which declare the edited 鏡 card and are
checked with it, have no Dictionary line), quiz safety, link plan, kanji
remarks, manifest rebuild and budget. 鮮's セン quiz takes one of its three
wrong options from its curated cards (淡 タン), because 腐 and 濁 quiz no
reading; quiz safety fills the other two from other cards and reports no
error or warning. The reading-exposure audit reports no production,
padded-session or one-holder hit for an ordinary reading. Three KANJIDIC2
name-only readings can be offered only in a Starter practice session that also
borrows a card holding them: 雄 ゆ (by 愉 or 輸), 雄 よう (by any of its
eighteen holders, such as 容 or 様) and 飼 かい (by 貝); in the N1 and All pools
the curated options of 雄 and 飼 fill every wrong slot. It records eight latent
collisions, attested readings that other cards offer but no audited pool can
draw: 隠 お and なまる, 雄 かつ, ゆ and よう, 飼 かい, 飽 あき and 飾 しか.
`reading_options.py` reports no hit. Android JVM tests were not run (no JDK),
and no native or phone acceptance is claimed.

## Batch 153: published

Review-closed at `3f8b951d` and published at `1ec9d9e7`. The
[Validate content run 44853520237](https://github.com/stop-cran/learning-japanese/actions/runs/44853520237)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,671 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-153-publication/provenance.json). Delivery is now
**557/1,228**, with **671 remaining**.

Fifteen absent frozen members: 酌 酔 酢 醜 釈 釣 鈴 銃 銭 鎖 鐘 鑑 附 陥 陰
(rows 1106–1152), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: twenty existing articles each gain one link to a new card.
Two of them also lose a sentence that said the new card did not exist yet: 附属
drops “附 has no card yet.” and 酌む drops “There is no 酌 kanji card in the
current collection.” One existing kanji card changes in its remarks: 属 now
links 附, with its title, in 附属 instead of saying that 附 has no card yet. No
other line of an existing card or article changes. `n1_linkplan.py verify
--remarks` checks the article links and the two article remarks, and the
author's `kanji_remarks.py` checks that 属 changes only by its declared remark.
Cards whose senses overlap those of other cards keep each other out of their
meaning-quiz options where the Notes say so; two pairs of new cards declare
this on one card only (鈴 lists 鐘, and 陥 lists 釣, added in review), and the
app applies an exclusion in both directions.

Six cards quiz only their on reading (釈 シャク, 銃 ジュウ, 銭 セン, 鑑 カン, 附
フ, 陥 カン) and nine only their kun reading (酌 く.む, 酔 よ.う, 酢 す, 醜
みにく.い, 釣 つ.る, 鈴 すず, 鎖 くさり, 鐘 かね, 陰 かげ), because the other
readings have no declaring word article yet; they are listed, not quizzed. All
fifteen quizzed readings are in the official Joyo table. 酔っ払い, 釣り and
釣り合う use the readings 酔 よ and 釣 つ.り and つ.り-, which share a stem with
the quizzed よ.う and つ.る; the app asks one question per stem, so these articles are
linked on their own rows, which are not quizzed. 附属 is the article that
declares 附 フ; JMdict files it under 付属, with 附属 as a variant spelling.

Before the freeze, the author checked the quoted glosses and Japanese phrases
against their sources and every mnemonic against its KanjiVG tree, and ran the
claim audits. Three design changes came before drafting: 酢 also excludes 償
and 附 also excludes 仕, from their Kanjipedia senses, and 陥 excludes 滑; a
group of 陰 exclusions resting only on the compound おかげ was dropped. The
first check run found three attested readings that a Starter practice session
borrowing one holder card could offer as wrong reading options: 醜 たぐい (by
双 or 類), 釈 おく (by 億, 屋 or 憶) and 附 ぶ (by 武, 舞 or 部). 醜's distractors
賢 鋭 美 therefore became the Starter cards 短 赤 新, 釈's 誇 測 祝 became 書 聞
学, and 附's 削 離 除 became 外 出 間, so that their curated options fill every
wrong reading slot in the N1, All and Starter pools. 酢's distractor 粉 became
麦, because KANJIDIC2 lists デシメートル among 粉's kun readings, which would
mark it as a wrong option in 酢's kun quiz. A scan comparing the KANJIDIC2
meanings of every card with the new titles added 踏 to 鑑's exclusions
(KANJIDIC2 lists “appraise” for 踏) and 覆 to 陰's (KANJIDIC2 lists “shade” for
both) before the freeze commit `cdab83b3`.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), then
reviewed the frozen draft `cdab83b3` one after the other, each without seeing
the other's work. Claude found no defect and made six optional suggestions.
GPT returned NEEDS FIX for one missing meaning-quiz exclusion: JMdict glosses
陥れる with “to lure (into a trap)” and “to capture (a castle, fortress,
etc.)”, so 陥 (“fall into; cave in”) overlaps 捕 (“capture”) and 釣
(“angling; lure”). The fix `3f8b951d` adds both to 陥's exclusions. It also
applies three of Claude's suggestions: 醜's Joyo note adds 醜さ, which the
Joyo table prints beside 醜い; 釈 lists 釈放 and 会釈 among its common words;
and 鎖 notes the Digital Daijisen headword じょう【錠／▽鎖／×鏁】, a lock,
which JMdict files under 錠 with 鎖 as a rarely used form. Claude also noted
that the audit's extra Digital Daijisen readings lacked 鎖 じょう: the author's
headword parser cut off headwords whose historical spelling holds katakana or
｜. With the parser fixed, the extras gain 鎖 じょう and nothing else changes;
the frozen audit already counted じょう as attested through JMdict and found
no collision, since no card offers じょう as a kun reading and 鎖 quizzes only
くさり. Rerun on the headwords of batches 144–152, the fixed parser adds one
reading not already on a card, 益 よう, which batch 146's audits already listed
from JMdict; a new exposure run for it finds no hit. Claude's other
suggestions were declined: 鐘's non-KANJIDIC2 シュ row stays after the
KANJIDIC2 rows, as on other cards, and the exclusions it called weak but
defensible (酢/賞, 醜's 同 似 等 匹, 陥/滑 and 鑑's book sense) stay, each
citing a source sense. Fresh agents of both families confirmed the fix, with no remaining finding. The
[closure record](n1-reviews/batch-153-closure/README.md) keeps the reports,
prompts, packets, dispositions and the limits.

Gates at the reviewed snapshot `3f8b951d` pass: 439 host tests, validation,
lint (0 errors; 3 warnings, none on the new cards, all on existing word
articles that gain a link here and whose Dictionary line cites no JMdict entry
id: 日陰, 醜い and 鑑賞), quiz safety, link plan, kanji remarks, manifest
rebuild and budget. The reading-exposure audit reports no
production, padded-session or one-holder hit, for ordinary or KANJIDIC2
name-only readings. It records eight latent collisions, attested readings that
other cards offer but no audited pool can draw; two of them, 醜 たぐい (by 双
or 類) and 釈 おく (by 億, 屋 or 憶), are still reported by
`reading_options.py`, which does not model curated options. Android JVM tests
were not run (no JDK), and no native or phone acceptance is claimed.

## Batch 152: published

Review-closed at `b81299f3`, merged with `origin/main` in `197e91d8`, and
published at `8d0ba4b8`. The
[Validate content run 44824195905](https://github.com/stop-cran/learning-japanese/actions/runs/44824195905)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,641 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-152-publication/provenance.json). Delivery is now
**542/1,228**, with **686 remaining**.

Fifteen absent frozen members: 趣 跳 踏 躍 較 載 輝 輩 迫 逸 遂 遣 避 郡 郷
(rows 1056–1104), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: twenty existing articles each gain one link to a new card,
and no other line of them changes. Three existing kanji cards change in their
remarks, four edits in all: 仮's remark now links 遣 in 仮名遣い, 故's links 郷
in 故郷, and 響 links 郷 in its mnemonic and drops the sentence saying that 郷
had no card here. No other line of an existing card changes.
`n1_linkplan.py verify --remarks` checks the article links, and the author's
`kanji_remarks.py` checks that each existing card changes only by its declared
remarks. Cards whose senses overlap those of other cards keep each other out of
their meaning-quiz options where the Notes say so; four pairs of new cards
declare this on one card only (躍 lists 跳, 郷 lists 郡, 逸 lists 避 and 踏
lists 遂), and the app applies an exclusion in both directions.

Six cards quiz only their on reading (趣 シュ, 躍 ヤク, 較 カク, 輩 ハイ, 郡
グン, 郷 キョウ) and nine only their kun reading (跳 は.ねる, 踏 ふ.む, 載 の.る,
輝 かがや.く, 迫 せま.る, 逸 そ.れる, 遂 つい.に, 遣 -づか.い, 避 さ.ける),
because the other readings have no declaring word article yet; they are listed,
not quizzed. 逸 そ.れる and 遂 つい.に are outside the official Joyo table, as
Kanjipedia marks and both cards say; they are quizzed because the declaring
articles 逸れる and 遂に use them. 遣's three articles (仮名遣い, 小遣い,
言葉遣い) all read づかい, the KANJIDIC2 reading -づか.い.

Before the freeze, the author checked the quoted glosses and Japanese phrases
against their sources and every mnemonic against its KanjiVG tree, and ran the
claim audits. The first check run found three attested readings that a Starter
practice session borrowing one holder card could offer as wrong reading
options: 迫 せる (by 競), 逸 はしる (by 走) and 逸 すぐれる (by 優). 迫's
distractors 譲 戻 離 therefore became the Starter cards 出 入 休, and 逸's 戻 従
求 became 会 供 道, so that their curated options fill every wrong reading slot
in the N1, All and Starter pools. 載 also excludes the Starter card 書
(“write”), since Kanjipedia's first sense of 載 includes 書きしるす, and 輩
excludes 人 (“person”), since KANJIDIC2 lists “people” for 輩. A scan of all
105 pairs of new cards, comparing KANJIDIC2 meanings with titles, added 避 to
逸's exclusions (KANJIDIC2 lists “evade” for both); it came after a first freeze
commit, which was amended to `cdd8fd01` before any review. The scan left 踏/逸
and 踏/避, which meet only in 踏's “evade payment”, and 載/郷, which meet only in
“place”, unexcluded as different senses. Six JMdict entry ids were added to
Metadata lines (考え on 趣, 踏破 and 高踏的 on 踏, 躍り上がる and 踊る on 躍, 場所
on 郷), and 迫 gained the JMdict gloss of 追い詰める.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), then
reviewed the frozen draft `cdd8fd01` one after the other, each without seeing
the other's work. Claude found no defect and made seven optional suggestions.
GPT returned NEEDS FIX for missing meaning-quiz exclusions: 踏 (“tread;
trample”) and 遂 (“accomplish; at last”) share “carry out” with 執 (“take hold;
carry out; cling”) and 施 (“carry out; give; alms”), 遂 also with 履
(“footwear; put on shoes; carry out”), and 踏 with 遂 through KANJIDIC2's “carry
through” for 踏; and 載 (“load; publish”) shares carrying with 運 (“carry;
luck”). The fix `b81299f3` adds these exclusions on the new cards. It also
applies three of Claude's suggestions: it excludes 押 on 迫 (JMdict's 押す
sense 5 includes “to press”); it excludes 脱 on 避, 艶 on 輝 and 弾 on 跳; and it
gives 蛇遣い へびつかい instead of 人形遣い as 遣's -つか.い example, because
JMdict's priority-tagged reading of 人形遣い is voiced. 華 joins 艶 on 輝, since
KANJIDIC2 lists “shine” and “luster” for 華. 映 is not excluded on 輝: its
title “reflect, project” names no sense of 輝, and the existing shine cards 光
照 華 艶 do not exclude it either. A further exposure run with the Digital
Daijisen name readings that Claude listed found no new hit. Fresh agents of
both families confirmed the fix, with no remaining finding. The reviewed
snapshot was then merged with `origin/main` `e9ca5450`, which adds two N5
reading texts (`197e91d8`); the merge changes no batch file, and the only
conflict, `manifest.json`, was regenerated. The
[closure record](n1-reviews/batch-152-closure/README.md) keeps the reports,
prompts, packets, dispositions, the merge proof and the limits.

Gates at the reviewed snapshot `b81299f3` pass: 439 host tests, validation,
lint (0 errors; 7 warnings, none on the new cards, all on existing word
articles whose Dictionary line cites no JMdict entry id: 比較的, 踏切 and 逸れる,
which gain a link here, and 平仮名, 振り仮名, 響き and 響く, which declare 仮 or
響), quiz safety, link plan, kanji remarks, card Metadata entry ids, manifest
rebuild and budget; they pass again at the merge. The reading-exposure audit
reports no production, padded-session or one-holder hit for an ordinary
reading. Two KANJIDIC2
name-only readings can be offered only in a Starter practice session that also
borrows a card holding them: 載 のり (by 則, 法 or 準) and 輝 ひかる (by 光). It
records twenty latent collisions, attested readings that other cards offer but
no audited pool can draw; one of them, 迫 せる (by 競), is still reported by
`reading_options.py`, which does not model curated options. Android JVM tests
were not run (no JDK), and no native or phone acceptance is claimed.

## Batch 151: published

Review-closed at `15441514` and published at `8235d9b2`. The
[Validate content run 44790900952](https://github.com/stop-cran/learning-japanese/actions/runs/44790900952)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,609 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-151-publication/provenance.json). Delivery is now
**527/1,228**, with **701 remaining**.

Fifteen absent frozen members: 訴 証 詩 詳 誇 誓 誘 謙 謡 譲 護 豆 豪 貢 貴
(rows 1003–1043), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: nineteen existing articles each gain one link to a new card,
and no other line of them changes. Ten existing kanji cards (献 仮 推 縫 憩 熟 級
長 義 養) each change in one remark: a sentence saying that a kanji had no card
here now links that kanji's card. Only 献's remark concerns this batch (貢); the
other nine had gone stale when earlier work added 虚, 薦 and 裁 (batch 150), 舌
(batch 149), 慮 (batch 141), 及 and 我 (batch 135), 羊 (commit `1359b467`) and
短 (before the N1 work). 縫's remark shrinks from two lines to one, because its
second clause only qualified the old statement. No other line of an existing
card changes. `n1_linkplan.py verify --remarks` checks the article links, and
the author's `kanji_remarks.py` checks that each existing card changes only by
its declared remark. Cards whose senses overlap those of other
cards keep each other out of their meaning-quiz options where the Notes say so;
two pairs of new cards declare this on one card only (謡 lists 詩, 譲 lists 謙),
and the app applies an exclusion in both directions.

Eight cards quiz only their on reading (証 ショウ, 詩 シ, 謙 ケン, 謡 ヨウ, 護
ゴ, 豪 ゴウ, 貢 コウ, 貴 キ) and seven only their kun reading (訴 うった.える, 詳
くわ.しい, 誇 ほこ.る, 誓 ちか.う, 誘 さそ.う, 譲 ゆず.る, 豆 まめ), because the
other readings have no declaring word article yet; they are listed, not quizzed.
The only word article for 護 is 看護婦, which JMdict marks as obsolete; the 護
card says so, names 看護師 as the current word and gives 保護 as a Joyo example.

Before the freeze, the author checked the quoted glosses and Japanese phrases
against their sources and every mnemonic against its KanjiVG tree, and three
claim auditors re-read the cards against the sources. 証 lost the planned
exclusions 確 認 券, which had no verifiable overlap, and its distractors became
罪 刑 損, because the quiz-safety check found 罪 and 罰 excluded from each other.
譲's first distractors 奪 拾 握 let a Starter practice session that also borrows
攻 or 責 offer せめる, an attested reading of 譲, so they became 食 行 来. The
譲 mnemonic now follows KanjiVG's split of 三; the reasons for five exclusions
(申 on 訴, 徴 on 証, 慢 on 誇, 返 on 譲, and 価 and 値 on 貴) were narrowed to
what the cited glosses and titles say; smaller fixes aligned quotations on 訴 詩
誘 豆 and the 誇 mnemonic with their sources; and four JMdict entry ids were
added to Metadata lines (梵語 on 護, 大いに on 豪, 献じる on 貢, 大切にする on 貴).

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), then
reviewed the frozen draft `b624890f` one after the other, each without seeing
the other's work. Claude found one minor defect: 貴's mnemonic left out
KanjiVG stroke 5, the horizontal stroke between 中 and 貝. GPT returned NEEDS
FIX for two quiz options: 誘 excluded 訪 only through the English word "call"
(JMdict 誘う "to call (for)", 訪 "visit; call on"), though inviting someone is
not visiting them; and 譲's distractors
食 行 来 were remote basic actions that gave no credible contrast. The fix
`15441514` puts 中 on that horizontal stroke, removes 訪 from 誘's exclusions
and justifies the 呼 exclusion on its own (JMdict 呼ぶ sense 3 "to invite"), and
replaces 譲's distractors with 買 話 読: buying is the other side of selling,
and 話 and 読 share the radical 言, but none means handing over. Eleven trial
sets chose them; every set with a transfer verb that is not a Starter card (奪
受 借 拾 握) let 攻 or 責 offer せめる again. The fix also applies three optional
suggestions: 謙's mnemonic accounts for every stroke of 兼, 誓 lists ゼイ
directly after セイ, and "declaring word" becomes "example word" on five cards.
Fresh agents of both families confirmed it, with no remaining finding.
`origin/main` has not moved from the base `b9f0e340`, so no integration merge is
needed. The [closure record](n1-reviews/batch-151-closure/README.md) keeps the
reports, prompts, packets, dispositions and limits.

Gates at the reviewed snapshot `15441514` pass: 439 host tests, validation,
lint (0 errors; 19 warnings, none on the new cards: 4 on the existing card 長,
13 on existing word articles whose Dictionary line cites no JMdict entry id and
2 on 看護婦 and 校長, which have no Dictionary line), quiz safety, link plan,
kanji remarks, card Metadata entry ids, manifest rebuild and budget. The
reading-exposure audit reports no production, padded-session or one-holder hit
for an ordinary reading. Two KANJIDIC2 name-only readings can be offered only in
a Starter practice session, which has no curated options: 豆 ま (by 目 真 間 馬)
and 豪 ご (by 互 五 午 娯 後 御 悟 期 碁 語 誤 護 降); in the N1 and All pools
the curated options fill every wrong slot. It records three latent collisions,
attested readings that other cards offer but no audited pool can draw: 詳 よし,
譲 せめる and 貴 ぎ. Android JVM tests were not run (no JDK), and no native or
phone acceptance is claimed.

## Batch 150: published

Review-closed at `7e3c101b` and published at `46d38e1f`. The
[Validate content run 44752338560](https://github.com/stop-cran/learning-japanese/actions/runs/44752338560)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,579 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-150-publication/provenance.json). Delivery is now
**512/1,228**, with **716 remaining**.

Fifteen absent frozen members: 葬 蒔 蓄 薦 虚 融 衆 街 衝 裁 裂 裸 覆 視 覧
(rows 944–997), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: eighteen existing articles each gain one link to a new card,
and no other line of them changes. No existing kanji card changes.
`n1_linkplan.py verify --remarks` checks the article links, and the author's
`kanji_remarks.py` checks that no existing card changes. Cards whose senses
overlap those of other cards keep each other out of their meaning-quiz options
where the Notes say so.

Nine cards quiz only their on reading (葬 ソウ, 薦 セン, 虚 キョ, 融 ユウ, 衆
シュウ, 衝 ショウ, 裁 サイ, 視 シ, 覧 ラン) and six only their kun reading (蒔
ま.く, 蓄 たくわ.える, 街 まち, 裂 さ.く, 裸 はだか, 覆 おお.う), because the other
readings have no declaring word article yet; they are listed, not quizzed.

Before the freeze, the author checked the quoted glosses and Japanese phrases
against their sources and every mnemonic against its KanjiVG tree. The
reason for excluding 仰 from 覧 lost an unverifiable "revere" and now rests on
the overlap of "look up" and "look over"; the 裁 mnemonic was reworded to
follow KanjiVG; 薦's こも row takes the existing label "kun, outside the
official table"; and 裂's distractors became 縫 編 畳, because the quiz-safety
check found its earlier choice 縫 excluded from both 結 and 織. Exclusions
were added on ten cards (街 区 丁, 衆 団 組 公,
裁 定 絶 布, 衝 争 戦, 虚 穴, 蒔 苗, 覆 殻, 視 and 覧 捜, 裂 断 絶).

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), then
reviewed the frozen draft `2dd9d46b` one after the other, each without seeing
the other's work. Claude found the cards clean on all four facets and one
minor defect in the audit evidence: the reading audits labelled readings
passed with `--extra` as "card text" (they now say "--extra list"). GPT
returned NEEDS FIX for four exclusions whose stated overlaps do not hold: a
seedling is not a seed (蒔 苗), cloth is not cutting cloth (裁 布), and looking
for is not looking at or over (捜 on 視 and 覧). The fix `7e3c101b` removes
them, restates the 仰 reasons on 視 and 覧, and applies six of Claude's
optional suggestions: the exclusions 街 径 and 衝 攻, source-exact quotations
on 虚 and 薦, plain shape descriptions of 鬲 and 𠂉 in the 融 and 覧 mnemonics
and a simpler 裸 image. Fresh agents of both families confirmed it, with no
remaining finding. `origin/main` has not moved from the base `c6dbb52e`, so no
integration merge is needed. The
[closure record](n1-reviews/batch-150-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits.

Gates at the reviewed snapshot `7e3c101b` pass: 439 host tests, validation,
lint (0 errors; 4 warnings on untouched Dictionary lines of the existing
articles 公衆, 葬式, 蓄える and 街角), quiz safety, link plan, card Metadata
entry ids, manifest rebuild and budget. The reading-exposure audit reports no
production, padded-session or one-holder hit for an ordinary reading. 街's
name-only reading また could be offered by 復 only in a Starter practice
session that borrows 復; in the N1 and All pools 街's curated options 橋 庭 池
fill every wrong slot. It records four latent collisions, all name-only
readings that other cards offer but no audited pool can draw: 蒔 まい, 蒔 まき,
街 また and 視 み. Android JVM tests were not run (no JDK), and no native or
phone acceptance is claimed.

## Batch 149: published

Review-closed at `06b2db87` and published at `5bcf5b30`. The
[Validate content run 44729410684](https://github.com/stop-cran/learning-japanese/actions/runs/44729410684)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,549 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-149-publication/provenance.json). Delivery is now
**497/1,228**, with **731 remaining**. The batch commits from `53664748` to
`5bcf5b30` are signed with a second key of the owner, `AD3E63ADB89CAE86`, which
is not registered on GitHub, so GitHub shows them as Unverified. Each signature
is valid locally. History is not rewritten; the receipt commit uses the
registered key `9D94B9D311BD26A7`.

Fifteen absent frozen members: 翻 翼 脈 腐 臨 臭 興 舌 舎 艶 芝 芽 茂 荘 華
(rows 875–941), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: seventeen existing articles each gain one link to a new card.
Two of them also change in one remark each: the 艶 article loses its sentence
saying there is no 艶 card, and 芝居 quotes 芝 by the new card's title, "turf;
lawn". No existing kanji card changes. `n1_linkplan.py verify --remarks` checks
the article links and remarks, and the author's `kanji_remarks.py` checks that
no existing card changes. Cards whose senses overlap those of other cards keep
each other out of their meaning-quiz options where the Notes say so.

Seven cards quiz only their on reading (翻 ホン, 脈 ミャク, 臨 リン, 興 キョウ, 舎
シャ, 荘 ソウ, 華 カ) and eight only their kun reading (翼 つばさ, 腐 くさ.る, 臭
くさ.い, 舌 した, 艶 つや, 芝 しば, 芽 め, 茂 しげ.る), because the other
readings have no declaring word article yet; they are listed and illustrated,
not quizzed.

A preliminary round of four gpt-6-luna agents reviewed the first candidate
`0a2d710c`; it used one model family and its confirmations overlapped, so it
does not count as the contract's review, and its reports are kept as evidence
only. The author then checked every card claim against the pinned sources,
dropped or rewrote the claims that could not be verified, narrowed the titles
of 翼 and 舌, gave 脈 and 荘 Starter distractors and added modern-shape
mnemonics. Two reviewer agents, Claude (claude-opus-5.5) and GPT
(gpt-6.1-sol), then reviewed the frozen draft `070b6f69` one after the other,
each without seeing the other's work. Claude found minor defects (the small っ
of 別荘 described as coming after ベツ, inconsistent "source-only" labels, 豆腐
missing from 腐, 艶やか shown only as あでやか, implausible Starter distractors
on six cards, a quoted English "help" on 翼); GPT returned NEEDS FIX for a
stale sentence in the 艶 word article, the same 別荘 wording, missing
exclusions (興 復, 茂 密 and 盛) and two long Notes paragraphs. The fixes
(`b007a0a6`, and `06b2db87`, which replaced 荘's distractor 京 because it shared
キョウ with 校) were confirmed by fresh agents of both families, with no
remaining finding. The reviewed snapshot was then merged with `origin/main`
`65b144b3` (`7f3c0922`); the merge changes no batch file, and the only
conflict, `manifest.json`, was regenerated. The
[closure record](n1-reviews/batch-149-closure/README.md) keeps the reports,
prompts, packets, dispositions, the merge proof and the limits.

Main's new article on sound changes in compounds describes small っ and
rendaku as correspondences between readings. Later batches use the
"corresponds to" wording and link
[the article](../articles/compound-sound-changes.md); the confirmed 荘 and 舌
lines keep their older wording.

Gates at the reviewed snapshot `06b2db87` pass: 439 host tests, validation,
lint (0 errors; 3 warnings on untouched Dictionary lines of the existing
articles 校舎, 艶 and 翻訳), quiz safety, link plan, card Metadata entry ids,
manifest rebuild and budget; they pass again at the merge. The reading-exposure
audit reports no production, padded-session or one-holder hit. It records
sixteen latent collisions, readings that other cards offer but no audited pool
can draw: 翼 たすける, 脈 ばく, 臨 み, 舌 ことば, 舎 さ, 舎 おく, 艶 もろ, 艶 よし,
芽 じ, 芽 めぐむ, 茂 き, 茂 む, 茂 すぐれる, 荘 そ, 華 わ and 華 げ. 脈 ばく and
荘 そ stay safe only while their curated Starter options fill every wrong slot.
Android JVM tests were not run (no JDK), and no native or phone acceptance is
claimed.

## Batch 148: published

Review-closed at `04900b9c` and published at `192b40e2`. The
[Validate content run 44685270706](https://github.com/stop-cran/learning-japanese/actions/runs/44685270706)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,207 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-148-publication/provenance.json). Delivery is now
**482/1,228**, with **746 remaining**.

Fifteen absent frozen members: 絞 継 綱 緊 締 緩 緯 縁 縄 縛 縦 織 繕 繰 罰
(rows 838–867), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: seventeen existing articles each gain one link to a new card.
Three existing cards (張 慢 修) also change in one remark each: a sentence that
said the kanji (緊, 緩, 繕) had no card here now links it. `n1_linkplan.py verify`
checks the article links, and the author's `kanji_remarks.py` checks that these
are the only existing texts that change and that they change only in those
remarks. Cards whose senses overlap those of other cards keep each other out of
their meaning-quiz options where the Notes say so.

Six cards quiz only their on reading (継 ケイ, 緊 キン, 緯 イ, 織 シキ, 繕 ゼン,
罰 バツ) and nine only their kun reading (絞 しぼ.る, 綱 つな, 締 し.める, 緩
ゆる.い, 縁 ふち, 縄 なわ, 縛 しば.る, 縦 たて, 繰 く.る), because the other
readings have no declaring word article yet; they are listed and illustrated,
not quizzed.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), reviewed
the frozen draft `8408b3a5` one after the other, each without seeing the
other's work. Claude found minor defects (the 締 okurigana attribution, a
"quiz tool" sentence and two quoted paraphrases on 締, the 縄 variant form, an
inexact quoted 織豊時代 gloss, a dangling 罰 cross-reference); GPT returned
NEEDS FIX for the same 締 attribution, the 縁取る okurigana split, the wording of
継 sense 1, five exclusions that rest on association only (緊 筋, 罰 犯, 緯 経
and 織, 綱 科) and a missing 縦 against 経 exclusion. The fixes (`cc286cc3`,
`4162ea2c`, `04900b9c`) were confirmed by fresh agents: Claude's first
confirmation found one quoted "bind" left on 締, GPT's first confirmation found
that 縛 was excluded from 緊 by association only. Both families confirmed the
final commit, and `origin/main` did not move, so there was nothing to merge.
The [closure record](n1-reviews/batch-148-closure/README.md) keeps the reports,
prompts, packets, dispositions and the limits.

Gates at the reviewed snapshot `04900b9c` pass: 439 host tests, validation,
lint (0 errors; 3 warnings on untouched Dictionary lines of the existing
articles 綱, 緯度 and 威張る), quiz safety, link plan, card Metadata entry ids,
manifest rebuild and budget. The reading-exposure audit reports no production,
padded-session or one-holder hit. It records nine latent collisions, readings
that other cards offer but no audited pool can draw: 締 むすぶ, 縁 よる, 縁 え,
縁 よし, 縛 いましめる, 縦 はなつ, 縦 ゆるす, 縦 よし and 繰 くり. Android JVM
tests were not run (no JDK), and no native or phone acceptance is claimed.


## Batch 147: published

Review-closed at `886671da` and published at `d93ff39a`. The
[Validate content run 44597887071](https://github.com/stop-cran/learning-japanese/actions/runs/44597887071)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,177 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-147-publication/provenance.json). Delivery is now
**467/1,228**, with **761 remaining**.

Fifteen absent frozen members: 瞬 瞳 矢 砕 礎 秀 秘 稚 稼 稿 穏 穴 笛 粋 糧
(rows 750–818), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No word
article is added: eighteen existing articles each gain one link to a new card.
Three existing cards (基 密 透) and three existing word articles (矢印 砕く
砕ける) also change in one remark each: a sentence that said the kanji had no
card here now links it or says it has one. `n1_linkplan.py verify` checks the
article links, and the author's `kanji_remarks.py` checks that these are the
only existing texts that change and that they change only in those remarks.
Cards whose senses overlap those of other cards keep each other out of their
meaning-quiz options where the Notes say so (瞬 against 瞳, 粋 against 秀, 穴
against 秘 among the new cards).

Eight cards quiz only their on reading (瞬 シュン, 礎 ソ, 秀 シュウ, 秘 ヒ,
稚 チ, 稿 コウ, 粋 スイ, 糧 リョウ) and seven only their kun reading (瞳 ひとみ,
矢 や, 砕 くだ.く, 稼 かせ.ぐ, 穏 おだ.やか, 穴 あな, 笛 ふえ), because the
other readings have no declaring word article yet; they are listed and
illustrated, not quizzed.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), reviewed
the frozen draft `6a2323e7` one after the other, each without seeing the
other's work. Both returned NEEDS FIX with minor findings. They independently
found three defects: the 秀 mnemonic put 禾 and 乃 side by side, the 粋 mnemonic
named a full 卒, and the 稚 okurigana split was wrong. Claude also found a
mnemonic that claimed a vertical stroke in 矢, two inexact quoted titles, and
over-broad exclusions on 矢 and 砕; GPT found that 穏和 was given the climate
sense that JMdict restricts to 温和, three exclusions that rest on opposition
or association (稚 熟, 糧 貯 and 備), and a missing 穴 against 秘 exclusion. The
fixes (`0df56686`, `99487bb5`) were confirmed by fresh agents; Claude's first
confirmation found one more omission (静穏 in the Daijisen examples of 穏),
fixed in `886671da`. Both families confirmed that final commit, and
`origin/main` did not move, so there was nothing to merge. The
[closure record](n1-reviews/batch-147-closure/README.md) keeps the reports,
prompts, packets, dispositions and the limits.

Gates at the reviewed snapshot `886671da` pass: 439 host tests, validation,
lint (0 errors; 2 warnings on untouched Dictionary lines of the existing
articles 瞳 and 透明), quiz safety, link plan, card Metadata entry ids,
manifest rebuild and budget. The reading-exposure audit reports no production,
padded-session or one-holder hit. It records seven latent collisions, readings
that other cards offer but no audited pool can draw: 矢 さ, 秀 ほ, 稚 わく,
稼 うえる, 穏 やすらか, 穴 しし and 笛 う. The older reading-options check
reports one problem, the 穏 prompt おだ.やか with やす.らか (held by 安) as a
fallback candidate; the three Starter distractors 木 田 花 fill every wrong
slot, so it cannot be drawn. Android JVM tests were not run (no JDK), and no
native or phone acceptance is claimed.

## Batch 146: published

Review-closed at `1c941a7a` and published at `e0fba3a1`. The
[Validate content run 44575726840](https://github.com/stop-cran/learning-japanese/actions/runs/44575726840)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,147 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-146-publication/provenance.json). Delivery is now
**452/1,228**, with **776 remaining**.

Fifteen absent frozen members: 煮 熟 牧 狂 狭 献 玄 環 甚 癖 益 盛 盾 眺 睡
(rows 672–747), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. 皇 (row 731) and 眼 (row 746) are skipped:
their only declaring articles, 天皇 and 眼鏡, align none of their KANJIDIC2
readings, so no reading could be quizzed. All fifteen pass, so none is set
aside. No word article is
added: twenty-three existing articles each gain one link to a new card. One
existing card also changes in one remark: the 潔 card said 癖 in 潔癖 had no card
here and now links 癖. `n1_linkplan.py verify` checks the article links, and
the author's `kanji_remarks.py` checks that 潔 is the only existing card that
changes and that it changes only in that remark. Cards whose senses overlap
those of other new cards keep each other out of their meaning-quiz options
(煮 with 熟); the same is done against existing cards where the Notes say so.
The [progress file](n1-sources/batch-146-progress.json) records the gates and
disclosed limits.

Eight cards quiz only their on reading (熟 ジュク, 牧 ボク, 献 ケン and コン,
玄 ゲン, 環 カン, 益 エキ, 盾 ジュン, 睡 スイ) and seven only their kun reading
(煮 に.る, 狂 くる.う, 狭 せま.い, 甚 はなは.だ, 癖 くせ, 盛 も.る and さか.る,
眺 なが.める), because the other readings have no declaring word article yet;
they are listed and illustrated, not quizzed. 献 and 玄 record the kun readings
たてまつ.る and くろ.い as source-only, and 狭 records the on reading コウ as
Kanjipedia-only. 睡る is, in JMdict, a written form of 眠る ねむる (with ねぶる an
obsolete kana usage), so 睡 has no word article of its own for its kun readings.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem (熟 こなし, こなす, こなれ, こなれる, じゅくす,
じゅくする and なれる; 牧 ぼくする; 狂 きょうする and ふれる; 狭 きょうさく,
せし and せに; 献 けんじる, けんずる, ささげる and まつる; 玄 げんそば; 甚 いたい
and いたく; 益 えきする; 睡 ねぶたい, ねぶり and ねぶる). On the first gate run,
a Starter practice session that also borrows one holder card could offer もり
for 盛 (from 森) because the original distractors 戦 式 店 held only one Starter
card; 盛 now uses the Starter cards 山 海 店, so the curated distractors fill
every slot and the random fallback never runs. 煮 and 熟 first excluded each
other; the exclusion now sits on 煮 only, the repository convention.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), reviewed
the frozen draft `38833c7f` one after the other, each without seeing the
other's work. Both returned NEEDS FIX with minor findings. Claude found the
wrong okurigana boundary of 甚だしい in 甚 (major), "source-only" wrongly
attached to the official readings ジン and ヘキ, 益体 and 煮凝り presented as
whole-word readings, loose 熟 and 玄 wording, imprecise sound-change statements
for 癖, 盛ん filed under さか.る, implementation jargon in four cards, and five
governance exclusions on 牧 that no displayed label supported; GPT found the
甚 and 癖 points and objected to the exclusions of 牛 馬 羊 on 牧. The first fix
(`5e61ef07`) changed nine cards. Later rounds, each checked by a fresh agent,
found one new inconsistency in 甚 (fixed in `872d6502`) and then moved the 牧
exclusion list through six states while the two families disagreed on 僧 and
坊: the five governance exclusions were restored (治 御 官 司 導), 牛 馬 羊 草
and 坊 were removed, 僧 was removed and then restored because Daijisen gives it
the general sense "clergy". The final list is 畜 養 育 農 野 僧 治 御 官 司 導 師;
exclusions are direct, symmetric and not transitive, and only remove options.
Both families confirmed the final commit `1c941a7a`, and `origin/main` did not
move, so there was nothing to merge. The
[closure record](n1-reviews/batch-146-closure/README.md) keeps the reports,
prompts, packets, dispositions, the full exclusion history and the limits.

Gates at the reviewed snapshot `1c941a7a` pass: 439 host tests, validation, lint (0 errors; 3
warnings on untouched, wrapped Dictionary lines of the existing articles 煮る,
矛盾 and 不潔), quiz safety, link plan, card Metadata entry ids, manifest
rebuild and budget. The reading-exposure audit reports no production,
padded-session or one-holder hit. It records ten latent collisions, counted per
quiz prompt (nine distinct card-and-reading pairs), readings that other cards
offer but no audited pool can draw: 牧 ま, まい and もく; 狂 ふれる; 狭 せ; 甚
じ and いたい; 益 よう; 盛 もり (for both prompts). Android JVM tests were not
run (no JDK), and no native or phone acceptance is claimed.

## Batch 145: published

Review-closed and published at `fc9715d4`. The
[Validate content run 44542347408](https://github.com/stop-cran/learning-japanese/actions/runs/44542347408)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,117 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-145-publication/provenance.json). Delivery is now
**437/1,228**, with **791 remaining**.

Fifteen absent frozen members: 湧 源 滅 滑 滞 漫 漬 潔 潜 澄 濁 瀬 災 炎 為
(rows 636–668), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No
word article is added: twenty existing articles each gain one link to a new
card, and the 湧く article also drops its remark that neither 湧 nor 涌 has a
card. Two existing cards also change in one remark each: the 渋 card said 滞
had no card here and now links 滞, and the 暑 card said there was no card for 炎
to exclude and now links 炎, noting that it mainly names fire but also means
blazing heat in 炎天 and 炎暑. `n1_linkplan.py verify` checks the article links and
the declared 湧く remark, and the author's `kanji_remarks.py` checks
that 渋 and 暑 are the only existing cards that change and that each changes
only in that remark. Cards whose senses overlap those of other new cards keep
each other out of their meaning-quiz options (湧 with 源, 滑 with 滞, 漫 with
滑, 漬 with 潜 and 潔 with 澄); the same is done against existing cards where
the Notes say so. The [progress file](n1-sources/batch-145-progress.json)
records the gates and disclosed limits.

Six cards quiz only their on reading (源 ゲン, 滅 メツ, 滞 タイ, 漫 マン, 潔 ケツ,
災 サイ) and nine only their kun reading (湧 わ.く, 滑 すべ.る, 漬 つ.ける, 潜
もぐ.る, 澄 す.む, 濁 にご.る, 瀬 せ, 炎 ほのお, 為 な.す), because the other
readings have no declaring word article yet; they are listed and illustrated,
not quizzed. 滅 also records the Kanjipedia-only reading ベツ, which 別 shares.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem (滅 めっす and めっする; 滑 ぬめり and ぬらつく; 滞
なずむ; 漫 みだり; 漬 ひたす and ひたる; 潜 かずく and かづく; 為 されつつある and される).
On the first gate runs, 別 offered the card-text reading べつ for the 滅 prompt,
and a Starter practice session could borrow one holder card for 滅, 漫 and 為
because the original distractors were not Starter cards. 滅, 漫, 澄 and 為 now
use the Starter cards 海 水 火, 海 水 日, 海 水 川 and 黒 魚 火, so the curated
distractors fill every slot and the random fallback never runs; the older
reading-options check still labels べつ and ばん HITs because it ignores filled
slots, as in earlier batches, and the exposure audit is authoritative.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), reviewed
the frozen draft `845aefbb` one after the other, each without seeing the
other's work. Both returned NEEDS FIX with minor findings only. Claude found
a wrong Daijisen reading for 漫 (すずろ, not すず), an inaccurate 暑 remark about
炎, the 浪漫 spelling, the 濁 ジョク wording, loose 為 wording and a missing
statement that the table gives 為 no kun reading, and wrong glosses or
headwords for 防災, 漬物 and 原潜, and Daijisen paraphrases in double quotes
(災, 為). GPT found the same 漫 and 暑 points, the stale remark in the 湧く
article, a false "small ん" in 漫, a wrong description of the 瀬 component and
raw dictionary codes in learner text. The first fix made those changes. A fresh
Claude agent checked it and found one new point: the paraphrase of Daijisen's
fourth ため sense in 為 ("acting for someone") should be a relation to someone,
as in 私のためには叔父にあたる. A second fix commit changed that line and one
connective in 為; a fresh Claude agent and a GPT agent then confirmed it with no
finding, one after the other. `origin/main` did not move, so there was nothing
to merge. The [closure record](n1-reviews/batch-145-closure/README.md) keeps the
reports, prompts, packets, dispositions and limits, including that the
confirmers were fresh agents and the two Claude confirmation rounds.

Gates at the reviewed snapshot `97168e79` pass: 439 host tests, validation, lint (0 errors; 5
warnings on untouched, wrapped Dictionary lines of the existing articles 不潔,
湧く, 潜る, 澄む and 蒸し暑い; the last is not modified and is linted only because the modified 暑 card declares it), quiz safety, link plan, card Metadata entry ids,
manifest rebuild and budget. The reading-exposure audit reports no production,
padded-session or one-holder hit. It records ten latent collisions, readings
that other cards offer but no audited pool can draw: 滅 べつ, 滑 かり, 漫 ばん,
澄 すみ and み, 瀬 せい, 炎 ぬく and もえる, 為 す and た. Android JVM tests were
not run (no JDK), and no native or phone acceptance is claimed.

## Batch 144: published

Review-closed and published at `21f31dbe`. The
[Validate content run 44515040324](https://github.com/stop-cran/learning-japanese/actions/runs/44515040324)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,087 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-144-publication/provenance.json). Delivery is now
**422/1,228**, with **806 remaining**.

Fifteen absent frozen members: 棋 棚 検 概 欄 歓 殊 殻 汁 沖 泡 泣 淡 渇 渋
(rows 558–631), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No
word article is added: eighteen existing articles each gain one link to a
new card. Two existing texts also change in one remark each: the 特殊 article
said 殊 had no card here and now links 殊, and the 討 card said 検 had no card
here and now links 検. `n1_linkplan.py verify` checks the article links and
the 特殊 edit, and the author's `kanji_remarks.py` checks that 討 is the only
existing card that changes and that it changes only in that remark. Cards
whose senses overlap those of existing cards keep each other out of their
meaning-quiz options (for example 検 with 査, 験, 診 and 調; 歓 with 喜, 愉 and
迎; 殊 with 特 and 珍; 汁 with 液 and 湯; 淡 with 薄 and 微; 渇 with 乾 and 干;
渋 with 苦 and 酸); no pair among the new cards is excluded. A few titles
share an English word with an existing title in another sense, such as 欄
"form field" and 体, 形 and 状 "form", 沖 "open sea" and 野 "open field", or 淡
"plain" and 原 "plain", and those cards stay ordinary wrong options for each
other. The [progress file](n1-sources/batch-144-progress.json) records the
gates and disclosed limits.

Eight cards quiz only their on reading (棋 キ, 検 ケン, 概 ガイ, 欄 ラン,
歓 カン, 殊 シュ, 淡 タン, 渋 ジュウ) and seven only their kun readings
(棚 たな, 殻 から, 汁 しる, 沖 おき, 泡 あわ, 泣 な.く, 渇 かわ.く), because the
other readings have no declaring word article yet; they are listed and
illustrated, not quizzed. A few readings rest on a single entry or an
alignment and say so on the card: 欄 てすり, 殻 コク and バイ, 沖 わく, 渋
シュウ and 泡 発泡 ぽう.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem: 検する けんする, 概して がいして, 殊な けな,
渇す かっす and 渇する かっする. On the first gate runs, the Daijisen-head
reading かい of 殻 was offered by 貝, and a Starter practice session could
borrow one holder card because the original distractors 段, 投 and 役 are not
Starter cards. 殻 now uses the Starter cards 休, 本 and 木, so the curated
distractors fill every slot and the random fallback never runs; the older
reading-options check still labels かい a HIT because it ignores filled
slots, as in earlier batches, and the exposure audit is authoritative.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), reviewed
the frozen draft `b073abd8` one after the other, each without seeing the
other's work. Both returned NEEDS FIX with minor findings only. Claude found
that 棚 said 氷棚 was the only JMdict ほう word (陸棚 りくほう exists) and
misread the Daijisen ▽ mark (it marks 店, not 棚), that 歓 put the look-alike
part of 権 on the wrong side, that 淡 called あわ a name-only reading, that the
rewritten 討 bullet kept a sentence without a referent, that 欄 misquoted the
おばしま gloss, and that 棋 ご and 沖 ちゅう.する were typed kun without saying
the other source files them under on. GPT found the 歓 and 棚 points too and
asked for the dense 殻, 汁 and 渋 reference paragraphs to be split. The first
fix made those changes; the 殻 distractors 休 本 木 stayed, because they are
Starter cards that fill every slot and keep 貝 かい undrawable. A fresh Claude
agent checked it and found two small points: 欄 called the table's bracketed
form a "compatibility form" where the other cards say "older form", and the
棚 JMdict entry 1551120 was missing from its Metadata line. A second fix
commit made both changes, and fresh agents of both families confirmed it with
no finding, one after the other. After review the owner's commit `7b48e5da`
(a wording change to the 手 card) reached `main`; it was merged without
touching any batch file, and a mechanical proof shows no overlap, so no
integration review was needed. The
[closure record](n1-reviews/batch-144-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits, including that the confirmers were
fresh agents and the two Claude confirmation rounds.

Gates at the merge `7059712f` pass: 439 host tests, validation, lint (0 errors; 3
warnings on untouched, wrapped Dictionary lines of the existing articles 戸棚,
淡水 and 特殊), quiz safety, link plan, card Metadata entry ids, manifest
rebuild and budget. The reading-exposure audit reports no production,
padded-session or one-holder hit and no drawable KANJIDIC2 name-only reading.
It records six latent collisions, readings that other cards offer but no
audited pool can draw: 欄 わく, 歓 ぶ (a KANJIDIC2 name reading), 殊 け, 殻
かい, 沖 とぶ and 沖 むなしい. Android JVM tests were not run (no JDK), and no
native or phone acceptance is claimed.

## Batch 143: published

Review-closed and published at `87742e2f`. The
[Validate content run 44490827250](https://github.com/stop-cran/learning-japanese/actions/runs/44490827250)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,057 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-143-publication/provenance.json). Delivery is now
**407/1,228**, with **821 remaining**.

Fifteen absent frozen members: 施 旋 旗 既 旦 旨 暑 暦 朗 条 架 柄 染 株 桜
(rows 483–550), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No
word article is added: seventeen existing articles each gain one link to a
new card. The existing article 西暦 also has one sentence that said 暦 had no
card here; it now links 暦 and drops that clause. `n1_linkplan.py verify`
checks the article links and that edit, and the author's `kanji_remarks.py`
checks that no existing card changes. Cards whose senses overlap those of
existing cards keep each other out of their meaning-quiz options (for example
施 with 与, 贈 and 給; 暑 with 夏 and 熱; 旋 with 回 and 転; 染 with 色); the
only pair among the new cards is 株 and 桜, listed on 株 only. Several
titles share an English word with an existing title in another sense, such as
施 "give" and 産, 暑 "season" and 春, 株 "plant" and 植, 桜 "tree" and 松, and
those cards stay ordinary wrong options for each other. The
[progress file](n1-sources/batch-143-progress.json) records the gates and
disclosed limits.

Eight cards quiz only their on reading and seven only their kun readings,
because the other readings have no declaring word article yet; common ones
such as 旗 キ, 旨 うま.い, 暑 ショ, 暦 こよみ, 条 すじ, 架 か.ける, 柄 つか and
染 そ.める are listed and illustrated, not quizzed.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem: 既に すんでに, 旦つく だんつく and 染みる じみる.
On the first gate run, the KANJIDIC2 name reading ら of 柄 could be drawn on the
がら prompt of a Starter practice session that borrows 等, because the third
curated distractor 札 is not a Starter card. 柄 now uses the Starter card 休
instead (木 本 休), so the curated distractors fill every slot and the random
fallback never runs.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), reviewed
the frozen draft `6b5934e7` one after the other, each without seeing the
other's work. Both returned NEEDS FIX with minor findings only. Claude found
that 既 and 朗 call the Joyo parenthesised form a compatibility ideograph when
it is the traditional (Kangxi dictionary) form, that 桜's whole-word caveat
covered 桜ん坊 and its ミザクラ was called a "mizaru cherry", that 染's 愛染
reads ゼン (an on reading outside the Joyo table) and not a whole-word reading,
that 旨味 is a separate JMdict entry, that 株's 守株 is 守 シュ + 株 シュ, that
旦's sentences were garbled, and that 柄 え and "pattern" were paired. It also
questioned 旗's title word "standard"; that point was declined, because the
curated distractors fill every slot and a title change reaches every linking
card. GPT found the 柄 pairing, the 旦つく label, the 蒸し暑い reading and the
exclusions 既 with 在, 存 and 有 and 旋 with 凱. The fix removed those four
exclusions and Notes sentences and made the wording changes, and a fresh
Claude agent checked it and found one more defect in unchanged text: 条彫り and
条播き read 条 as すじ, so the whole-word caveat belongs to 発条 ばね only.
That went into a second fix commit that replaced the first before any push,
and fresh agents of both families confirmed the final fix `9b8f50a8` with no
finding, one after the other. The
[closure record](n1-reviews/batch-143-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits, including that the confirmers were
fresh agents, the amended unpushed fix commit, a Claude audit flag for two
overlapping tool calls, and an author-written report path that does not match
one audit's allowed path.

Gates at `9b8f50a8` pass: 439 host tests, validation, lint (0 errors; 4
warnings on untouched, wrapped Dictionary lines of the existing articles 一旦,
凱旋, 蒸し暑い and 西暦), quiz safety, link plan, card Metadata entry ids,
manifest rebuild and budget. The reading-exposure audit reports no
production, padded-session or one-holder hit and no drawable KANJIDIC2
name-only reading. It records ten latent collisions (counted per quiz prompt,
seven distinct pairs), readings that other cards offer but no audited pool can
draw: the KANJIDIC2 name readings 旋 せ, 朗 あき and お, 柄 ら and 桜 さ, and the
card-text readings 柄 いきおい and つく. Android JVM tests were not run (no
JDK), and no native or phone acceptance is claimed.

## Batch 142: published

Review-closed and published at `4044f5d8`. The
[Validate content run 44475993403](https://github.com/stop-cran/learning-japanese/actions/runs/44475993403)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **9,027 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-142-publication/provenance.json). Delivery is now
**392/1,228**, with **836 remaining**.

Fifteen absent frozen members: 挙 振 挿 掌 推 描 提 揮 揺 操 故 敵 斉 斎 斜
(rows 431–479), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No
word article is added: twenty-four existing articles each gain one link to a
new card. The Notes remark of the existing 仮 card that said 振 and 遣 had no
cards now links 振 and names only 遣. `n1_linkplan.py verify` checks the
article links, and the author's `kanji_remarks.py` checks that no other
existing card changes and that 仮 changes only by its declared edit. Eight
pairs of new cards whose senses overlap, 挙 and 推, 挙 and 提, 推 and 提, 振
and 揺, 振 and 揮, 掌 and 揮, 掌 and 操, and 揮 and 操, keep each other out of
their meaning-quiz options; each pair is listed on one card only. Six cards
whose titles share an English word with an existing title in another sense,
such as 振 "wave" and 波 "wave; billow," keep that card as an ordinary wrong
option and separate the two senses in a Notes bullet. The
[progress file](n1-sources/batch-142-progress.json) records the gates and
disclosed limits.

Nine cards quiz only their on reading and six only their kun readings,
because the other readings have no declaring word article yet; common ones
such as 挙 キョ, 振 シン, 推 お.す, 描 ビョウ, 提 さ.げる, 揺 ヨウ, 操 あやつ.る,
故 ゆえ, 敵 かたき and 斜 シャ are listed and illustrated, not quizzed.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem, such as 振とう しんとう, 挿げる すげる, 掌る
つかさどる, 提げる ひっさげる and 斜め なのめ. On the first gate run, two
attested readings could be drawn in a Starter practice session that borrows
one holder card: よる, the old verb ▽揺る, on the 揺 ゆ.れる prompt, and い, the
▽斎 prefix, on the 斎 サイ prompt. Under the batch 136 rule, each of the two
cards now has three curated Starter-card distractors whose readings are not
the card's own and are distinct, 入 見 休 for 揺 and 海 毎 買 for 斎, so they
fill every slot and the random fallback never runs. They are not look-alikes;
the look-alikes stay in Notes, which name the three cards and what links them
to the card. On 故 コ the curated card 攻 offers only こう, which the quiz
skips as a long-vowel variant of the answer, so the random fallback fills one
slot.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol), reviewed
the frozen draft `9d393a8f` one after the other, each without seeing the
other's work. Both returned NEEDS FIX with minor findings only. Claude found
that the meaning-quiz distractors of 揺 and 斎 are unrelated Starter kanji,
which the collection convention allows and the cards' Notes disclose, so that
point was declined, and that 斎's summary of Daijisen さい omitted the pen
names. GPT found that 提's チョウ row claimed no source assigns the reading to
提 alone, that 斎.md said 斎宮 is not split between the kanji, that 揺's 缶-like
part has five strokes where 缶 has six, and that three cards had long
single-paragraph passages. Fix `3a0399bd` rewrote the 提 row on Daijisen's
▽提▽灯 and its 唐音 label, gave 斎宮 the reading いつき の みや, said that 揺's
shape has one stroke fewer than 缶, split the paragraphs of 斎, 斉 and 揺,
added the pen-name use of 斎 and cited JMdict 2751570 on 描. A fresh agent of
each family confirmed it with no finding, one after the other (Claude's two
optional notes are deferred or are checker-output quirks). The
[closure record](n1-reviews/batch-142-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits, including that the confirmers were
fresh agents, a Claude audit flag for two overlapping tool calls and, for both
initial runs, a recursive listing of the packet and a read of the prompt file.

Gates at `3a0399bd` pass: 439 host tests, validation, lint (0 errors; 6
warnings on untouched, wrapped Dictionary lines of the existing articles 一斉,
体操, 振り仮名, 振舞う, 斜 and 平仮名), quiz safety, link plan, card Metadata
entry ids, manifest rebuild and budget. The reading-exposure audit reports no
production, padded-session or one-holder hit and no drawable KANJIDIC2
name-only reading. It records twelve latent collisions, readings that other
cards offer but no audited pool can draw, such as 揺 よる, 斎 い and the
KANJIDIC2 name readings 挙 たか, 振 ふり and 斎 いつ. The older reading-options
check still lists the 斎 い HIT, because it ignores slots that curated
distractors fill; its simulation drew only curated readings. Android JVM
tests were not run (no JDK), and no native or phone acceptance is claimed.

## Batch 141: published

Review-closed and published at `1889f1d5`. The
[Validate content run 44407220540](https://github.com/stop-cran/learning-japanese/actions/runs/44407220540)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **8,997 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-141-publication/provenance.json). The shared ZIP
verifier first rejected the manifest, because since the Momotaro pilot
`tools/build_manifest.py` publishes a reading map that the verifier did not
build; it now builds the manifest the same way. Delivery is now
**377/1,228**, with **851 remaining**.

Fifteen absent frozen members: 悔 悟 惑 惜 愉 慎 慮 慰 憧 憩 懐 懸 扇 抽 拡
(rows 365–426), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No
word article is added: twenty-one existing articles each gain one link to a
new card. The Notes remark of the existing 張 card that said 緊 and 拡 had no
cards now names only 緊. `n1_linkplan.py verify` checks the article links,
and the author's `kanji_remarks.py` checks that no other existing card
changes and that 張 changes only by its declared edit. Seven pairs of new
cards whose senses overlap, 悔 and 惜, 惜 and 懐, 愉 and 慰, 慎 and 慮, 慮 and
懸, 慰 and 憩, and 憧 and 懐, keep each other out of their meaning-quiz
options. The [progress file](n1-sources/batch-141-progress.json) records the
gates and disclosed limits.

Ten cards quiz only their on reading and five only their kun readings,
because the other readings have no declaring word article yet; common ones
such as 悔 カイ, 惜 セキ and お.しむ, 慎 つつし.む, 慰 イ, 憩 いこ.い, 懐 カイ
and ふところ, 懸 か.ける, 扇 おうぎ and 拡 ひろ.げる are listed and
illustrated, not quizzed. The declaring article 扇ぐ reads 扇 as あお, which is
not a KANJIDIC2 reading, so it is not quizzed either.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem, such as 慮る おもんばかる, 懐しい ゆかしい, 懸る,
扇ぐ and 抽んでる. No attested reading can be drawn as a wrong option, so no
card needs distractors chosen to fill every slot. On four prompts, 慮 リョ,
慰 なぐさ.める, 憧 あこが.れる and 懐 なつ.かしい, one curated card has no reading
of the prompt's type, so the random fallback fills one slot.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol),
reviewed the frozen draft `a92d134a` one after the other, each without seeing
the other's work. Both returned NEEDS FIX. Both found that 悔しい and 悔やむ
still said there was no 悔 card, beside the new link to it (Claude: moderate;
GPT: minor). Claude also found that 抽's ひき- row was illustrated with
抽き出し, where 抽 writes only ひ. Fix `65b47299` deleted the two sentences,
declared as remark edits, and used 抽斗 for the ひき- row, split as 抽 ひき
and 斗 だし; it also applied optional points: 張's Notes name 拡 as the other
kanji in 拡張, 懸 mentions the reading けんねん of 懸念, and the long reference
bullets of 懐 and 扇 are split. In the first confirmation round both
reviewers independently found that the split gives 斗 a reading だし it does
not have, and both pointed out that JMdict marks けんねん as irregular kana.
Fix `094a1649` uses the search-only spelling 抽出し for the ひき- row, calls
抽斗 a reading of the whole word (KANJIDIC2 gives 斗 no だし), and labels
けんねん as irregular. Both reviewers confirmed it with no finding; Claude's
two wording nits on 抽 are deferred. The
[closure record](n1-reviews/batch-141-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits, including that the two
confirmations of each round ran at the same time.

Gates at `094a1649` pass: 436 host tests, validation, lint (0 errors; 2
warnings on untouched, wrapped Dictionary lines of the existing articles
扇風機 and 威張る), quiz safety, link plan, manifest rebuild and budget. The
reading-exposure audit reports no production, padded-session or one-holder
hit and no drawable KANJIDIC2 name-only reading. It records five latent
collisions, readings that other cards offer but no audited pool can draw: 悔
け on both kun prompts (the ケ of 懺悔, from Kanjipedia and Daijisen) and the
KANJIDIC2 name readings 慎 みつ, 懐 かね and 扇 おう. Android JVM tests were not
run (no JDK), and no native or phone acceptance is claimed.

Main had meanwhile gained the N5 Momotaro reading pilot (`ddc7da27`). The
non-rewriting merge `a366ac8a` regenerates `manifest.json`, the only
conflict; its [merge proof](n1-reviews/batch-141-closure/integration/merge-proof.json)
shows that every other path equals one parent and that main touches no batch
file, link target or mention, so no integration review was needed. On the
merged tree, 439 host tests, validation, lint, the manifest rebuild, the
budget and every batch audit pass, the audits unchanged from `094a1649`.

## Batch 140: published

Review-closed and published at `fe70abbf`. The
[Validate content run 44382086589](https://github.com/stop-cran/learning-japanese/actions/runs/44382086589)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **8,966 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-140-publication/provenance.json). Delivery is now
**362/1,228**, with **866 remaining**.

Fifteen absent frozen members: 嵐 巣 帳 幕 幣 序 弁 往 径 徐 従 徴 志 怠 恨
(rows 291–360), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. 従,
deferred in batch 111 because no existing article used its reading ジュウ,
passes under this rule because 従う and 従って use したが.う. No word article
is added: twenty-three existing articles each gain one link to a new card.
半径 and 往復 also lose a sentence that said 径 or 往 had no card, and the
Notes bullet of the existing 慢 card that said 怠 and 緩 had no cards now
names only 緩. `n1_linkplan.py verify` checks the two article edits as
declared remark edits, and the author's `kanji_remarks.py` checks that no
other existing card changes and that 慢 changes only by its declared edit.
The [progress file](n1-sources/batch-140-progress.json) records the gates and
disclosed limits.

Ten cards quiz on readings only and five quiz kun readings only, because the
other readings have no declaring word article yet; common ones such as 巣
ソウ, 幕 バク, 従 ジュウ and したが.える, 志 こころざし, 怠 タイ and 恨
うら.めしい are listed and illustrated, not quizzed. JMdict marks the いとこ of
従兄弟 and 従姉妹 as gikun, so it is not quizzed either.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem, such as 帳つけ, 幕にする, 弁じる, 徐に, 従たる,
徴する and 怠い. With tag-similar distractors, the audit found that Starter
sessions could offer まい, a reading of 毎, 米, 枚, 妹 and 埋, on 幣's ヘイ
prompt; JMdict (2789910) and Daijisen both give まい for 幣. 幣 now takes
three Starter-card distractors whose readings are not its own (中 南 雨 since
the review fix), so curated options fill every slot; the shape look-alikes
常, 帯 and 希 stay in its Notes.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol),
reviewed the frozen draft `28831314` one after the other, each without seeing
the other's work. Both returned NEEDS FIX for minor points only. Claude found
three quiz-option points: 幣's distractors 中 and 内 have overlapping titles,
"middle, inside" and "within, inner"; the titles of 徴 and 署 both begin with
"sign"; and 帳 and 幕 share a curtain sense but did not exclude each other.
GPT found that 幕 and 徐 quoted two explanatory paraphrases, "covering cloth"
and "slow, unhurried", as if they were source glosses, and that 弁 and 従 put
long lists of dictionary senses before their reading tables. Fix `1b24a5f9`
changed eight cards. 幣 replaces 内 with 雨; Claude's suggested 常, 帯 and 希
are not Starter cards, and the audit of a local version that used them found
that a Starter session could then offer まい. 徴 excludes 署 and 帳 excludes 幕.
The two paraphrases are no longer quoted. 弁 and 従 each sum up their senses
in one paragraph and keep the full list in a reference bullet at the end of
the Notes. The fix also applied five optional points: 径's example 小径, 幣's
rare readings ぜに and にきて, the bento sense in 弁's title, the word 弁護士
and the link between 徐ろに and KANJIDIC2's おもむ.ろに. Both reviewers
confirmed the fix; neither left a finding. The
[closure record](n1-reviews/batch-140-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits.

Gates at `1b24a5f9` pass: 436 host tests, validation, lint (0 errors; 4
warnings on untouched Dictionary lines of existing articles), quiz safety,
link plan, manifest rebuild and budget. The reading-exposure audit reports
no production, padded-session or one-holder hit and no drawable KANJIDIC2
name-only reading. It records four latent collisions, readings that other
cards offer but no audited pool can draw: 幣 まい, 弁 とく, 従 ひろい and the
KANJIDIC2 name reading 志 じん. The older reading-options check still lists
まい for 幣, because it ignores slots that curated distractors fill; its
simulation drew only curated readings. Android JVM tests were not run (no
JDK), and no native or phone acceptance is claimed.

## Batch 139: published

Review-closed and published at `e62eee92`. The
[Validate content run 44347453271](https://github.com/stop-cran/learning-japanese/actions/runs/44347453271)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **8,936 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-139-publication/provenance.json). Delivery is now
**347/1,228**, with **881 remaining**.

Fifteen absent frozen members: 嫁 嬢 宗 宜 宣 宴 寂 密 審 尋 屈 属 岬 峠 崩
(rows 237–290), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No
word article is added: twenty existing articles each gain one link to a new
card. Four of them also lose a sentence that said a kanji had no card: 宴会,
崩す and 崩れる drop it, and 附属 now says only that 附 has no card yet.
`n1_linkplan.py verify` checks these as declared remark edits, and the
author's `kanji_remarks.py` checks that no existing card changes. The
[progress file](n1-sources/batch-139-progress.json) records the gates and
disclosed limits.

Eight cards quiz on readings only and seven quiz kun readings only, because
the other readings have no declaring word article yet; common ones such as
嫁 とつ.ぐ, 宗 むね, 寂 ジャク and セキ, 尋 ジン and 崩 ホウ are listed and
illustrated, not quizzed.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the readings of JMdict kanji-plus-okurigana headwords whose
stem is not a card kun stem, such as 嫁す, 嬢さん, 宜う, 宣する, 屈する,
属する and 崩ずる. With tag-similar distractors, the audit found that Starter
sessions could offer 先's さき on 岬's みさき prompt; Daijisen and JMdict both
give さき for 岬. 岬 now takes three Starter-card distractors whose readings
are not its own (山 田 中), so curated options fill every slot. Quiz
exclusions could not fix this, because they apply to meaning quizzes only.
The draft audits left out two Daijisen character-entry kun readings, 宗
たっと.ぶ and 宣 の.る; the corrected audits add them and change no hit or
collision count.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol),
reviewed the frozen draft `a47efe9a` one after the other, each without seeing
the other's work. GPT returned NEEDS FIX for one minor defect: 峠 excluded 通
and 経, which share only the English word "pass" with it. Claude passed the
batch with two minor source points: 宣 did not give JMdict's note that
のたまう was originally respectful and is now often used sarcastically, and
嫁 did not say that JMdict marks its sense "wife" as Kansai dialect. Fix
`3b6f9727` changed four cards and one word article: it removed both 峠
exclusions and added a bullet separating a mountain pass from the verbs 通る
and 経る, added the two notes, and applied three of Claude's optional points:
嬢's related forms お嬢様, 嬢ちゃん and 嬢さん, 宣's Daijisen kun readings
with 宣べ伝える, and a full stop in 宴会's reading line. GPT then found that
the new 嬢 bullet shortened JMdict's gloss of 嬢さん, which Claude had also
noted as optional. Fix `f1b2bdb8` quotes the gloss in full, and both
reviewers confirmed it; neither left a finding. The
[closure record](n1-reviews/batch-139-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits.

Gates at `f1b2bdb8` pass: 436 host tests, validation, lint (0 errors; 2
warnings on untouched Dictionary lines of existing articles), quiz safety,
link plan, manifest rebuild and budget. The corrected reading-exposure audit
reports no production, padded-session or one-holder hit apart from one
disclosed KANJIDIC2 name-only reading: 宗 し on the シュウ prompt in the N1
and All stacks, through the curated distractor 示. It records eleven latent
collisions, readings that other cards offer but no audited pool can draw.
The older reading-options check still lists さき for 岬, because it ignores
slots that curated distractors fill; its simulation drew only curated
readings. Android JVM tests were not run (no JDK), and no native or phone
acceptance is claimed.

## Batch 138: published

Review-closed and published at `a2a0f3df`. The
[Validate content run 44309389145](https://github.com/stop-cran/learning-japanese/actions/runs/44309389145)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **8,906 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-138-publication/provenance.json). Delivery is now
**332/1,228**, with **896 remaining**.

Fifteen absent frozen members: 噴 垂 垣 執 堅 塊 墨 壁 壊 奏 契 奨 奪 妨 威
(rows 174–230), the next fifteen under the selection rule announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084)
and first applied in batch 137. All fifteen pass, so none is set aside. No
word article is added: seventeen existing articles each gain one link to a
new card. The 張 card's sentence that said 威 had no card now links 威 with
its title. `n1_linkplan.py verify` checks word articles only, so the
author's `kanji_remarks.py` checks that this is the only edit to an existing
card. The [progress file](n1-sources/batch-138-progress.json) records the
gates and disclosed limits.

Seven cards quiz on readings only and eight quiz kun readings only, because
the other readings have no declaring word article yet; common ones such as
堅 ケン, 壁 ヘキ, 奪 ダツ and 奏 かな.でる are listed and illustrated, not
quizzed.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the JMdict kanji-plus-okurigana headwords 垂げ さげ, 垂れ
しだれ and だれ, 垂れる しだれる, 垂んとす, 執よう, 壊つ, 奏す, 奏する and
奪る. With tag-similar distractors, the audit found that Starter sessions
could offer Kanjipedia's 外 readings ホン for 噴 and ケツ for 契. Both cards
now take three Starter-card distractors whose readings are not their own
(口 古 買 and 大 天 分), so curated options fill every slot. A second
`--extra` for the same kanji first replaced the earlier one in the author's
audit tools instead of adding to it, so the draft audits never checked eight
extra readings of 垂, 執, 壊 and 奏. The tools now add, the gate runner passes
one merged `--extra` per kanji, and the corrected audits change no card.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol),
reviewed the frozen draft `b6020f9e` one after the other, each without seeing
the other's work, and both returned NEEDS FIX for minor defects. GPT found
two missing direct exclusions, 垣–壁 and 奪–魅. Claude found four wording
points: 堅 did not say JMdict's かたい entry also lists 緊い, 契 did not name
Kanjipedia's outside readings キツ and ケツ, 妨 gave only one of Daijisen's
two examples, and 壊's mnemonic misdescribed the lower right. Fix `acf7297e`
changed ten cards: it added both exclusions and 塊–組, which the author
found, rewrote the four points (契 names キツ and ケツ but not Claude's セツ,
which is the reading of a Daijisen proper-name headword), and applied four of
Claude's optional points: 威's frame strokes, 威張る's on reading い,
執り行う and 功を奏する. Both reviewers confirmed it, and fix `3158b2b9`
wrote 契闊's reading in hiragana, Claude's only optional point. Because the
corrected audits replaced those in the earlier packets, both reviewers also
confirmed fix 2 with them; neither left a finding. The
[closure record](n1-reviews/batch-138-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits.

Gates at `3158b2b9` pass: 436 host tests, validation, lint (0 errors; 3
warnings on untouched Dictionary lines of existing articles), quiz safety,
link plan, manifest rebuild and budget. The corrected reading-exposure audit
reports no production, padded-session or one-holder hit apart from one
disclosed KANJIDIC2 name-only reading: 執 し on the シツ prompt in a Starter
session. It records nine latent collisions, readings that other cards offer
but no audited pool can draw; the ninth, 壊 やぶれる, was hidden by the
`--extra` defect. The older reading-options check still lists ほん for 噴 and
けつ for 契, because it ignores slots that curated distractors fill; its
simulation drew only curated readings. Android JVM tests were not run (no
JDK), and no native or phone acceptance is claimed.

## Batch 137: published

Review-closed and published at `c1d2e3a7`. The
[Validate content run 44279660858](https://github.com/stop-cran/learning-japanese/actions/runs/44279660858)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **8,876 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-137-publication/provenance.json). Delivery is now
**317/1,228**, with **911 remaining**.

Fifteen absent frozen members: 丁 井 仰 但 傑 傷 僕 卸 司 吐 呂 哀 哲 唯 善
(rows 1–164). From this batch on, as announced on
[issue 60](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-6971336084),
a batch takes the next fifteen, in source-row order, of the 271 absent rows
at least one of whose KANJIDIC2 readings is used by an existing word article
that declares the kanji. A card quizzes each reading that a declaring word
article uses, unless the pinned JMdict marks the spelling as ateji or the
reading as gikun; name-only readings are never quizzed, and a reading type
with no such reading gets an empty quizzed list. All fifteen pass, so none
is set aside. No word article is added: twenty-one existing articles each
gain one link to a new card. Three sentences that said there was no 丁, 傷
or 呂 card are updated: 寧 and 敷 now link the new cards, and 火傷 drops the
sentence. The [progress file](n1-sources/batch-137-progress.json) records
the gates and disclosed limits.

Nine cards quiz on readings only and six quiz kun readings only, because the
other readings have no declaring word article yet; common ones such as 傷
ショウ, 哀 アイ and 善 よ.い are listed and illustrated, not quizzed. 火傷
やけど is gikun in the pinned JMdict, so it does not support a 傷 reading.
Daijisen labels the ロ of 語呂 and 風呂 as 当て字, but the pinned JMdict does
not mark those spellings ateji and the Joyo table lists 風呂 under ロ, so 呂
quizzes ロ.

The readings passed to the exposure audit with `--extra` follow the standing
steps: Kanjipedia 外 readings, Daijisen character-entry kun readings and ▽
headwords, and the JMdict kanji-plus-okurigana headwords 仰く, 仰ける, 吐かす,
哀れ あはれ, 善い えい and 善し えし. No distractor change was needed.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol),
reviewed the frozen draft `d3c7394d` one after the other, each without seeing
the other's work, and both returned NEEDS FIX for minor defects. Both found
16 quoted card titles in ten cards that had lost the space after a comma. GPT
also found that 仰's example 仰山 lacked JMdict's Kansai-dialect label on its
"a lot" sense. Claude also raised optional source points. Fix `2bc8e9b1`
copied each quoted title from its linked card and added the Kansai label;
from the optional points, 丁 now says よほろ appears in JMdict only as
つかえのよほろ, an archaic reading of 仕丁, 傑作's second sense is labelled
jocular and dated, 卸下 is labelled a military term, and 卸 words Daijisen's
おろし definition more closely. Claude confirmed it with one optional point:
丁's Metadata line lacked 仕丁 (2829360). Fix `48332d32` added it and the
missing ids of 当て字 on 呂 and 唯々 and 諾々 on 唯. Claude confirmed fix 2,
and GPT confirmed both fixes; neither left a finding. The
[closure record](n1-reviews/batch-137-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits.

Gates at `48332d32` pass: 436 host tests, validation, lint (0 errors; 4
warnings on untouched Dictionary lines of existing articles), quiz safety,
reading options, link plan, manifest rebuild and budget. The reading-exposure
audit reports no production, padded-session or one-holder hit apart from one
disclosed KANJIDIC2 name-only reading: 唯 ゆ on the ユイ prompt in a Starter
session that also borrows 油 or 輸. Android JVM tests were not run (no JDK),
and no native or phone acceptance is claimed.

## Batch 136: published

Review-closed and published at `1e91700e`. The
[Validate content run 44251166449](https://github.com/stop-cran/learning-japanese/actions/runs/44251166449)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **8,846 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-136-publication/provenance.json). Delivery is now
**302/1,228**, with **926 remaining**.

Fifteen absent frozen members: 炊 焦 異 端 筋 粗 納 脱 膨 致 請 透 鉢 隔 駄
(rows 666–1198). They are the remaining fifteen of the thirty absent rows
whose existing declaring word articles already cover an on-reading and,
where one exists, a kun-reading; batch 135 took the first fifteen, so this
selection is exhausted after this batch. Thirty-four existing word articles
each gain one link to a new card, and no word article is added. The only
other article text change is the removal, after review, of a stale sentence
in 透明 that said there was no 透 card. The [progress file](n1-sources/batch-136-progress.json)
records the gates and disclosed limits. 納's only quizzed on reading is ナッ,
from 納得, because no word article uses ノウ yet; 駄 quizzes only タ, from
下駄, because its only ダ word, 無駄, is an ateji spelling. Both cards say so.

This is the first batch drafted under the standing steps above. The readings
passed to the exposure audit with `--extra` are the Kanjipedia 外 readings,
the kun readings of the Digital Daijisen character entries, the Daijisen
headwords marked ▽ for these kanji, and JMdict 2863007 脱る とる; a scan of
JMdict kanji-plus-okurigana headwords found no further reading stem. In the
first draft, a Starter session that also borrows one holder card could offer
とる on 脱 (from 取, 捕, 採 or 撮) and おこす on 致 (from 起). 脱 now has
the curated distractors 飲 読 聞 and 致 has 話 買 学; each set fills all three
slots, and both cards name the readings and the chosen cards. The older
reading-options check still labels 端 はじめ and 致 おこす because it ignores
filled slots; both prompts are filled by curated distractors.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol),
reviewed the frozen draft `420a6669` one after the other, each without seeing
the other's work, and both returned NEEDS FIX for minor defects. Both found
that 炊 presented the "boil" sense of 炊く as general Japanese, although
JMdict marks it as Kansai dialect. GPT also found that 請 placed the 青 of
静 on the right, where 静 has it on the left, and that 透明 still said there
was no 透 card. Claude also raised optional source and wording points. Fix
`7a525b06` changed 炊 (which now names standard 煮る), 請, 透明, and, from
Claude's points, added the Daijisen kun readings 端 はした and 駄 においうま,
a kana-spelling note on 粗 and the full 雑炊 gloss. Both reviewers then
returned CONFIRMED with no findings. The
[closure record](n1-reviews/batch-136-closure/README.md) keeps the reports,
prompts, packets, dispositions and limits, including a unit-test excerpt in
the confirmation packets that lost its final OK line.

Gates at `7a525b06` pass: 436 host tests, validation, lint (0 errors; 8
warnings on untouched Dictionary lines of existing articles), quiz safety,
manifest rebuild and budget. The reading-exposure audit reports no
production, padded-session or one-holder hit apart from two disclosed
KANJIDIC2 name-only readings: 炊 い on the スイ prompt in the N1 and All
stacks, and 納 ろ in a Starter session that also borrows 路. Android JVM
tests were not run (no JDK), and no native or phone acceptance is claimed.

## Batch 135: published

Review-closed and published at `7630757f`. The
[Validate content run 44203191487](https://github.com/stop-cran/learning-japanese/actions/runs/44203191487)
passed on that exact commit, and its GitHub ZIP matches the local runtime:
all **8,816 runtime hashes**, the manifest and the exported tree. See the
[receipt](n1-reviews/batch-135-publication/provenance.json). Delivery is now
**287/1,228**, with **941 remaining**.

Fifteen absent frozen members: 博 厳 及 姿 履 巡 弾 彫 恵 憶 我 揚 救 暇 模
(rows 129–577). They are the first fifteen, in source-row order, of the
thirty absent rows whose existing declaring word articles already cover an
on-reading and, where one exists, a kun-reading. Thirty-two existing word
articles each gain one link to a new card; no other article text changes and
no word article is added. The [progress file](n1-sources/batch-135-progress.json)
records the gates and disclosed limits. The quizzed 履 reading リ rests on
草履, which the Joyo table lists in its appendix of words hard to show
character by character; the card says so.

Two reviewer agents, Claude (claude-opus-5.5) and GPT (gpt-6.1-sol),
reviewed the frozen draft `163b384e` one after the other, each without seeing
the other's work, and both returned NEEDS FIX. Both found that the 博
mnemonic added a dot that 甫 already has. Claude also found that 憶
misdescribed 臆測 against the Joyo table. GPT also found a dense sense
paragraph on 弾 and two major quiz defects: 救 could offer グ as a wrong
answer to キュウ, and 巡's fallback could offer まわる to めぐる. Kanjipedia
lists both readings outside the official table. Fix `2ef25d33` changed nine
cards. Claude confirmed it. GPT found one more major defect: a padded Starter
session could offer える, which Daijisen gives for 彫る, as a wrong answer on
彫. Fix `fb236071` gave 彫 three curated distractors (円 高 見) that fill
every slot, and applied Claude's three optional wording points, one of which
replaced a 巡 distractor. Both reviewers then returned CONFIRMED with no
findings. The [closure record](n1-reviews/batch-135-closure/README.md) keeps
the reports, prompts, packets, dispositions and limits, including one pair
of parallel tool calls in Claude's first confirmation.

Gates at `fb236071` pass: 436 host tests, validation, lint (0 errors; 7
warnings on untouched Dictionary lines of existing articles), quiz safety,
manifest rebuild and budget. The reading-exposure audit reports no
production, padded-session or one-holder hit apart from three disclosed
KANJIDIC2 name-only readings. Android JVM tests were not run (no JDK), and no
native or phone acceptance is claimed.

## Batch 134: published

Review-closed and published at `2cdae679`; see the
[closure](n1-reviews/batch-134-closure/resolution.json) and the
[receipt](n1-reviews/batch-134-publication/provenance.json). The rest of this
section is the pre-review draft record.

紫 is a missing frozen member (row 831). Existing N2 紫 supports the
むらさき practice reading and gains one reciprocal introductory wrapper;
no prose exception is needed. Complete KANJIDIC2 readings remain distinct
from supported practice. The [source packet](n1-sources/batch-134/selection.json)
retains full applicable families, supplemental character records, complete
baseline scan rows and finite two-direction comparison dispositions.
Direct precautions protect broad labels, not universal synonyms or
transitive groups.

Published delivery remains **271/1,228**, with **957 remaining**. This
single local draft is not delivery or independent review. It was split for
reviewability of the native secondary senses, historical reading and
conflicting source stroke counts, not because of a fixed batch quota.
Full external captures remain local and are bound by hashes; excerpts are
bounded and attributed. Source-only/name/historical reading keys were
included in a bounded host check, not promoted to ordinary practice readings.
The host check, font cmaps and stroke metadata are not native/device,
visual fallback, whole-set or publication acceptance.

## Batch 133: local unreviewed authoring candidate

琴・鉛・滝 are missing frozen members (rows 707, 1120 and 643).
Existing N2 琴・滝 and N5 鉛筆 support こと・たき and エン practice;
each gains exactly one reciprocal wrapper, without a prose exception.
Complete ordered KANJIDIC2 inventories remain separate from practice.
The [source packet](n1-sources/batch-133/selection.json) preserves full
applicable families, supplemental character/native senses, actual baseline
scan rows and finite two-direction pair dispositions. Direct precautions
protect unresolved broad labels, not universal synonymy or transitive groups.

Published delivery remains **268/1,228**, with **960 remaining**.
These three local drafts are not delivery. A five-member source packet was
split before authoring because its 1,097 families and 146 comparison cards
exceeded a practical single review context. All original packets remain local.
The bounded host checks, exact source bindings and font cmaps do not establish
independent linguistic review, arbitrary/custom or multiple-borrow pools,
Kotlin/native/device, rendered fallback, whole-set or publication acceptance.

## Batch 132: local unreviewed authoring candidate

墓 is a missing frozen member (row 197). The existing N3 article 墓
supports はか practice and gains one reciprocal wrapper; no prose exception
is needed. The complete ordered source readings remain separate from practice.
The [source packet](n1-sources/batch-132/selection.json) retains complete
applicable dictionary records, the baseline scan and six bidirectional
pair dispositions. The direct 埋 and 石 precautions are conservative
broad-label protections, not claims that every burial or stone is a grave.

Published delivery remains **267/1,228**, with **961 remaining**; this
local draft is not delivery. The bounded host reading model found no
N1/All or Starter-plus-target hits but found three latent smaller-pool
collisions, including a drawable つか when Starter also borrows 束.
That and the recorded source and font limitations are not independent
review, arbitrary-pool, native/device, visual or publication acceptance.

## Batch 131 reconciliation 001: bounded direct precautions

The local revision of candidate 1359b467 appends nine direct precautions on
霜 and seven on 衛, with qualified additive Notes. 羊, all ordered reading
metadata and practice choices, four support wrappers and stroke data stay
unchanged. The [neutral addendum](n1-sources/batch-131-reconciliation/pair-dispositions-001.json)
retains all 13 comparison questions and both displayed-answer directions:
twelve receive qualified precautions; 霜/冴 retains a bounded non-collision
without denying 冴's older cold/freezing senses.

The packet adds 78 complete narrowly queried JMdict families, 19 complete
character records and 17 actual comparison copies. Complete external source
captures remain local with exact bindings; historical jargon, image gaps,
compound-allocation uncertainty and non-transitive guard limits remain
explicit. Original evidence and progress are historical, not overwritten.
Separate family-isolated author responses await independent confirmations.
The [revision ledger](n1-sources/batch-131-progress-reconciliation-001.json)
does not increment published delivery: **264/1,228**, **964 remaining**.
Local host checks are not native/device, whole-set or publication acceptance.

## Batch 131: local unreviewed authoring candidate

衛・羊・霜 are three missing frozen members (rows 977, 870 and 1174).
Existing 自衛・衛星, 羊毛 and 霜 support selected エイ・ヨウ・しも
practice. Exactly four reciprocal wrappers are added, with no prose
exception; complete ordered source readings remain separate from practice.

The [source packet](n1-sources/batch-131/selection.json) preserves the
original 6da1184b survey and scans. A [separate adaptation binding](n1-sources/batch-131/base-adaptation.json)
verifies their unchanged baseline cards at cb0f5581, including preservation
of the intervening word-only work. The final union contains 874 complete
JMdict families, 182 complete character records, 179 comparison copies,
all 1,254 baseline rows per member and 195 finite bidirectional pair rows.
Historical/native/name evidence, secondary senses and source discrepancies
remain qualified, not discarded or made universally interchangeable.

Actual Starter reading collisions in the earlier author attempt prompted
independently checked 古・右・川 choices; the failed evidence remains.
All three bundled cmaps lack 亍 U+4E8D, 凜 U+51DC, 彳 U+5F73,
衞 U+885E and 韋 U+97CB in the bounded glyph scope. Host checks are
not rendered-fallback, native/device, independent review or publication
acceptance. See the [progress ledger](n1-sources/batch-131-progress.json).
Published delivery remains **264/1,228**, with **964 remaining**;
three local drafts do not advance it. 皇・桜 and 伯・憶・撲 remain deferred.

## Batch 130 reconciliation 002: protected effect allocation

This unpublished author proposal adds only a direct 拍/響 precaution and
qualified Notes; ordinary clapping is not resonance, and allocation of
the complete 打つ/rare 拍つ family's effect/impression senses to bare 拍
remains unresolved. The [new pair table](n1-sources/batch-130-reconciliation/pair-dispositions-002.json)
retains all 28 pairs: eight guards, 17 precautions and three bounded
noncollisions. All earlier evidence and dispositions remain historical.
The [new progress record](n1-sources/batch-130-progress-reconciliation-003.json)
is awaiting two independent confirmations; earlier acceptance applies only
to its earlier snapshot. Published delivery stays **261/1,228**, with
**967 undelivered**. No publication or next batch is implied.

## Batch 130 reconciliation 001: local author successor

The three-card successor preserves the signed initial candidate and its
entire evidence packet. A separate [reconciliation packet](n1-sources/batch-130-reconciliation/pair-dispositions-001.json)
retains 99 complete JMdict families, 31 complete character records and
28 complete comparison cards. Narrow new external captures independently
establish news/tidings for 信 and 音, and retain 城's historical カキ
lookup without making every castle a fence.

The finite table distinguishes 24 direct guards from four bounded
noncollision dispositions (耗/文, 耗/研, 拍/響 and 耗/書). Precautions
for unresolved historical or rare-spelling allocations are not claims of
ordinary synonymy or a resolution of those allocations. Source-positive
wear, reduction, encouragement and rhythm senses remain visible.
All earlier guards stay in order; metadata, practice, curated choices,
stroke geometry and the three easier-level support articles are unchanged.
Family-isolated author responses are separate from the neutral evidence.

The [new progress record](n1-sources/batch-130-progress-reconciliation-002.json)
binds author gates and limitations. Initial review evidence stays historical;
author reconciliation is not independent confirmation, publication or
whole-N1 completion. Published delivery remains **261/1,228**, with
**967 undelivered**. No next batch is started.

## Batch 130: local unreviewed authoring candidate

塀・拍・耗 are three genuinely missing frozen members (rows 191, 419 and
879). Their existing supports remain 塀 (N3), 拍手 (N3) and 消耗 (N2);
each receives exactly one reciprocal wrapper, with no prose exception.
Full ordered character readings stay separate from selected ヘイ・ハク・モウ
practice. The five-member survey was split before teaching; 皇 and 桜,
and the previously deferred 伯・憶・撲, are not resolved by this batch.

The [source packet](n1-sources/batch-130/selection.json) retains 519 complete
JMdict families, 192 complete character records, 189 actual comparison
copies, full baseline scans and a finite bidirectional pair table.
Supplemental news/information for 耗, historical/native forms, spelling
restrictions, source disagreements and unresolved image glyphs remain
visible. Conservative direct guards are not universal synonymy; shared
topics, materials and English homographs alone do not compel guards.

Strokes use the pinned converter and KanjiVG revision. All three bundled
font cmaps lack 尸 U+5C38, 并 U+5E76, 扌 U+624C and 耒 U+8012:
this is not rendered-fallback or native/device acceptance. The ten serial
host gates and preservation receipts are author evidence only, not
independent review or publication. See the [progress ledger](n1-sources/batch-130-progress.json).
Published delivery remains **261/1,228**, with **967 undelivered**; these
three local drafts do not increment delivery.

## Batch 129: local authoring candidate

The bounded candidate is **茉・絹・虹**, frozen rows 931, 841 and 967.
Each has a generated pinned-KanjiVG stroke file and one reciprocal wrapper
in an existing supporting word: 茉莉花, 絹 and 虹. No word article or
non-link word prose is added or removed; 絹 remains N4 and 虹 remains N2.
The [source packet](n1-sources/batch-129/) retains complete applicable
dictionary records, selection predicates, ordered metadata, actual
1,248-card baseline meaning/title scans and finite two-direction pair decisions.

Practice selects マツ, きぬ and にじ respectively, independently of the
preserved complete character reading lists. Name-use み, special whole-word
readings, qualified historical snare/bridge/dish/dispute uses and source
discrepancies remain distinct. Conservative direct guards protect unresolved
broad choices; they do not establish universal synonymy or transitive guards.

A five-card source survey was split before teaching authoring: 羊 and 霜
remain unimplemented because their positive secondary senses enlarged the
review packet. The original survey and failed first supplemental extraction
remain local and historical. No source claim is discarded merely for lacking
priority or standard-list status.

This is an unreviewed local candidate, not native/device or publication
acceptance. The [B129 ledger](n1-sources/batch-129-progress.json) keeps
**258 delivered / 970 undelivered**; these three local drafts are not delivered.
All predecessor source, review and publication evidence is unchanged.

## Batch 128: local authoring candidate

The bounded candidate is **唇**, frozen source row 159, with a generated
KanjiVG stroke file and one reciprocal wrapper in the existing N2 唇
word article. Its now-false no-card sentence is removed; all other word
prose, metadata and its easier level remain unchanged. No word article
is added. The [source packet](n1-sources/batch-128/) retains complete
dictionary families, the complete character record, actual 1,247-card
baseline gloss scans and finite bidirectional comparison dispositions.

The full シン/くちびる metadata is preserved. Practice selects くちびる;
シン is illustrated with 口唇 without creating a new word article.
Source-positive literary petals, Jitsu's surprise sense and its historical
variant ホトリ gloss, and the separate noun しん are distinguished rather
than erased. Conservative direct guards prevent unresolved broad-choice
ambiguities; they do not assert universal synonymy or propagate old guards.

This is an unreviewed local candidate, not publication or native/device
acceptance. The [B128 ledger](n1-sources/batch-128-progress.json) retains
**257 delivered / 971 undelivered**, with one local draft not counted as
delivered. Prior evidence, receipts and published ledgers are unchanged.

### Batch 128: bounded reconciliation

The [reconciliation packet](n1-sources/batch-128-reconciliation/) adds direct
咲, 刃 and 郊 guards on 唇, preserving the fourteen earlier declarations.
The noun-like English choice "blossom; bloom" motivates 咲, while the
context-poor historical ホトリ quotation leaves qualified edge/outer-area
choices conservatively guarded, without asserting lexical identity.
The packet retains complete narrow comparison families, Q1-Q15
two-direction dispositions and the superseded source/evidence history.
Words, readings, curated choices, geometry and published counts are unchanged.
The [progress revision](n1-sources/batch-128-progress-reconciliation-001.json)
still records a local candidate, not publication or native/device acceptance.

## Batch 127: local authoring candidate

The bounded candidate is **倉**, frozen source row 57, with its generated
KanjiVG stroke file and one link-only wrapper in the existing N2 倉庫 article.
No word article is added. The [source packet](n1-sources/batch-127/) retains
78 complete JMdict families, the complete character record, actual 1,246-card
baseline gloss scans, comparison cards and finite direct pair dispositions.
The full ソウ/くら metadata is unchanged; practice selects ソウ via 倉庫.
Positive supplemental にわか and historical lookup readings remain separately
qualified and explicitly included in the bounded host reading check.
Conservative broad-label guards do not assert universal synonymy.

This is an unreviewed local candidate, not publication or native/device
acceptance. The [B127 ledger](n1-sources/batch-127-progress.json) retains
**256 delivered / 972 undelivered**, with one local draft not counted as
delivered. Prior source packets, publication receipts and ledgers are unchanged.

The [B127 reconciliation packet](n1-sources/batch-127-reconciliation/) adds
complete finite comparison families, Q1-Q13 dispositions and qualified
cancellation guards. Its [new ledger revision](n1-sources/batch-127-progress-002.json)
keeps the original ledger historical and the revised candidate unconfirmed
and unpublished; delivered accounting remains unchanged.

## Batch 126: local authoring candidate

The bounded candidate is **傘**, frozen source row 70, with its generated
KanjiVG stroke file and one link-only wrapper in the existing N5 傘 article.
No word article is added. The [source packet](n1-sources/batch-126/) retains
56 complete JMdict families, the complete character record, actual 1,245-card
baseline gloss scans, all comparison cards and direct pair dispositions.
The full サン/かさ metadata is preserved; practice selects かさ, and the
separate JMdict spelling 傘/からかさ is explicitly acknowledged and checked
in the bounded host reading model. The direct 被 exclusion conservatively
guards a broad English cover/shelter label, not universal synonymy.

This is an unreviewed local draft, not publication or native/device acceptance.
The [B126 ledger](n1-sources/batch-126-progress.json) keeps published accounting
unchanged at **255 delivered / 973 undelivered**. B125's publication ledger,
receipt, sources and historical authoring reports remain unchanged.

## Batch 124: local authoring candidate

The one-card local candidate is **裕**, frozen source row 986, with a generated KanjiVG stroke file and one link-only wrapper in the existing N3 余裕 article. No word article is added. The [source packet](n1-sources/batch-124/) records the complete dictionary records, the 1,243-card baseline gloss scan, the 厚 and 財 overlap dispositions, and the reading and quiz-safety rationale. The latest author audit is `author-audit-002.json`; earlier decisions remain preserved. This is an authoring candidate only; independent review and acceptance/publication remain pending. Published accounting is unchanged at 253 delivered and 975 undelivered.

## Batch 123: local authoring candidate

The bounded candidate is **範**, frozen source row 810, with a generated KanjiVG stroke file and a link-only wrapper in the existing N3 範囲 article. No word article is added. The [source packet](n1-sources/batch-123/) records complete selected dictionary families, baseline comparison cards, the dictionary-only のり reading and bounded font/reading limitations. This candidate is not review-closed or published; published accounting remains 252 delivered and 976 undelivered.

## Batch 122: local authoring candidate

The bounded candidate is **悠**, frozen source row 367, with a generated KanjiVG stroke file and a link-only wrapper in the existing N2 悠々 article. No word article is added. The [source packet](n1-sources/batch-122/) retains complete selected dictionary records, actual baseline comparison cards, source-only reading distinctions and the author audit. Starter-compatible reading distractors trade close visual similarity for bounded reading-pool safety. This local draft is not review-closed or published; published accounting remains 251 delivered and 977 undelivered.

## Batch 121: local authoring candidate

The bounded candidate is **徳**, frozen source row 347, with a generated KanjiVG stroke file and a link-only wrapper in the existing 道徳 article. No word article is added. The [source packet](n1-sources/batch-121/) retains complete selected dictionary records, actual baseline comparison cards, source-specific reading distinctions and the author audit. Its supplemental おしえ reading and the whole-word 徳利 reading do not replace pinned metadata. The host reading model is bounded and does not establish native, device, arbitrary-pool or multi-borrow acceptance.

This draft remains unreviewed and unpublished. Published accounting at the base is 250 delivered and 978 undelivered; the local card is not included in that count.

## Batch 119: local authoring candidate

The bounded candidate is **妥・循**, frozen source rows 225 and 345, with generated KanjiVG stroke files and link-only wrappers in the existing 妥当 and 循環 articles. No word articles are added. The [source packet](n1-sources/batch-119/) records the selected dictionary records, source-specific reading classifications, direct meaning comparisons, and authoring gates. Starter-compatible reading distractors are a deliberate trade-off against closer visual choices. This is a local candidate only; independent review and publication remain pending. The published baseline is 247 delivered and 981 undelivered frozen pending records.

## Batch 118: local authoring candidate

The bounded candidate is **析**, frozen source row 528, with its generated
KanjiVG stroke file and one link-only wrapper in the existing 分析 article.
No word article is added. Source records, direct meaning comparisons, and
reading-classification evidence are in [batch-118](n1-sources/batch-118/).
The three starter-compatible reading distractors are a deliberate trade-off
against closer visual choices: source-only alternatives can otherwise reach
fallback options in smaller pools. The bounded host model does not establish
native, device, arbitrary-pool, or multi-borrow acceptance.

This is a local candidate only: independent review and publication remain
pending. The published baseline remains 246 delivered and 982 undelivered
frozen pending records, including six earlier N2 placements.

## Batch 117: reconciled local candidate; initial review complete

The four cards are **紀・索・維・賃**, from source rows 821, 830, 844 and 1045. Each has one generated KanjiVG stroke file and one required reciprocal link wrapper in its existing support word: 世紀, 索引, 維持 and 家賃. No word articles were added; the four existing articles retain their metadata and non-link prose. The source and authoring receipts and exact changed-file inventory are in [batch-117](n1-sources/batch-117/).

The source rows retain all KANJIDIC2 on/kun metadata; each has one on reading and no kun reading. Practice selects キ・サク・イ・チン. The cards qualify KANJIDIC2 nanori and JMdict-only special readings rather than promoting them to practice. Modern-shape mnemonics are explicitly not etymologies. The source inspections keep 世紀's century meaning on the compound, 索隠 and mahjong readings restricted, 維持's maintenance sense at the word level, and the distinctions among 賃金・賃貸・賃借.

The B117 source/article baseline is the clean, refreshed `179103ea53d027cca6e6fd0aea4ad741a44d5b76`, which records B116's publication at `c9d87f9d7d3b9e00f7f5f8c2d27453815b84dd80`. At that baseline, 242 source members are delivered (236 N1 additions and six earlier N2 placements), with 986 remaining. After authoring, `origin/main` advanced to `589f782aca02815f129f327e95131892b0a171f4` with three B116 publication-receipt evidence files; the candidate worktree was fast-forwarded to that parent without editing those files. This four-card local candidate is not included in delivered totals. The historical Batch 116 subsection below is its authoring-time checkpoint; the later publication receipt is not edited here.

Initial independent reviews are complete; the reconciled candidate is not yet confirmed. Owner confirmation, native acceptance, CI/integration and publication remain pending; this local record does not claim them.

## Batch 116: drafted, independent review pending

The three draft cards are **憲 監 督**, with canonical stroke files and exactly
three link wrappers in two existing word articles: 憲法 and 監督. The latter
receives both kanji links; all other word text and metadata remain unchanged.
No word article or unrelated existing-kanji edit is added. **紀 索 維 賃**
remain queued from the earlier survey.

The [source/progress ledger](n1-sources/batch-116-progress.json) binds twelve
complete base JMdict families, three separate supplemental families, complete
character records, cached Joyo rows and canonical KanjiVG shapes. Author
comparison inspection covered 71 complete baseline cards. Supplemental
character readings are distinguished from the unchanged KANJIDIC2 metadata;
the complete-word reading of 基督 is not split into a new reading of 督.

The initial reading model exposed valid 監 ケン as a wrong answer in a
Starter-padding session. Starter-compatible curated choices remove that
collision without changing the full reading list. The final bounded model
has zero N1/All or restricted Starter hits and two latent collisions in
hypothetical pools lacking the curated cards. Native/custom-pool limits remain.

Scoped lint, quiz/link checks, content validation, 431 host tests, manifest
reproduction and local archive budgets passed. B116's scoped zero-warning
result does not supersede B115's four unchanged warnings or its historical
unreproducible zero-warning log. Independent reviews, reconciliation,
confirmation and publication remain pending.

Published totals remain **239 delivered** (233 N1 additions plus six earlier
N2 placements) and **989 undelivered**. The three local drafts are not counted
as delivered; they leave 986 other undelivered members.

## Batch 115: published (textual review closed with limits)

The eight cards are **卓 厄 宙 寸 康 漠 票 魔**, with canonical stroke files,
eight link-only edits in eight existing word articles, and the narrow removal
of 標's now-false statement that 票 has no card. No word article is added.
The original fifteen-member selection was split by comparison complexity;
**憲 監 督 紀 索 維 賃** remain queued with their gathered evidence preserved.
The unchanged source extraction contains 75 complete JMdict families; author
comparison inspection covered 91 complete baseline kanji cards.

Independent Claude/GPT initial reviews covered freeze `f36cd819`.
Reconciliation `206f9893` adds eleven direct meaning-exclusion pairs across six
cards and clarifies the ancient 寸 suffix and JMdict's religious labels for 悪魔.
Final confirmations are both **CONFIRMED**, with their original limits retained.
The [closure](n1-reviews/batch-115-closure/README.md) preserves both initial raw
structure failures and their authorized format-only derivatives. Claude
CONFIRM-002 remains unchanged with eight separately adjudicated locator errors;
GPT stayed blind to that report and mapping. All voids remain quarantined.

Claude's Daijisen 寸/宙 limit remains unverified by that confirmation; GPT's
separate fresh fetches support those claims without rewriting Claude's record.
Host/static gates passed with **zero lint errors and four unchanged warnings**;
the original zero-warning log cannot be reproduced and is not relied upon.
The bounded reading model has zero N1/All/restricted Starter hits and four latent
collisions, not native, arbitrary/custom-pool or multi-borrow acceptance.

Source accounting is **239 done / 0 in progress / 989 not started**.
Published delivery is **233 N1 additions plus six N2 placements**;
**989 members remain undelivered**.
The working tree contains 1,229 kanji and 5,083 words, with published runtime
`8a1b246322fb62d9` and 8,680 entries. The [B115 ledger](n1-sources/batch-115-progress.json)
records the source bindings, precise baseline delta and check receipts.
Signed publication `3529ff14`, CI and all 8,680 hashes in its exact served ZIP
are verified in the [publication receipt](n1-reviews/batch-115-publication/provenance.json).
No later B113/B114 fix, emulator, native or phone acceptance is included.

## Batch 114: published (textual review closed with limits)

The fifteen cards are **娯 寮 廊 栓 汽 症 砲 碁 磁 穀 穫 糖 紺 雰 魅**, with stroke files and
fifteen links in fifteen existing word articles; no word article is added.
Two serial independent initial reviews covered freeze `8c2bdc27`.
Reconciliation `ac38b8e4` added eleven pairs and narrowed the 重症 gloss.
After a valid GPT confirmation finding, `1c2b2c6a` removed two unsupported
part/equipment guards (穀-穂, 碁-盤) while retaining the useful comparisons.
Nine net new direct pairs remain. Claude explicitly accepted the full-label
adjudication in the bounded delta; final delta verdicts are Claude
**CONFIRMED**, GPT **CONFIRMED**.

The [closure record](n1-reviews/batch-114-closure/README.md) preserves all six reports,
including the earlier conflicting confirmation judgments and their supersession,
complete bounded-read provenance, dispositions and evidence limits. No B113 void
material or later B113 fix is included. Native/phone, old-APK, broader reading-pool,
supplemental-source and visual-asset limits remain explicit.

Source accounting is **231 done / 0 in progress / 997 not started**:
**225 N1 additions plus six N2 placements delivered**. These are textual/source
counts, not device acceptance. The published runtime is `1531e050487c8a64`,
8,664 entries. See the [B114 ledger](n1-sources/batch-114-progress.json).

Published by signed, non-force fast-forward at `1a69edc3`, with prior main
`0485c873` already an ancestor. [CI passed](https://github.com/stop-cran/learning-japanese/actions/runs/43509531759),
and the exact served ZIP passed all 8,664 runtime hashes, exported-path equality
and packaging limits. The [publication record](n1-reviews/batch-114-publication/provenance.json)
binds that commit and download. Its later contributor-only receipt/ledger commit
must retain identical exports; it is not a second ZIP download or new linguistic,
native, emulator or phone acceptance. The immutable closure's publication-pending
wording records its earlier state.

## Batch 113: published (textual review closed with limits)

The fifteen new kanji are **慢 縫 飢 恩 盆 誕 隊 需 系 徹 討 謝 握 寧 援**,
with stroke files, thirty links across thirty reused word articles, and
narrow stale-absence corrections in 応, 統 and 応援. No word article is
added. The freeze is `fdec1c02`; the signed reconciliation is `b750f350`.
Thirteen cards gain 36 direct meaning exclusions and supporting notes, and
飢's hunger range and ichidan-stem wording are corrected. 隊 and 需 are
unchanged; no title, reading selection or distractor changes.

The [closure record](n1-reviews/batch-113-closure/README.md) preserves the
accepted GPT initial review, GPT confirmation 005 and independent Claude
initial 009, with execution-model identities, byte provenance and read
inventories. GPT confirmed its three teaching fixes and independently
checked both 討/話 and 討/争, the only defect later raised by Claude 009.
Its actual confirmation verdict remains **UNVERIFIED**: L1 is partially
resolved and L2-L4 remain. This is not a joint CONFIRMED result.

**No compliant Claude confirmation exists.** Attempts 010 and 011 are VOID
for missing public announcements of original-packet views (010 also had
an unannounced fetch). Their outputs remain quarantined and are not used.
The project coordinator selected local closure under the policy of reusing
original reviewers "where possible"; the exact coordinator-origin decisions
are recorded, not represented as direct-human instructions. Claude's optional
dispositions and declines remain author decisions, not Claude-confirmed.

The author retained the existing conservative shared-English-word and
dated-sense exclusions discussed in Claude O2. They are direct pairs, not
transitive cliques or exhaustive synonym discovery. Uneven coverage and the
declined optional pairs remain disclosed, not declared safe. Full default
meaning triples are unchanged. Static `QuizBuilder.kt` filtering does not
establish parser propagation, caller-built or reading-pool behavior, executed
Kotlin, native/phone acceptance or protection by installed APK `5c000bd`,
which predates kanji `quiz_exclusions`. Supplemental source claims, broader
candidate coverage, geometry/PDF checks and derived-manifest review limits
also remain explicit in the closure.

All fifteen actual GPT full-card returns byte-equal the frozen/current CRLF
files; CRLF-to-LF conversion alone reproduces their `b750f350` Git blobs.
The complete teaching patch matches Git byte-for-byte, with the derived
manifest intentionally excluded. Hash agreement is not a linguistic verdict.

The supplied fix gates pass: 431 host tests, zero validation/lint/quiz-safety
errors, ten pre-existing word lint warnings, 8,638 budgeted files and 8,631
runtime manifest entries, version `8fe45e2ba015abcc`. No JVM, emulator,
native, rendered or phone acceptance is claimed.

Local source accounting is **216 done / 0 in progress / 1,012 not started**
out of the 1,228 frozen pending members: 210 locally review-closed N1
additions plus the six N2 placements. "Done" here is textual/source
accounting, not device acceptance. Published source accounting is now
**216 present / 1,012 not delivered**. See the
[B113 ledger](n1-sources/batch-113-progress.json).

Published by a signed, non-force fast-forward at `9cb463cd`, integrating
current main `13eee25c` without changing the B113 teaching bytes. CI passed,
and the exact GitHub ZIP passed all 8,634 runtime hash checks, safe-path and
packaging limits using a separately identified bounded-memory verifier.
The [publication record](n1-reviews/batch-113-publication/provenance.json)
preserves the approval, CI, ZIP and memory receipts. No second archive run
or new linguistic review is implied by the contributor-only receipt update.

A newly verified direct-human instruction approved publication after the
necessary review and required later fixes to remain separate. This supersedes
the historical local-closure hold, not the review caveats. The investigation
still did not verify the earlier issue-60 authorization attribution or the
B108-B112 push provenance; current approval is not retroactive permission
evidence. No further B113 Claude attempt is planned.

## Batch 112: published (textual review closed)

The batch adds fifteen kanji, **健 妙 射 就 展 微 態 盤 看 至 診 酸 障 離 響**
(source rows 64, 224, 264, 269, 276, 346, 381, 739, 743, 909, 1004, 1113, 1160,
1169 and 1181), with their stroke files and no new word article. Each was
declared by exactly three existing word articles, so 44 articles gain 45 links
(微妙 serves both 妙 and 微). Three cards, 基, 素 and 鏡, drop stale remarks
now that the linked cards exist. Earlier deferred rows, including 従, remain
pending.

Two model families reviewed the frozen draft `d6ad96eb`, Claude
(claude-opus-5.5) and GPT (gpt-6.1-sol), one at a time and blind to each other.
Both returned NEEDS FIX for missing meaning-quiz exclusions; neither found a
failure of the default questions, which already use three curated distractors.
Claude reported 微 versus 分 (English "minute"), 就 versus 企 and 承
("undertake"), and a polish point on 態's alternative dictionary spellings.
GPT reported six moderate findings covering eleven direct pairs on 妙, 就, 展,
微, 診 and 障. Six pairs were shared across the reports. The author added
sixteen direct exclusions with explanatory notes on eight cards
(妙 就 展 微 態 盤 診 障) and corrected the 態 wording in `737cb020`, adding 盤
versus 乗 (English "board") on its own initiative and declining an optional
grammatical-voice expansion for 態. No title, reading or distractor changed.

Both confirmations found every finding resolved and no new defect, and both
returned **UNVERIFIED** solely because limit L1 stayed partially resolved: the
supplied `QuizBuilder.kt` shows by static reading that each pair is filtered in
both directions for any caller-supplied pool, but importer propagation, pool
construction, executed Kotlin draws, custom or multi-borrow reading pools and
installed-build behaviour were not executed. The author accepts L1 as a
disclosed, non-blocking evidence limit and ran no further round; there is no
joint CONFIRMED. The first Claude confirmation was **rejected** because it
scanned all original kanji, which was out of scope, and returned only the
Notes of the revised cards. A separately reserved corrective pass read all
eight revised cards in full and changed nothing. Both runs and a manual audit
of the breach are preserved.

The [closure record](n1-reviews/batch-112-closure/README.md) keeps the verbatim
reports, received prompts, read-scope audits, packets and reconciliation. The
initial Claude run once had two tool calls in flight; every other run was
strictly serial. The last phone APK delivered to the owner (app commit
`5c000bd`) predates kanji `quiz_exclusions`, so it does not enforce these
exclusions. `737cb020` descends from main `0320ba4a` through the freeze, so
no integration merge was needed; the closure commit changes only `docs/`.

The reading-exposure audit (a Python port, not Android execution) finds no
modeled full-pool or single-borrow Starter hit and eleven latent entries: eight
nanori-only readings and 微 み, 態 てい and 酸 す. The zero hits are conditional
on its pool assumptions.

Host content gates pass on `737cb020`: lint (0 errors, 8 warnings on reused
word articles), 431 unit tests, validation, meaning-quiz audit, budget,
vocabulary (2122/2431) and manifest rebuild (no diff, content version
`b81044aafa8b5a07`). Tests, validation, budget, vocabulary and manifest
rebuild were re-run with the closure files in place, with identical results.
**The Android JVM tests
were not run for this batch** (separate JVM/emulator hold), and **no native,
rendered or phone credit is claimed.** The budget stands at 8,623 of 18,000
entries, 43.3 of 56 MiB retained and 29.3 of 42 MiB for the local ZIP.

Of the 1,228 pending additions, the tree now has **201 with cards** (195 N1
deliveries including this batch, plus six N2 placements) and **1,027 absent**.
The ledger is [batch-112-progress.json](n1-sources/batch-112-progress.json).
**Published** as `daa540d4` (after freeze `d6ad96eb` and reconciliation
`737cb020`) by a normal signed fast-forward push onto main `0320ba4a`;
GitHub shows all three commits verified as `stop-cran`. The
[`Validate content` run 43381232043](https://github.com/stop-cran/learning-japanese/actions/runs/43381232043)
passed (12/12 steps). The exact GitHub ZIP for `daa540d4` was downloaded and
verified: 8,623 entries, all 8,601 runtime hashes equal to `manifest.json`
(content version `b81044aafa8b5a07`), safe paths, per-file limits and publishing
budgets passed, contributor evidence excluded. Its retained/inflated bytes are
44,974,888 / 45,243,226 and compressed bytes 31,195,681 (42.9 / 43.1 / 29.8
MiB); the LF archive differs from the CRLF working-tree figures above.
See [batch-112-publication.json](n1-sources/batch-112-publication.json) and
[its evidence](n1-reviews/batch-112-publication/). Published coverage is now
**195 N1 deliveries**, or 201 of 1,228 with the N2 placements, with **1,027
remaining**. This changes neither the L1 disposition nor the unrun
JVM/native/rendered/phone acceptance.

## Batch 111: published (textual review closed)

The batch adds fifteen kanji, **修 句 房 授 敷 旬 標 独 率 節 義 製 評 養 鏡**
(source rows 53, 142, 404, 437, 474, 489, 576, 687, 699, 809, 871, 989, 1008,
1195 and 1137), with their stroke files and no new word article. Sixty existing
word articles each gain one link to a new card (four for every kanji), so each
card activates kanji-word pairs that articles had already declared. The fifteen
are fifteen of the sixteen absent rows that exactly four existing word articles
declare; 従 is deferred because no existing article uses its reading ジュウ, and
no other absent row is declared by more than three. Three files drop a stale
"has no card" remark: the cards 価 (for 評) and 暖 (for 房) and the article
句読点 (for 句). Earlier deferred rows remain pending.

Two model families reviewed the frozen draft `3b30803e`, Claude
(claude-opus-5.5) and GPT (gpt-6.1-sol), one at a time and each on all four
facets without seeing the other's work; both received the same packet and the
same supplement. Claude reported two low findings and four optional notes: 敷
filed 敷地 under the suffix reading -しき while defining the leading dash as a
"bound form", and the 鏡 title "mirror; lens" has no KANJIDIC2 sense for "lens".
GPT reported two minor findings and two optional points: 節 lacked exclusions
with 句 and 旬, and 義 excluded 税 ("tax; fiscal duty") as if it overlapped 役
and 務. The two reports share no finding. The author changed six cards
(房 敷 節 義 評 鏡) in `bf9ee962`, kept the 鏡 title for a documented reason
(Kanjipedia's second sense is 「めがね。レンズ。」, and Claude's alternative
"instrument" would collide with 器) and answered the other optional points with
reasons. Claude then returned CONFIRMED for that commit with no findings. The
GPT confirmation resolved both findings and its optional point on 評判,
accepted the author's answer to the other and found no new defect, but it
returned **UNVERIFIED** with findings none, because its limit L1 stayed
partially resolved: the quiz audits are supplied Python ports, not an executed
Android client, and the supplied builders do not show how a caller builds
custom or Starter-session pools or how an installed build behaves. The author
accepts L1 as a disclosed, non-blocking, bounded evidence limit, as batch 110
accepted its L3, and ran no further round. There is therefore no joint
CONFIRMED.

The [closure record](n1-reviews/batch-111-closure/README.md) keeps the verbatim
reports, prompts, read-scope audits, packets and the reviewers' own limits. It
also discloses that each Claude run once had two tool calls in flight (both GPT
runs were strictly serial), that no reviewer rendered the official Joyo table
(only text extracts of its pages), and that the audits behind the quiz claims
are the author's Python ports. The last phone APK delivered to the owner (app
commit `5c000bd`; installation not verified) predates the app's support for
kanji `quiz_exclusions`, so it does not enforce this batch's pair exclusions,
including the new ones on 節. `bf9ee962` descends from main `f40a1391` through
the freeze, so no integration merge was needed; the commit that records this
closure changes only `docs/`, so the teaching content, `manifest.json` and the
budgets are those that were reviewed, confirmed and gated.

The author's reading-exposure audit checks the readings that KANJIDIC2,
JMdict's single-kanji entries and the card texts attest for each kanji against
the N1, All and Starter pools the app builds, including the cards borrowed to
pad a short Starter session. For the fifteen cards it finds no production or
padded-session hit, and six latent collisions (attested readings that another
card offers but no pool the app builds can draw): 房 お and わ, 節 よ under two
prompts, 養 や and 鏡 あき. Neither reviewer raised them as a finding, and the
zero hits are conditional on the pool assumptions of the audit.

Host content gates pass on the reviewed tree `bf9ee962`: lint (0 errors, 13
warnings, none on a new card), 431 unit tests, validation, budget, vocabulary
(2122/2431) and manifest rebuild (no diff). **The Android JVM tests
`RealContentTest`, `RareHanTest` and `KanjiReadingsTest` were not run for this
batch**, because no JVM slot was available to this workstream, so no JVM result
is claimed; they should run on the then-current tree at the next JVM window.
**No native, rendered or phone credit is claimed.** The issue-60 batch cycle
does not require a native run per batch, so one native smoke is planned for a
milestone or the final acceptance. The budget stands at 8,593 of 18,000 entries,
43.2 of 56 MiB retained and 29.2 of 42 MiB for the local ZIP.

Recounting the [source index](n1-sources/source-index.json) against the tree
gives, of the 1,228 pending additions, **186 with cards** (180 N1 deliveries
including this batch, plus the six earlier N2 placements) and **1,042 absent**.
The ledger is [batch-111-progress.json](n1-sources/batch-111-progress.json).
**Published** as `c244ad6b` (after freeze `3b30803e` and reconciliation
`bf9ee962`) by a normal signed fast-forward push onto main `f40a1391`;
GitHub shows all three commits verified as `stop-cran`. The
[`Validate content` run 43275800822](https://github.com/stop-cran/learning-japanese/actions/runs/43275800822)
passed (12/12 steps). The exact GitHub ZIP for `c244ad6b` was downloaded and
verified: 8,593 entries, all 8,571 runtime hashes equal to `manifest.json`
(content version `0c3d8f4a2c6bcb19`), safe paths, per-file limits and publishing
budgets passed, contributor evidence excluded. Its retained/inflated bytes are
44,874,140 / 45,142,478 and compressed bytes 31,143,951 (42.8 / 43.1 / 29.7
MiB); the LF archive differs from the CRLF working-tree figures above.
See [batch-111-publication.json](n1-sources/batch-111-publication.json) and
[its evidence](n1-reviews/batch-111-publication/). Published coverage is now
**180 N1 deliveries**, or 186 of 1,228 with the N2 placements, with **1,042
remaining**. This changes neither the GPT L1 disposition nor the unrun
JVM/native/rendered/phone acceptance.

## Batch 110: published (textual review closed)

The batch adds fifteen kanji, **張 器 素 応 仮 基 価 激 嫌 縮 騒 統 級 整 暖**
(source rows 330, 173, 828, 353, 25, 185, 45, 660, 238, 860, 1203, 840, 826,
472 and 509), with their stroke files and no new word article. Ninety-three
existing word articles each gain one link to a new card, so every card
activates kanji-word pairs that articles had already declared (eight for 張,
seven each for 器 素 応 仮 基, six each for 価 激 嫌 縮 騒 and five each for
統 級 整 暖). The fifteen are exactly the absent rows that five or more
existing word articles declare; no other absent row is declared by more than
four. Three articles (応援, 整備, 物騒) also correct or drop a stale "has no
card" remark. Earlier deferred rows remain pending.

Two model families reviewed the frozen draft `453af714`, Claude
(claude-opus-5.5) and GPT (gpt-6.1-sol), one at a time and each on all four
facets without seeing the other's work. Claude reported one major defect (the
器 mnemonic put 犬 "dog" at the centre of the character, where the modern form
has 大) and four minor ones; GPT reported five minor findings. Both
independently reported that the sentence on 価格 contradicted itself and that
嫌 lacked an exclusion for 怪. All of it was reconciled in `10d79652`, and
Claude then confirmed that commit with no findings. The GPT confirmation
resolved its five findings and raised one new minor one: the contraction や of
いや, attested by JMdict and Digital Daijisen, could be offered as a wrong
option when 嫌 asks for いや. The author first answered with a documented
limitation; a GPT-only follow-up rejected that answer, and `30f2bd7c` withdraws
いや from the 嫌 reading quiz (the reading, its table row and its words stay on
the card). GPT confirmed that one-card change with no findings; Claude did not
see it.

The [closure record](n1-reviews/batch-110-closure/README.md) keeps the verbatim
reports, prompts, read-scope audits, packets and the reviewers' own limits. It
also discloses that the two initial reviewers did not receive identical
evidence (only GPT had the complete quiz simulation and the Joyo extracts; both
confirmations did), that the initial Claude run started two tool calls at once,
and that the final GPT round did not independently verify the gate results at
`30f2bd7c`. The last phone APK delivered to the owner (app commit
`5c000bd`; installation not verified) predates the app's support for kanji
`quiz_exclusions`, so it does not enforce this batch's pair exclusions.
`30f2bd7c` descends directly from main `20f0db4c`, so no integration merge was
needed; the commit that records this closure changes only `docs/`, so the
teaching content, `manifest.json` and the budgets are those that were
reviewed, confirmed and gated.

The author's reading-exposure audit, built in the follow-up, checks the
readings that KANJIDIC2, JMdict's single-kanji entries and the card texts attest
for each kanji against the N1, All and Starter pools the app builds, including
the cards borrowed to pad a short Starter session. After the 嫌 change it finds
no production or padded-session hit on the fifteen cards, and five latent
collisions (attested readings that another card offers but no pool the app
builds can draw). Run over every card (305 have JMdict single-kanji readings
beyond their own; 887 prompts), the same scan lists 19 whole-stack hits (nine
distinct prompts on eight cards, by GPT's recount) and 12 more that occur only
when a Starter session borrows the card, for example 前 まえ→さき, 寝 い.ぬ→い and
神 かみ→み. These are untriaged leads on cards outside this batch, not
findings; none of those cards is changed, and the two client-side changes that
the author proposed are not implemented.

Host content gates (lint, 431 unit tests, validation, budget, vocabulary,
manifest rebuild) and the Android JVM `RealContentTest`, `RareHanTest` and
`KanjiReadingsTest` pass on the reviewed tree; the Gradle logs record no test
counts, so none is claimed. **No native, rendered or phone credit is claimed.**
The issue-60 batch cycle does not require a native run per batch, so one native
smoke is planned for a milestone or the final acceptance. The budget stands at
8,563 of 18,000 entries, 43.1 of 56 MiB retained and 29.2 of 42 MiB for the
local ZIP.

Recounting the [source index](n1-sources/source-index.json) against the tree
gives, of the 1,228 pending additions, **171 with cards** (165 N1 deliveries
including this batch, plus the six earlier N2 placements) and **1,057 absent**.
The ledger is [batch-110-progress.json](n1-sources/batch-110-progress.json).

**Published** as `047d4c5e` (after the freeze `453af714` and the
reconciliations `10d79652` and `30f2bd7c`) by a normal signed fast-forward push
onto main `20f0db4c`; GitHub shows all four commits verified. The
`Validate content` run 43185549270 passed, and the exact GitHub ZIP for that
commit was downloaded and verified: 8,563 entries, all 8,541 runtime hashes
equal to `manifest.json` (content version `18d0f3df4071aa30`), safe paths and
per-file limits, budgets within the caps and no contributor evidence. The
GitHub archive itself measures 42.7 MiB retained and 29.6 MiB compressed; the
43.1 and 29.2 MiB above come from the local run on the CRLF working tree and
differ from those archive figures. See
[batch-110-publication.json](n1-sources/batch-110-publication.json) and its
[evidence](n1-reviews/batch-110-publication/zip-receipt.json). Published
coverage is **165 N1 deliveries** plus the six N2 placements: 171 of 1,228
pending records have cards and **1,057 remain**.

## Batch 109: published (textual review closed)

The batch adds fifteen kanji, **催 促 摩 擦 括 弧 抵 抗 撮 影 攻 撃 掲 批 択**
(source rows 71, 49, 457, 464, 427, 329, 416, 413, 460, 339, 466, 458, 443,
409 and 414), with their stroke files and no new word article. Eighteen
existing word articles gain 24 links to the new cards, so every card activates
a kanji-word pair that an article had already declared. The fifteen were
chosen from the survey of absent rows, not in source order. Six compounds (催促,
摩擦, 括弧, 抵抗, 撮影, 攻撃) have both kanji absent, so both halves are
authored together. Earlier deferred rows remain pending.

Two model families reviewed the frozen draft `0a20f4bf`, Claude
(claude-opus-5.5) and GPT (gpt-6.1-sol), one at a time and each on all four
facets without seeing the other's work. Both independently reported the same
major quiz-safety defect: the wrong answer 形 on the 影 card is a defensible
meaning of 影. GPT also reported 13 missing direct quiz exclusions, five of
which Claude had found independently, and both reported smaller wording and
evidence defects. All of it was reconciled in `a3e0610a`, the only commit after
the freeze that changes teaching content, and both original reviewers then
confirmed that text with no findings. The
[closure record](n1-reviews/batch-109-closure/README.md) keeps the verbatim
reports, prompts, read-scope audits and the reviewers' own limits. It also
discloses that the Claude runs overlapped a few tool calls, so strictly serial
work is claimed only for the two GPT runs. `a3e0610a` descends directly from
main `308ab608`, so no integration merge was needed; the commit that records
this closure changes only `docs/`, so the teaching content, `manifest.json` and
the budgets are those that were reviewed, confirmed and gated.

Host content gates (lint, 431 unit tests, validation, budget, vocabulary,
manifest rebuild) and the Android JVM `RealContentTest` and `RareHanTest` pass
on the reviewed tree. **No native, rendered or phone credit is claimed.** The
issue-60 batch cycle does not require a native run per batch, so one native
smoke is planned for a milestone or the final acceptance. The budget stands at
8,533 of 18,000 entries, 43.0 of 56 MiB retained and 29.1 of 42 MiB for the
local ZIP.

Recounting the [source index](n1-sources/source-index.json) against the tree
gives, of the 1,228 pending additions, **156 with cards** (150 N1 deliveries
including this batch, plus the six earlier N2 placements) and **1,072 absent**.
The ledger is [batch-109-progress.json](n1-sources/batch-109-progress.json).

**Published** as `e0e7e85f` (after the freeze `0a20f4bf` and the reconciliation
`a3e0610a`) by a normal signed fast-forward push onto main `308ab608`; GitHub
shows all three commits verified. The `Validate content` run 43094202425 passed,
and the exact GitHub ZIP for that commit was downloaded and verified: 8,533
entries, all 8,511 runtime hashes equal to `manifest.json` (content version
`fe02221511f427e5`), safe paths and per-file limits, budgets within the caps and
no contributor evidence. See
[batch-109-publication.json](n1-sources/batch-109-publication.json) and its
[evidence](n1-reviews/batch-109-publication/zip-receipt.json). Published
coverage is **150 N1 deliveries** plus the six N2 placements: 156 of 1,228
pending records have cards and **1,072 remain**.

## Batch 108: published (textual review closed)

The batch adds **勧**, source row 119, and the necessary new word **勧告**
(かんこく), with no vocabulary level inferred from its kanji. 勧める gains a
勧 link and exclusions for 推薦 and 提案, and 告 gains one 勧告 bullet. The
source order カン / ケン / すす.める is kept; only カン and すす.める are
selected for questions. ケン stays source-only metadata with no invented
example, not an invalidity or rarity claim.

Three distinct model families (Claude, GPT, Grok) reviewed the frozen draft
`9955ac12` serially. Grok's single Minor finding, an unattested
recipient-に clause in 勧告, was resolved by deleting the clause in `6547715c`;
all three then confirmed that text; GPT withdrew its evidentiary endorsement of
the clause and Claude conceded it had accepted it without attestation. The
[closure record](n1-reviews/batch-108-closure/README.md) keeps the verbatim
reports, prompts, read-scope audits, byte-form linkage and the reviewers' own
limits. The reviewed teaching blobs are identical at the integrated head
`60d7892a`, which merges main `21a22764`.

Host content gates (lint, 431 unit tests, validation, budget, vocabulary,
manifest rebuild) and the Android JVM `RealContentTest` and `RareHanTest` pass
on the integrated tree. **No native, rendered or phone credit is claimed.** The issue-60 batch cycle does not require a native run per batch, so
one native smoke is planned for a milestone or the final acceptance. The budget
stands at 8,503 of 18,000 entries, 42.9 of 56 MiB retained and 29.1 of 42 MiB
for the local ZIP.

Recounting the [source index](n1-sources/source-index.json) against the tree
corrects the earlier accounting: of the 1,228 pending additions, **141 have
cards** (135 N1 deliveries including 勧, plus the six earlier N2 placements) and
**1,087 are absent**. Earlier ledgers listed 1,094 remaining because they also
counted the six N2 placements. The ledger is
[batch-108-progress.json](n1-sources/batch-108-progress.json).

**Published** as `8310cffd` by a normal signed fast-forward push (GitHub shows it
verified). The `Validate content` run 43065293178 passed, and the exact GitHub
ZIP for that commit was downloaded and verified: 8,503 entries, all 8,481
runtime hashes equal to `manifest.json` (content version `baf07138f3468ac9`),
safe paths and per-file limits, budgets within the caps and no contributor
evidence. See
[batch-108-publication.json](n1-sources/batch-108-publication.json) and its
[evidence](n1-reviews/batch-108-publication/zip-receipt.json). Published
coverage is **135 N1 deliveries** plus the six N2 placements: 141 of 1,228
pending records have cards and **1,087 remain**.

## Batch 106: local unreviewed draft (historical)

> **Historical snapshot:** The notes below record the pre-review draft; their
> review, gate and coverage statements are as of that checkpoint. Subsequent
> bounded review confirmations and their limits are recorded in
> [execution 835](n1-sources/execution-835.json); they do not by themselves
> establish batch acceptance or publication.

The bounded draft adds **勅**, source row 117, and necessary **勅令**
(ちょくれい), with no vocabulary level inferred from its kanji. The
[source-completion plan](n1-sources/batch-106-source-completion-plan.json)
retains 79 complete dictionary families and all reading dispositions.
Full metadata チョク / いまし.める / みことのり stays in source order;
only チョク is selected for questions. The unmatched いまし.める remains
qualified character-dictionary reference information, not an invented
spelling or a claim of modern use. The documented noun みことのり remains
for recognition; outside-Joyo-list notation is not a rarity or invalidity flag.

The sole reused teaching change is a new 勅令 common-word example in **令**,
not navigation-only. Two mapped pairs require four link directions; no
baseline word-to-勅 pair is activated. Three wrong kanji choices, two direct
kanji exclusions and six direct word exclusions are source-based proposals,
not a claim that every live option set has been inspected. Pinned nine-path
stroke conversion and final actual-Han/cmap checks are mechanical preparation;
four-font rendered/native acceptance remains pending.

This checkpoint is **local and unreviewed**, not published. Both serial blind
different-family textual reviews must cover both new articles and the actual
令 addition. Qualified non-skipped Android, native import/session/drawing/
article/Back/offline/font checks, combined-main validation, signing, owner
fast-forward, green CI and every immutable-ZIP runtime hash remain mandatory.
Published coverage stays **132 additions; 1,096 remaining**. Physical-phone,
general-release and whole-set acceptance remain outstanding.

## Batch 086: textually reviewed; runtime acceptance pending

**凡**, source row 95, and its necessary **凡例** (はんれい) support article
passed bounded independent textual review on signed snapshot `f59c65fd`.
The [reconciliation](n1-reviews/batch-086-reconciliation.json) preserves both
blind Claude Opus 5.5 and GPT-6.1 Sol reports, all six exact reused-file diffs,
and their evidence limits. The processes ran serially and exited normally;
each returned the exact full common **215,474-byte / 4,300-line** packet in one
serial view: two new articles, six bounded reused diffs, 71 distinct complete
JMdict families and seven complete raw character records. Returned bytes do
not certify comprehension or independent upstream retrieval.

Both new articles and all six changed passages are CLEAN for correctness,
scoped coverage and phone-text comprehensibility within this textual scope.
No actionable defect or consequential unresolved teaching claim was established.
The low-confidence 栞 quiz hypothesis was checked against actual displayed
labels, full families and the existing article; shared book context alone
does not establish an interchangeable answer. Other suggestions remain optional.
Teaching did not change, so no dependent textual confirmation was necessary.

All five source readings and their order remain intact. Only **ボン / ハン**
are selected, with linked 平凡 / 凡例 examples; explicit kun `[]` excludes the
unverified source-only **おうよ.そ** without normalizing or deleting it.
Usually-kana 凡そ and rare-kanji-spelling 凡て are recognition aliases through
stable およそ / 全て, not new word identities or rare-pronunciation claims.
The seven mapped reciprocal pairs / fourteen directions, eight direct word
guards and reused N2/N3 levels remain preserved.

Fresh non-skipped Android checks, all 31 scoped Han and four-font native/visual
checks (especially 丶 / 几), three-stroke drawing, reading/article/Back/offline
routes, combined-main validation and every publication gate remain pending.
Cmap absences are not glyph failures. This local textual checkpoint publishes
nothing: **112 accepted additions; 1,116 remaining** are unchanged.
Compatible Android `f9b59a2` or later is required; physical-phone,
general-release and whole-set acceptance remain outstanding.

## Batch 083: textually reviewed; runtime acceptance pending

Batch **凌**, source row 92, needs **凌ぐ** (しのぐ) and **凌駕** (りょうが)
as supporting articles, not an N1 vocabulary deck. No reused teaching changed.
The [textual reconciliation](n1-reviews/batch-083-reconciliation.json) preserves
independent blind Claude Opus 5.5 and GPT-6.1 Sol reports on signed teaching
`4b8bfcc4`. Both isolated processes exited normally and ran serially, each
returning the exact complete common **166,941-byte /3,425-line** packet in one
serial view: three new articles, fourteen unchanged comparison bodies,
**42 distinct complete JMdict families /44 occurrences**, and eight complete
raw character records. Returned bytes establish availability, not comprehension.
Public-source observations remain supplied coordinator evidence; the truncated,
image-dependent character entry is not historical or phonetic certification.

All three articles are CLEAN for correctness, scoped coverage and phone-text
comprehensibility within this bounded textual review. No actionable defect or
consequential unresolved textual claim remains. Two optional suggestions about
weather-phrase English and additional glosses were reconciled from exact
dictionary evidence; teaching did not change.

Full metadata **リョウ /しの.ぐ**, both selected linked rows, the two mapped
reciprocal pairs/four directions, ten additional navigation directions, three
wrong kanji choices and 17 direct word guards remain intact. Neither word has
an inferred level; missing-card 駕 stays in word metadata. Mechanical audit,
validator, fresh manifest equality and all **8,376 runtime hashes** pass.
Textual closure is not runtime acceptance or publication: fresh non-skipped
Android checks, all 29 scoped Han/four-font native and visual checks, combined
current-main, normal signing, owner fast-forward, CI and exact immutable-ZIP
acceptance remain required. Cmap absences 冫/夌/阝/隹 are pending inspection,
not established glyph failures.

The reusable helper is in approved `control` and archived with source evidence;
no optional historical session helper was accessed or new denial encountered.
Published coverage remains **109 additions; 1,119 remaining**, unchanged by this
local review checkpoint. Compatible Android `f9b59a2`+ is required; current
dedicated Android is signed `1c1b7bf4`. Physical-phone, general-release and
whole-set acceptance remain **outstanding**, with original source/review/
process/denial/OOM/read-depth/viewport limits and archive guards preserved.

## Batch 081: published for bounded owner testing

Batch **冶**, source row 90, adds necessary **冶金** (やきん, metallurgy),
not an N1 vocabulary expansion. The only reused change is one reciprocal
Common words bullet in 金. Full metadata **ヤ /い.る** remains in source
order; selected on **ヤ** and explicit empty selected kun offer only **や**.
The source-only kun explanation does not invent an ordinary modern 冶る,
and whole-word 鍛冶かじ does not establish a ジ reading. No word level is inferred.

The [textual reconciliation](n1-reviews/batch-081-reconciliation.json)
retains blind Claude Opus 5.5 and GPT-6.1 Sol reviews of unchanged teaching
`b7bf953d`: the same complete packet with **24 distinct complete JMdict
families /25 occurrences**, five raw character records and nine comparison
bodies. Supplied public-source observations are not independent reviewer
retrieval; encyclopedia/Nipponica truncation and image-dependent etymology
limits remain explicit. No consequential unresolved scoped teaching defect
remains. Five wording/comparison/citation suggestions and the conditional
溶 fallback concern are optional, not reasons for unrelated legacy edits.

The [combined-tree acceptance](n1-sources/batch-081-acceptance-audit.json)
records **372 Python tests without skips**, validator, vocabulary consistency
(2,122/2,431 reviewed pilot prompts, not full coverage), fresh manifest
`f1dd5d8b9d2ff535`, five frozen inputs, two decompressed dictionaries,
complete selected families/raw records, baseline **985 kanji /4,942 words
/985 strokes** with documented exceptions, exact **108 additions**, all
reading dispositions, quiz safeguards, **two reciprocal pairs /four
directions**, pinned seven-stroke geometry, 29 scoped Han cmaps and **8,369
runtime hashes** under unchanged budgets. Fresh main was already ancestral;
there were no teaching/tool integration changes.

Accepted [HOST evidence](n1-sources/execution-549.json) has three RealContentTest
cases and one RareHanTest case without skips; [native evidence](n1-sources/execution-551.json)
has two named terminal-status-0 cases. These receipts and the compile evidence
were reverified, not rerun. Production ContentSync imported the full signed
`95a87783` archive **once**: **1,093 kanji /5,049 words /113 N1 labels**,
zero problems, accepted parser epoch 1. Full/Lite full and curated readings
agree; sole on good log and Done 1/1, N1 selection, actual meaning feedback,
both reciprocal pairs, system Back and offline routes pass. The captured
wrong meaning labels were two (formal numeral), chrysanthemum and moreover/
also, not curated 治/台/始; the curated trio retains textual review, not
captured-use or every-random-pool certification.

The [dependent visual confirmations](n1-reviews/batch-081-visual-reconciliation.json)
use the original model sessions serially: **27 host-dispatched children each**,
one complete packet plus **25 distinct PNG groups /45 originals /20 byte
aliases**, then a zero-tool final report. All children exited before the
next family. Original 1080x2400 and returned 900x2000 payloads are preserved
separately; Claude's resource-26 compressed-history disclosure remains explicit.
All **29 Han /four production families**, including distinct 冫/氵, are
readable in bounded emulator captures; faint prose 冫 is optional polish,
and the fallback face is unknown. Complementary horizontal table states are
not all columns in one frame. The 116 individual/four whole-word Paint
assertions are not 120 PNG reads.

The final semantics dump is loading, not settled-route/persistence proof.
Seven injected reference paths, ungraded tracing, shape-only comparison and
give-up recall grade 1 do not demonstrate human handwriting, successful
recall or MLKit recognition/download; the offline model is unavailable.
The disposable synthetic source and schedule are not owner progress.
Owned emulator 5580 parent 18020/QEMU 28948 stopped; owner 5556 was untouched.
HOST-only 2-GiB initialization never entered native builds; no app/guest heap,
archive guard, learning algorithm or permission policy changed.

The [publication record](n1-sources/batch-081-publication.json) pins normally
signed accepted/integrated runtime `ca26c605`, owner-scoped normal fast-forward,
green CI **42199854453** and the exact immutable public ZIP. Every **8,369
runtime hash** and the manifest match; safe paths, per-file limits and
contributor-evidence exclusion pass. The archive has **8,391 entries**,
30,743,271 compressed /44,429,810 inflated /44,161,472 retained bytes under
unchanged 18,000-entry /42-MiB compressed /80-MiB inflated /56-MiB retained
guards. Terminal evidence CI/ZIP/owner-issue receipts are recorded separately
in the durable checkpoint.

Published coverage is **108 additions; 1,120 remaining**, with **107 necessary
support additions**, not an N1 vocabulary deck. Current counts are 1,093 kanji,
5,049 words, 113 N1 labels, 112 named-source members plus separate 妖.
Compatible Android `f9b59a2`+ is required. Physical-phone, general-release and
whole-set acceptance remain **outstanding**; original source/review/process/
denial/OOM/viewport limits are retained. Optional historical session recipes
were not accessed; there was no new permission denial. Yield before batch 082.

## Batch 080: published for bounded owner testing

Batch **冴**, source row 89, adds the necessary **冴える** (さえる) article,
not an N1 vocabulary expansion. The [textual reconciliation](n1-reviews/batch-080-reconciliation.json)
retains two blind initial reviews and original-session supplements from Claude
Opus 5.5 and GPT-6.1 Sol on unchanged teaching `3f883347`: **35 distinct initial
families /36 occurrences**, two supplementary families, four complete raw
character records and 21 comparison bodies. Original counting imprecision and
source-access limits remain explicit. No teaching change or consequential
unresolved scoped defect remains; conditional guard hypotheses were withdrawn,
and further conservative guards, wording and citation polish remain optional.

Full metadata **ゴ, コ /さ.える, こお.る, ひ.える** remains in source order.
The explicit empty on selection and sole selected kun **さ.える** offer
**さえる**. Five separate dispositions distinguish useful practice, rare
recognition-only 冴寒 and qualified source-only information. The new word has
no inferred JLPT level; no reused article is changed. All **one reciprocal
pair /two directions**, three wrong kanji choices and 15 direct word safeguards
are recorded.

The [combined-tree acceptance](n1-sources/batch-080-acceptance-audit.json) records
**372 Python tests without skips**, validator, vocabulary consistency
(2,122/2,431 reviewed pilot prompts, not full coverage), manifest freshness,
five frozen inputs, two decompressed dictionaries, full selected families/raw
records, original 985-kanji/4,942-word/985-stroke baseline with documented
exceptions, exact **107 local additions**, pinned seven-stroke geometry,
all 30 actual Han cmaps and **8,366 runtime hashes** under unchanged budgets.
Fresh main is already ancestral; no teaching/tool integration changes occur.

Accepted [HOST evidence](n1-sources/execution-540.json) has three RealContentTest
cases and one RareHanTest case without skips; [native evidence](n1-sources/execution-543.json)
has two named terminal-status-0 cases. These receipts were reverified, not rerun.
Production ContentSync imported the full signed `0d2c9aee` archive **once**:
1,092 kanji, 5,048 words, 112 N1 labels, zero problems, parser epoch 1.
Full/Lite full and curated readings agree; the sole kun good log and Done 1/1,
actual meaning feedback, N1 selection, one pair/two directions, system Back
and offline routes pass. The final semantics dump is loading, not settled-route
or persistence proof. Seven injected reference paths, ungraded tracing,
shape-only comparison and give-up recall grade 1 do not establish human
handwriting, successful recall or MLKit recognition/download; the offline
model is unavailable. The disposable schedule is not owner progress.

The [dependent visual confirmations](n1-reviews/batch-080-visual-reconciliation.json)
use the original two model families, serially: **28 host-dispatched children
each**, one complete packet plus **26 distinct PNG groups /49 originals
/23 byte aliases**, then a zero-tool final report. All children exit before
the next family. Source 1080x2400 and returned 900x2000 payloads are preserved
separately. Claude's resources 1–12 survive as its own compressed summary at
final synthesis, not live original pixels. The initial overstrict byte-equality
assertion and qualified recovery remain preserved, not a permission denial
or rejected linguistic review. All 30 Han/four production families, including
exact 冫/冱/氵, are readable in bounded captures; the fallback face is unknown.
Complementary horizontal table states are not all columns in one frame.
The 120 individual/four whole-word Paint assertions are not 124 PNG reads.
Owned emulator 5580 parent 11976/QEMU 1240 stopped; owner 5556 was untouched.
HOST-only 2-GiB initialization never entered native builds; no app/guest heap,
archive guard, learning algorithm or permission policy changed.

The [publication record](n1-sources/batch-080-publication.json) pins normally
signed accepted/integrated runtime `83297b19`, owner-scoped normal fast-forward,
green CI **42190454216** and the exact immutable public ZIP. Every **8,366
runtime hash** and the manifest `4572f7b1d0d95059` match; safe paths, per-file
limits and contributor-evidence exclusion pass. The archive has **8,388 entries**,
30,738,977 compressed /44,422,563 inflated /44,154,225 retained bytes under
unchanged 18,000-entry /42-MiB compressed /80-MiB inflated /56-MiB retained
guards. Terminal evidence CI/ZIP/owner-issue receipts are recorded separately
in the durable checkpoint.

Published coverage is **107 additions; 1,121 remaining**, with **106 necessary
support additions**, not an N1 vocabulary deck. Current counts are 1,092 kanji,
5,048 words, 112 N1 labels, 111 named-source members plus separate 妖.
Compatible Android `f9b59a2`+ is required. Physical-phone, general-release and
whole-set acceptance remain **outstanding**; original source/review/process/
denial/OOM/viewport limits are retained. Optional historical session recipes
were not accessed; there was no new permission denial or next-batch work.

## Batch 079: published for bounded owner testing

The [publication record](n1-sources/batch-079-publication.json) closes **冠**,
source row 88, with necessary **王冠** おうかん and reused **冠** かんむり.
The [reconciliation](n1-reviews/batch-079-reconciliation.json) preserves two
blind initial reviews on signed draft `0f7f20e9`: Claude Opus 5.5 and GPT-6.1
Sol, each receiving the same complete **177-family** packet and five raw
character records. Actual process exits and internal tool calls were serial;
returned bytes establish access, not equal comprehension.

Both original sessions confirmed bounded supplemental evidence without any
teaching changes: exact community vocabulary row **N2:363** supports preserved
冠 N2 metadata, and Daijisen's general-word sense 3 explicitly supports naming
the bottle closure for its crown-like shape. These close evidence gaps, not
demonstrated teaching errors. Original reports, seven optional suggestions and
coordinator-versus-reviewer source-access limits remain preserved.

Both full/curated readings **カン / かんむり**, three wrong choices, direct word
quiz safeguards and all **three mapped reciprocal pairs /six directions**
are textually closed. New 王冠 has no inferred vocabulary level; reused 冠
retains its primary reading and eight exclusions. Nine strokes exactly match
the pinned converter/SVG. The [combined-tree acceptance](n1-sources/batch-079-acceptance-audit.json)
records 372 Python tests without skips, content and vocabulary checks
(2,122/2,431 reviewed pilot prompts, not full coverage), manifest freshness,
five frozen inputs, two decompressed dictionaries, all 177 complete families,
five raw character records, baseline/link/source audits, exact **106 additions**,
pinned geometry, all 35 scoped Han cmaps and unchanged publishing budgets.
Fresh main was already ancestral; integration changed no teaching or tools.

Accepted [HOST checks](n1-sources/execution-532.json) have three RealContentTest
cases and one RareHanTest case, no skips. Accepted
[native evidence](n1-sources/execution-534.json) has two named terminal-status-0
cases. Their hashes/provenance were reverified, not rerun. Production
ContentSync imported the full signed `3fdc0bf9` archive **once**: 1,091 kanji,
5,047 words, 111 N1 labels, zero problems, accepted parser epoch 1.
Full/Lite raw and curated readings agree; both new reading grades are 3,
Done 2/2. All three pairs/six directions, system Back and offline routes pass.
Actual meaning choices were exempt/superfluous/frugal, not the full authored
冗/完/守 trio; no newly persisted meaning grade is claimed. Nine injected
reference paths, ungraded tracing, shape-only comparison and give-up recall
grade 1 are not human handwriting, successful recall or MLKit evidence.
Owned emulator 5580 parent 2004/QEMU 6712 stopped; shared 5556 untouched.

The [visual reconciliation](n1-reviews/batch-079-visual-reconciliation.json)
retains accepted original-session Claude Opus 5.5 and GPT-6.1 Sol confirmations,
each receiving the same packet and **29 unique PNG groups /57 originals
/28 byte aliases**. Source images are 1080x2400; model-visible images are
900x2000. The original Claude run remains rejected for 25 tool overlaps and
two multitool responses. One finite 31-turn serial replay passed; Claude
explicitly used its own summary for resources 1–17 and live resources 18–30.
GPT subsequently completed the packet/images serially. Both accepted executions
exited before the next reviewer; all four assigned scopes have no actionable
defect. Complete original reports, payloads and read-depth limits remain.

All **35 actual Han /four production families**, including exact **冖 / 宀**,
are readable in bounded captures; actual fallback face remains unknown.
Complementary horizontal reading-table states show both examples, not every
column in one frame. The 140 individual and eight whole-word native Paint
assertion/hash records are not 148 PNG inspections. The final tree is transient
loading, not loaded-state persistence proof. HOST-only 2-GiB initialization
never entered native builds; no app/guest heap or guard changed.

Normally signed owner-scoped fast-forward publication, green CI and the exact
immutable public ZIP verify **all 8,363 runtime hashes**, manifest
`a01eb85b17601ac0`, safe paths/per-file limits and contributor-evidence exclusion
under the unchanged 18,000-entry /42-MiB compressed /80-MiB inflated /56-MiB
retained guards. Durable helpers use control and committed/approved inputs;
optional historical session recipes were not accessed. Published coverage is
**106 additions; 1,122 remaining**, with 105 necessary support additions,
not an N1 vocabulary deck. Compatible Android `f9b59a2`+ remains required.
Physical-phone, general-release and whole-set acceptance are **outstanding**.
Checkpoint before batch 080; no batch 080 or second runner started.

## Batch 078: published for bounded owner testing

The [publication record](n1-sources/batch-078-publication.json) closes **冗**
with existing **冗談** じょうだん as its necessary support: **zero new word
articles**. The word retains its N3 level and primary reading. Both mapped
reciprocal pairs /four directions, including older **談**, and the activated
baseline pair are complete. Full and curated **ジョウ** retain source order;
kun is explicitly empty and the sole offered key is **じょう**. The additive
direct 冗談/ユーモア quiz guard preserves existing safeguards without treating
them as transitive.

The [acceptance audit](n1-sources/batch-078-acceptance-audit.json) records
fresh combined-tree validation: **372 Python tests, no skips**, validator,
vocabulary consistency (2,122/2,431 reviewed pilot prompts, not full coverage),
fresh manifest `8e06edf2b0857b26`, five frozen inputs and **78 distinct complete
JMdict families /79 occurrences** (47 lexical, 26 comparison, six related).
Six raw character records, the original 985-kanji /4,942-word /985-stroke
baseline, exact **105 additions**, the sole reading disposition, pinned
four-stroke geometry, both mapped pairs and **8,360 runtime hashes** were
reverified. Reviewed historical metadata exceptions and this batch's additive
word safeguard are explicit. Fresh main was already ancestral; integration
changed no teaching or tools.

The [text reconciliation](n1-reviews/batch-078-reconciliation.json) retains
blind initial **claude-opus-5.5 /gpt-6.1-sol** reviews and serial original-session
confirmations. Minor **078-C1** is resolved: qualify the literal polite
negative and separately explain conversational 冗談じゃない as rejection.
The unsupported extension of colloquial evidence to a polite remedy is
withdrawn, not silently adopted. No consequential scoped teaching defect
remains; optional suggestions stay optional.

The [visual reconciliation](n1-reviews/batch-078-visual-reconciliation.json)
retains two serial, internally serial dependent confirmations. Each reviewer
received the common source/fixture packet and **24 unique PNG groups covering
43 originals through 19 exact-byte aliases**. Actual tool-returned images
were **900x2000**, not the original 1080x2400; returned bytes are preserved.
All **27 actual scoped Han**, four production font families, focused
**冖 /几 /冗 /元 /兄 /見 /口 /目** and whole-word 冗談 were readable in
these bounded captures. Actual fallback face and physical-phone rendering
remain unknown. Optional glossary/citation/stroke-label observations and the
final transient loading-tree limitation remain recorded.

Accepted [HOST evidence](n1-sources/execution-524.json) has **RealContentTest
three cases +RareHanTest one case, zero skips**. Accepted
[native evidence](n1-sources/execution-526.json) has **two named terminal-status-0
cases**. Their hashes/provenance were reverified, not rerun. Production
ContentSync imported the complete signed `7fb6c463` envelope **once**:
1,090 kanji /5,046 words /110 N1, zero problems, accepted parser epoch 1.
Full/Lite readings agree; sole じょう persisted Good and Done 1/1. Both
mapped pairs/four directions, system Back, offline routes, selection and
meaning feedback passed. Actual meaning choices were stackmates, not authored
元/兄/見; no newly persisted meaning grade is claimed. Four reference-derived
touch strokes, ungraded tracing and give-up recall Again are not human
handwriting, successful recall or MLKit evidence. Only the owned emulator
5580 was stopped; shared 5556 was untouched. HOST-only 2-GiB initialization
never entered native builds; no app/guest heap or archive guard changed.

Normally signed owner-scoped fast-forward publication, green CI and the exact
immutable public ZIP verify all **8,360 runtime hashes**, manifest equality,
safe paths, per-file limits and contributor-evidence exclusion under unchanged
18,000-entry /42-MiB compressed /80-MiB inflated /56-MiB retained guards.
Published **105/1,228 additions; 1,123 remain**: current **1,090 kanji /5,046
words /110 N1-labelled /109 named-source members plus separate 妖**.
The 104 necessary support additions are not the deferred N1 vocabulary deck.
Compatible Android `f9b59a2+` is required; physical-phone, general-release and
whole-set acceptance remain outstanding. Historical source/review/process/
permission/OOM/lookup/read-depth limitations are preserved. Reusable helpers
are in control and archived with this batch; optional prior-session recipes
are not required inputs.

## Batch 078 source checkpoint (historical)

The [source packet](n1-sources/batch-078-progress.json) selects **冗**, source
row 87, after batch 077's verified publication. It retains **78 distinct
complete JMdict families** (79 occurrences across lexical, comparison and
related packets), six complete raw character records and explicit decisions
for every extracted family. The sole sourced reading **ジョウ** is proposed
for practice through existing **冗談** じょうだん, whose N3 vocabulary level
and examples remain unchanged. No new supporting word article is necessary.

The [preparation audit](n1-sources/batch-078-preparation-audit.json) enumerates
both mapped reciprocal pairs /four directions, two reused articles and one
proposed additive direct 冗談/ユーモア quiz guard. Existing 洒落 and
ふざける guards are preserved, not treated as transitive protection.
The pinned canonical SVG has four paths matching KANJIDIC2; geometry has not
been converted. The proposed/affected-text font inventory contains 29 Han:
exact **冖 /几** lack glyphs in all three main bundled cmaps, outside
RareHan ranges. This records a later native fallback-inspection requirement,
not glyph failure or rendering acceptance.

All 8,358 runtime payload hashes and manifest `2944928c13e2165a` remain
unchanged. This is a normally signed local source checkpoint, not a runtime
draft, independent review, fresh Android/native result or publication.
Published coverage remains **104/1,228 additions; 1,124 remain**. The next
checkpoint drafts this same bounded batch only; all original review,
validation, native, publication and archive gates remain. Compatible Android
`f9b59a2+` is required; physical-phone/general-release and whole-set acceptance
remain outstanding. Reusable preparation code resides in the dedicated
control workspace and is archived with this packet; optional historical
session-state helpers are not required inputs.

## Batch 077: published for bounded owner testing

The [publication record](n1-sources/batch-077-publication.json) closes **冒**
and necessary **冒す** おかす. Existing **冒険** ぼうけん keeps its N3
word level; only its component link and older **険**'s reciprocal link
change. All **three mapped reciprocal pairs /six directions** and the one
activated baseline pair are present. Full and selected **ボウ /おか.す**
retain source order and offer **ぼう /おかす**. The support article has
no inferred vocabulary level.

The [acceptance audit](n1-sources/batch-077-acceptance-audit.json) records
fresh combined-tree validation: **372 Python tests, no skips**, validator,
vocabulary consistency (2,122/2,431 reviewed pilot prompts, not full coverage),
fresh manifest `2944928c13e2165a`, five frozen inputs, **40 distinct complete
JMdict families**, two raw character records, baseline metadata, pinned
nine-stroke geometry, reading/quiz/link audits, 39 actual scoped Han cmaps
and **8,358 runtime hashes**. Fresh main was already ancestral; no teaching
or tool merge changes required additional review. The initial local audit's
38-versus-39 inventory assertion and correction remain recorded: reviewed
metadata-only 攻 adds the 39th character without changing teaching prose.

The [text reconciliation](n1-reviews/batch-077-reconciliation.json) retains
blind initial **claude-opus-5.5 /gpt-6.1-sol** reviews and serial original-session
confirmations. One minor conservative direct **攻める** quiz safeguard
was added to the new word and confirmed by both. GPT's disagreement that
the earlier absence was necessarily defective remains explicit; this is
not an unrestricted synonym claim. No consequential scoped teaching defect
remains.

The [visual reconciliation](n1-reviews/batch-077-visual-reconciliation.json)
retains two serial, internally serial dependent confirmations, each reading
the common source/fixture packet and **33 unique PNG groups covering 54
originals through 21 exact-byte aliases**. Tool-returned images were
900x2000, not the original 1080x2400. All 39 Han across four production
families, focused look-alikes and both words are legible in these bounded
captures; actual fallback faces and physical-phone rendering remain unknown.
Optional おか-lure, alias and final loading-tree limitations are preserved.

Accepted [HOST516](n1-sources/execution-516.json) **3+1 non-skipped cases**
and [native518](n1-sources/execution-518.json) **two named terminal-status-0
cases** were reverified, not rerun. Production ContentSync imported the full
native Git envelope once: **1,089 kanji /5,046 words /109 N1**, zero problems.
Both curated readings, all mapped links, System Back and offline routes pass.
Nine reference-derived injected strokes, ungraded trace and recall Again
are not human handwriting, successful recall or MLKit evidence. Actual
meaning options were stackmates, not a fresh native exercise of the authored
日/目/官 distractors; their textual audit remains applicable.

The normally signed accepted publication has green CI and an immutable
public ZIP verifying all 8,358 runtime hashes and unchanged archive guards.
Terminal evidence publication is tracked separately in control. Published
coverage is **104/1,228 additions; 1,124 remain**. The 104 necessary support
articles are not N1 vocabulary expansion. Compatible Android `f9b59a2+`
is required; physical-phone, general-release and whole-set acceptance remain
outstanding. Earlier source/draft records below are historical.

## Batch 077 source checkpoint (historical)

The [source packet](n1-sources/batch-077-progress.json) freezes **冒**,
source row 86, after batch 076's verified publication. It retains **40
distinct complete JMdict families** (29 lexical and 11 comparison) and two
raw character records, inspected by the coordinator, not independently
reviewed. Reuse actual **冒険** ぼうけん with its N3 word level intact;
propose only necessary **冒す** おかす for the native reading, without
inferring a word level.

Keep full **ボウ /おか.す** and propose both useful practice keys. The
[dictionary evidence](n1-sources/batch-077-source-evidence.json) separates
braving danger from passive disease harm, desecration and taking a surname.
侵す and 冒す overlap in harmful-effect uses: the practical
危険を冒す /罪を犯す contrast is not a universal spelling partition.
Three all-mapped reciprocal pairs include older **険**, not only the new
card's links; the proposed reused edits are navigation only.

The pinned SVG has **nine paths**, matching the dictionary, but is not yet
converted or drawing-accepted. Preserve classical radical **冂13**, not
the separately recorded Nelson 日72. Both **冂** and inherited **阝**
are absent from all three main font cmaps and outside RareHan ranges;
that is a later native/visual inspection obligation, not a demonstrated
missing glyph. The 35-Han proposed-text inventory must be repeated on
the eventual complete runtime draft.

This checkpoint adds **no runtime content** and closes no review gate.
Published coverage remains **103/1,228 additions; 1,125 remain**.
Compatible Android `f9b59a2+` is required; physical-phone, general-release
and whole-set acceptance remain outstanding.

## Batch 076: published for bounded owner testing

The [publication record](n1-sources/batch-076-publication.json) closes **兼**
and necessary **兼任** けんにん, with two exact navigation links in existing
**兼ねる** and one Common words bullet in older **任**. All **three mapped
reciprocal pairs /six directions** and the activated baseline pair are
present. The new word has no inferred vocabulary level and directly excludes
兼ねる for their overlapping role senses. Earlier draft/source checkpoints
below remain historical, not the current publication status.

The [acceptance audit](n1-sources/batch-076-acceptance-audit.json) records fresh
combined-current-main validation: **372 Python tests, no skips**, validator,
vocabulary consistency (2,122/2,431 reviewed pilot prompts, not full coverage),
fresh manifest `8bd0a375668bee11`, five frozen inputs, **75 distinct complete
JMdict families**, five raw character records, baseline metadata and geometry.
All three reading dispositions, pinned ten-stroke conversion, mapped links,
41 actual scoped Han cmaps, **8,355 runtime hashes** and original archive
budgets pass. Fresh main was already ancestral; no teaching/tool merge
changes required new review. The initial local acceptance-recipe selector
failure and its bounded recovery are retained, not a content correction.

The [text reconciliation](n1-reviews/batch-076-reconciliation.json) records
blind initial **claude-opus-5.5 /gpt-6.1-sol** reviews of one frozen snapshot,
both complete new articles and exact changed reused passages, all three
facets. Initial and confirmation processes/internal reads were serial.
One minor attachment-wording finding was resolved and confirmed by both
original sessions: を can mark an additional post or two posts joined
with と. Full **ケン /か.ねる・-か.ねる** order remains intact; curated
**ケン /か.ねる** yields **けん /かねる**. The valid kana-preferred difficulty
suffix has its own qualified row but no duplicate reading/mastery key.

Execution 507's **RealContentTest three cases /RareHanTest one case**, no
skips, and execution 509's **two named native terminal-status-0 cases**, no
skips, are retained and hash-reverified, not rerun. Production ContentSync
imports the full signed archive **once**: **1,088 kanji /5,045 words /108 N1**,
zero problems, accepted parser epoch 1. Both curated kinds persist correct
feedback/Done without duplicate suffix logs. Three pairs/six directions,
System Back, offline routes, selection/meaning feedback and ten reference-
injected strokes followed by ungraded trace/recall Again pass. This is not
human handwriting, successful recall, MLKit, a new persisted meaning grade
or physical-phone evidence. Only the owned emulator was stopped.

The [bounded visual reconciliation](n1-reviews/batch-076-visual-reconciliation.json)
accepts all scoped surfaces and **41 Han /four production families /two
words**, with no actionable defect. Three reviewer processes exited serially.
Original Claude's two concurrent PNG reads/one overlap remain noncompliant
with its original flag false; the same-session serial two-image correction
inherits the other 32, not a fresh all-serial review. GPT's 34 unique images
and four text returns were serial without repeats/overlaps. **57 original
captures /34 unique /23 duplicates** are not 57 fresh views. Complementary
table viewports expose the targets; actual fallback-face identity and
every-phone readability are not certified. The extra word-to-word link was
visible but not separately native-traversed.

Normally signed accepted/integrated runtime `80e40988` is owner-fast-forward
published; its exact CI is green and immutable public ZIP verifies every
runtime hash: **8,377 entries /30,723,215 compressed /44,394,859 inflated
/44,126,521 retained bytes**, within unchanged 18,000 /42 MiB /80 MiB /56 MiB
guards. Terminal evidence publication is checked separately in the checkpoint.
Published coverage is **103/1,228 additions; 1,125 remain**, with **108
N1-labelled cards /107 named-source members plus separate 妖**. The 103
necessary supports are not an N1 vocabulary deck. Compatible Android
`f9b59a2+` is required; physical-phone, general-release and whole-set
acceptance remain outstanding. No batch 077 started here.

### Preserved unreviewed draft checkpoint

The bounded runtime draft adds **兼**, necessary **兼任** けんにん and
the pinned ten-stroke conversion. It adds only two navigation links to
existing **兼ねる** and one Common words bullet to older **任**.
All **three all-mapped pairs /six directions** are present; the existing
N2 word's metadata and original exclusions are unchanged. The new word has
no inferred vocabulary level and directly excludes 兼ねる for their
overlapping role meanings.

Full **ケン /か.ねる・-か.ねる** order remains intact. Selected ケン and
か.ねる each have an own linked row; the valid kana-preferred difficulty
suffix has a separate qualified row but no duplicate reading key.
The actual draft, its full Han inventory, source/baseline/link/quiz audits
and limits are recorded in [execution 505](n1-sources/execution-505.json).
This is **one drafted, zero review-closed or published** batch-076 cards.
Two serial blind different-family reviews are next; no new Android/native
or physical-phone acceptance is claimed. Published coverage stays
**102/1,228; 1,126 remain**. No unreviewed content is pushed.

### Preserved source-preparation checkpoint

The [source packet](n1-sources/batch-076-progress.json) freezes **兼**,
source row 85, after batch 075's verified publication. It retains **75
distinct complete JMdict families** (70 lexical and five comparison)
and five raw character records, all inspected by the coordinator, not
independently reviewed. Reuse actual **兼ねる** かねる with its N2 word
level and original exclusions; propose only necessary **兼任** けんにん
for the on-reading, without inferring a vocabulary level.

Keep full **ケン /か.ねる・-か.ねる** source order. Proposed practice
selects ケン and か.ねる; the valid suffix gets its own qualified row
but not a duplicate normalized かねる question. The existing article
already distinguishes combined functions/posts from the kana-preferred
masu-stem difficulty construction and ～かねない possibility. These
are not interchangeable translations or independent reading-mastery events.
The [public-source evidence](n1-sources/batch-076-source-evidence.json)
also verifies concurrent-post を and the separate beforehand branch.

Three all-mapped reciprocal pairs include older **任**, not just the
new card's two support links. The pinned source SVG has ten paths matching
the dictionary, but is not yet converted or drawing-accepted. Its radical
annotation places the 八 variant at the **top**; do not copy 典's
bottom-strokes explanation. Proposed-text cmap evidence is not native glyph
acceptance; reinventory the complete eventual draft.

This checkpoint creates no runtime card or support article and claims no
independent review, fresh Android/native acceptance or publication. Published
coverage remains **102/1,228 additions; 1,126 remain**. Later quality gates,
compatible Android `f9b59a2+` and outstanding physical-phone/general-release/
whole-set qualifications remain unchanged.

## Batch 075: published for bounded owner testing

The [publication record](n1-sources/batch-075-publication.json) closes **典**
and necessary **香典** こうでん, with ten exact reused passages, four activated
baseline pairs and **twelve all-mapped reciprocal pairs /24 directions**.
Both **テン・デン** are selected; full **テン・デン /ふみ・のり** source order
remains unchanged, with the qualified lookup readings retained but unoffered.
The preserved textual/source checkpoints below describe their earlier state,
not the current publication status.

The [acceptance audit](n1-sources/batch-075-acceptance-audit.json) records fresh
current-main validation: **372 Python tests, no skips**, validator, vocabulary
consistency (2,122/2,431 reviewed pilot prompts, not full coverage), fresh
manifest `2759d7b13c89eb8f`, frozen inputs, **196 distinct complete JMdict
families /198 occurrences**, twelve raw character records, baseline metadata
and geometry, all four reading dispositions and exact pinned eight-stroke
conversion. All **8,352 runtime hashes** and unchanged archive budgets pass.
The freshly fetched main was already ancestral; no teaching/tool merge
changes required new review.

Execution 499's **RealContentTest three cases /RareHanTest one case**, no skips,
and execution 501's **two named native terminal-status-0 cases**, no skips,
are retained and hash-reverified, not rerun. Production ContentSync imported
the complete signed archive **once**: **1,087 kanji /5,044 words /107 N1**,
zero problems, accepted parser epoch 1. Actual two on-keys persist correct
feedback/Done without kun logs; all twelve reciprocal pairs, System Back,
offline routes and eight reference-injected strokes followed by ungraded
trace/recall Again pass. This is not human handwriting, successful recall,
MLKit, a new persisted meaning grade or physical-phone evidence.

The [bounded visual reconciliation](n1-reviews/batch-075-visual-reconciliation.json)
accepts all scoped surfaces and **117 Han** across four production families,
including **亅・厂・奠・艹**, with no actionable defect. All four reviewer
processes exited sequentially. Original Claude concurrent reads and GPT's
partial-image/repeated-read history remain disclosed: Claude's subsequent
single-packet correction does not erase the breach; GPT's **27 inherited
and 24 fresh recovery images** complete the 51-image scope, not 51 fresh reads.
The **111 source PNGs /51 unique captures /60 duplicates** are not 111 fresh
scenes. Complementary horizontally scrolled tables expose the targets;
fallback-face identity and every-phone readability are not certified.

Normally signed accepted/integrated runtime `06b8ae57` is owner-fast-forward
published; its exact CI is green and immutable public ZIP verifies every
runtime hash: **8,374 entries /30,718,400 compressed /44,386,043 inflated
/44,117,705 retained bytes**, within unchanged 18,000 /42 MiB /80 MiB /56 MiB
guards. Terminal evidence publication is checked separately in the checkpoint.
Published coverage is **102/1,228 additions; 1,126 remain**, with **107
N1-labelled cards /106 named-source members plus separate 妖**. The 102
necessary supports are not an N1 vocabulary deck. Compatible Android
`f9b59a2+` is required; physical-phone, general-release and whole-set
acceptance remain outstanding. No batch 076 started here.

### Preserved textual checkpoint

The bounded runtime draft now adds **典**, its pinned eight-stroke
geometry and only necessary **香典** こうでん. Full metadata keeps
テン・デン /ふみ・のり in source order; both on-readings have their own
linked practice row and `quizKunyomi: []` leaves the qualified native
lookup readings unoffered. Four exact reused component links and six
older-kanji navigation edits complete twelve all-mapped reciprocal
pairs, without changing old identities, levels, readings or exclusions.
The three new-word exclusions are direct gift/contribution-label
safeguards, not a transitive group.

The [text reconciliation](n1-reviews/batch-075-reconciliation.json)
retains independent Claude Opus 5.5 and GPT-6.1 Sol initial reports on
the same signed draft `f5b70805`, covering both complete new articles
and all ten changed reused passages. Both received all thirty assigned
ranges, including 196 complete dictionary families and twelve raw
character records. Neither established an actionable teaching defect;
three Claude suggestions remain optional. No teaching changed.

Reviewer processes were serial, with each complete report preserved
before the next launch. **Claude's initial internal reads were not serial:**
eight multi-tool responses produced thirty overlapping tool starts,
contradicting its original report. The immutable execution record retains
that deviation. Its original-session, single-resource confirmation
explicitly corrects the false serial claim and confirms the bounded
teaching with one actual read. It does not erase the initial history or
claim a fresh complete-family rereview. GPT's initial tools were serial.
Returned bytes and agreement are not comprehension or native certification.

Execution 497's [draft audit](n1-sources/batch-075-draft-audit.json)
remains the complete scoped Han/cmap and baseline evidence; execution
498 reruns the batch audit, all 372 Python tests, vocabulary consistency,
manifest freshness and unchanged archive budgets. This is a **local
text-review checkpoint**, not native acceptance or publication.
Fresh non-skipped Android checks, actual fallback/article/drawing/routes
for this batch, bounded independent visual review and all current-main/
publication gates remain. In particular, inspect the actual scoped
奠/亅/厂/艹 glyphs; cmap absence alone is not a failure.
Published coverage stays **101/1,228 additions; 1,127 remain**.

### Preserved source preparation

The [source packet](n1-sources/batch-075-progress.json) freezes **典**,
source row 84, after batch 074's verified publication. Complete evidence
retains **174 lexical /24 comparison family occurrences**, representing
**196 distinct complete JMdict families**, and twelve raw KANJIDIC2
character records. All recorded ranges and twenty existing articles were
returned to the coordinator; these source reads are not independent review.

Reuse actual **典型** てんけい, **古典** こてん, **百科事典**
ひゃっかじてん and **辞典** じてん, preserving their independently
sourced easier levels, primary readings, identities and exclusions.
Propose only necessary **香典** こうでん, a funeral condolence gift,
usually money, without an inferred vocabulary level. Its alternate
**香奠** has a spelling-local rare-form flag, not a rare-pronunciation
claim. The [public-source evidence](n1-sources/batch-075-source-evidence.json)
distinguishes actual dictionary bodies from omitted headings, irrelevant
homograph redirects and the bounded raw-page retrieval.

Preserve full **テン・デン /ふみ・のり** source order. Proposed practice
selects both on-readings with their own linked examples, and no kun-reading.
Retain **ふみ** explicitly as source-only lookup information in this lesson:
the separate literary 文/書 family does not establish a 典 spelling.
JMdict does recognize **典 のり** among rule/law spellings, but this
packet selects no practical linked support for it. Nonselection is not a
claim that either reading is nonexistent, incorrect or names-only.
Dictionary compounds do not license a universal translation, voicing rule,
historical origin or assignment of every shared-family sense to 典.

The proposed all-mapped navigation has **twelve reciprocal pairs /24
directions**, including every available component of the four reused words
and 香典. Seven directions already exist; seventeen are planned through
the new card/word, four exact component links and six narrow older-kanji
navigation edits. Three direct new-word quiz safeguards concern the actual
broad gift/contribution labels, not a transitive exclusion clique.

The [preparation audit](n1-sources/batch-075-preparation-audit.json)
verifies all frozen hashes, complete extractions, exact source membership,
the original baseline metadata/strokes and all **8,349 unchanged runtime
hashes**. The pinned **05178** SVG has eight ordered paths matching the
dictionary; it has not been converted. Proposed/affected text contains
127 Han. All three main bundled cmaps lack **奠**, plus pre-existing
isolated **亅・厂・艹** in affected older articles. All are outside the
RareHan ranges. Absence is not a glyph failure; the later actual-draft
inventory and native/visual fallback inspection remain required.

This is a signed **local source-preparation** checkpoint with zero batch-075
drafted, review-closed or published rows. No runtime, app, tool, media,
reviewer, fresh Android/native run, push or batch 076 is included.
The next checkpoint authors only this bounded runtime draft. Two serial
blind model-family reviews, reconciliation and all later acceptance/
publication gates remain. Published coverage stays **101/1,228 additions;
1,127 remain**: 1,086 kanji, 5,043 words and 106 N1-labelled cards.
The 101 necessary supports are not an N1 vocabulary deck. Compatible
Android `f9b59a2+` is required; physical-phone, general-release and whole-set
acceptance remain outstanding.

## Batch 074: published for bounded owner testing

The [publication record](n1-sources/batch-074-publication.json) closes **免**
and necessary **免れる**, with exact reused component links in **免許**
and **免税** and the narrow **許** example. All five mapped pairs link both
ways. Existing easier word levels and metadata are unchanged; three direct
new-word quiz exclusions do not create an exclusion clique.

The [textual reconciliation](n1-reviews/batch-074-reconciliation.json) and
[dependent visual reconciliation](n1-reviews/batch-074-visual-reconciliation.json)
retain original **claude-opus-5.5 / gpt-6.1-sol** reports and exact scope.
Both blind initial reviews returned all 26 assigned ranges on the same
signed teaching snapshot. Initial Claude's one concurrent small 兄/元 read
remains disclosed; subsequent original-session confirmations and both visual
passes were internally serial, and all reviewer processes exited serially.
No actionable teaching or rendering defect remained within the bounded scope.
The visual confirmations are not new blind initial reviews.

Fresh combined acceptance passed **372 Python tests without skips**, validation,
pilot vocabulary consistency (2,122/2,431 reviewed prompts, not full coverage),
manifest freshness, frozen sources, 182 distinct complete dictionary families,
eight raw character records, baseline metadata/strokes, all mapped links,
generated geometry, authored-Han cmaps and original archive guards.
The [acceptance audit](n1-sources/batch-074-acceptance-audit.json) preserves
the initial helper font-field error and corrected audit without runtime edits.
Full **メン /まぬか.れる /まぬが.れる** source order is unchanged.
Both native pronunciations are valid; selecting only まぬが.れる for practice
avoids duplicate variant questions, not a purported rare or incorrect form.

Inherited fresh Android **3 RealContentTest + 1 RareHanTest** cases passed
without skips. Native attempt 3 passed both named cases with terminal status 0
in 128.836 seconds: one production ContentSync import of the complete signed
Git archive, both curated reading kinds persisted, all five reciprocal pairs,
System Back/offline/N1 routes and reference-touch drawing. All 43 authored Han,
including isolated 儿, were readable across four production font families.
The 57 original PNGs contain 32 unique byte streams, not 57 independent scenes;
returned images and static routes are not every-viewport, fallback-face,
human-handwriting, physical-phone or measured-learning evidence.
Original capture-loss and prelaunch ownership-refusal attempts remain archived.

Normally signed runtime acceptance `bf5b20bf11dd394326b02ff38288c6ae6b6d3e6f`
was owner-fast-forwarded to main. Its exact CI is green and its immutable
public ZIP preserves every **8,349 runtime hash**, with 8,371 entries,
30,713,642 compressed / 44,377,402 inflated / 44,109,064 retained bytes.
Contributor evidence stays in Git, outside runtime ZIPs.

Published coverage is **101/1,228 additions; 1,127 remain**:
1,086 kanji, 5,043 words and 106 N1-labelled cards, with 105 named-source
members plus the separate 妖 exception. The 101 necessary support articles
are not an N1 vocabulary deck. Compatible Android `f9b59a2+` is required;
physical-phone, general-release and whole-set acceptance remain outstanding.
This publication preceded batch 075's source preparation above.

### Historical local unreviewed draft checkpoint

The [source packet](n1-sources/batch-074-progress.json) bounds the next batch
to **免**, frozen source row 83, after batch 073's verified publication.
Complete evidence retains **173 lexical /8 comparison /5 support-comparison
family occurrences**, with **182 distinct complete JMdict families** and
eight raw KANJIDIC2 character records. These are coordinator source reads,
not independent review or accepted teaching.

Reuse actual **免許** めんきょ and **免税** めんぜい, preserving their
easier vocabulary levels, identities and existing exclusions. Propose only
the necessary native support **免れる**, primary まぬがれる, without
inferring a vocabulary level. Preserve full source reading order
**メン /まぬか.れる /まぬが.れる**; practice proposes メン and
まぬが.れる, not duplicate variant questions for one verb.
Both native pronunciations are valid: nonselection is not a rarity or
incorrectness claim. The [public-source record](n1-sources/batch-074-source-evidence.json)
also preserves JMdict's transitive versus Nikkoku's intransitive classification.
Teach the actual **unwelcome event を免れる** construction and ichidan forms,
not an unqualified classification or an absolute 逃れる/免れる division.

The proposed all-mapped link plan has **five pairs/ten directions**,
including baseline 許 and 税. Three directions already exist; the future
draft needs both word-to-免 component links, one narrow 許 reciprocal
example and the new card/support links. The pinned KanjiVG source has
eight paths matching the dictionary; no geometry has been converted.
The [preparation audit](n1-sources/batch-074-preparation-audit.json) verifies
all frozen hashes, unchanged runtime payloads and baseline metadata.
Its 60 proposed/affected Han are in all three bundled cmaps except 儿;
cmap evidence is preliminary, not rendering acceptance.
The future actual draft must be inventoried again, including isolated 儿
fallback, before its later Android/native/visual gates.

The later [draft audit](n1-sources/batch-074-draft-audit.json) records
**one drafted row, zero review-closed or published batch-074 rows**:
new 免 and necessary 免れる, both existing component links, and the narrow
許 reciprocal example. All five mapped pairs now link both ways. The
unchanged pinned converter generated eight strokes; full reading metadata
and its order are preserved, with separate rows for both native variants.
The new word has direct quiz guards against 助かる, 逃げる and 避ける,
not an inferred transitive exclusion clique.

The source-preparation statements above are historical proposals, not a
claim that the source checkpoint already contained teaching or geometry.
The actual draft's Han/font inventory and baseline/source/link/quiz checks
are recorded in that draft audit. Cmap presence is not rendering acceptance;
isolated 儿 still needs its later fallback inspection.

Published coverage stays **100/1,228 additions; 1,128 remain**:
1,085 published kanji, 5,042 published words and 105 published N1-labelled
cards. The local draft has 1,086 kanji, 5,043 words and 106 N1-labelled cards.
The 100 published necessary supports are not an N1 vocabulary deck.
This is a signed **local unreviewed** checkpoint, not permission to push.
No reviewer, Android/native check, publication or batch 075 is claimed.
Two serial blind model-family reviews, reconciliation and all later
Android/native/current-main/CI/exact-public-ZIP gates remain required.
Compatible Android `f9b59a2+` is required; physical-phone, general-release
and whole-set acceptance remain outstanding.

## Batch 073: historical textual checkpoint before publication

The [textual reconciliation](n1-reviews/batch-073-reconciliation.json) preserves
independent blind initial reviews by **Claude Opus 5.5** and **GPT-6.1 Sol**
on signed teaching snapshot `c8c2a0ba7dfc794feac5362fcfefa41e8d33ee5a`.
Both reviewed complete **克**, the exact **克服** component link and the new
**服** sentence for correctness, scoped coverage and phone-text comprehensibility.
Both returned all **19 assigned local ranges**, including all **25 distinct
complete JMdict families** and **eight raw character records**. Actual reviewer
processes and internal tools were serial; Claude exited and its complete
report/execution/coverage archive was saved before GPT launched.

No teaching correction was required. Claude's optional shape/克明 additions
are nonblocking. Its historical enemy-submission observation does not contradict
the unchanged modern qualification that 克服 is **not a general word** for
territorial conquest; neither the teaching nor this review asserts historical
nonexistence. Original reports, public-page truncations and the assignment's
line-23 versus actual line-24 link location are preserved explicitly.

Fresh checks passed **372 Python tests without skips**, validation, vocabulary
consistency, manifest freshness, all **8,346 runtime hashes**, source membership,
baseline metadata/strokes, both mapped reciprocal pairs and original budgets.
The [execution record](n1-sources/execution-482.json) retains exact receipts.
This is **one textually review-closed row, zero accepted/published batch-073
rows**, not native-app or physical-phone evidence. Fresh Android, isolated
**儿** fallback, drawing, N1 routes and visual confirmation remain next gates.
Published coverage remains **99/1,228 additions; 1,129 remain**. No push or
batch 074 was attempted; compatible Android `f9b59a2+` and outstanding
physical-phone/general-release/whole-set acceptance remain unchanged.

### Historical unreviewed draft checkpoint

The [source packet](n1-sources/batch-073-progress.json) bounds the next batch
to **克**, frozen source row 82. Complete applicable evidence contains
**22 lexical /7 comparison family occurrences, 25 distinct JMdict families**,
and eight full raw character records. These are coordinator source reads,
not independent review or accepted teaching.

Reuse actual **克服** こくふく for selected **コク**; no new support article
is necessary. Preserve **か.つ** as qualified reference information, with
rare-spelling **克つ** and the attested self-control phrase **己に克つ**
おのれにかつ; rarity concerns the standalone spelling, not pronunciation.
The [public-source record](n1-sources/batch-073-source-evidence.json) separates
the inspected verb sense from an irrelevant redirect and failed phrase URL.
The draft adds an exact **克服** component link and a narrow **服**
reciprocal example: two all-mapped pairs/four directions, including the
already-present word-to-服 link. All easier metadata and levels are preserved.

The new **克** card retains full **コク /か.つ** metadata in source order;
practice selects only **コク** through existing **克服**, with explicit empty
kun selection. Seven-stroke geometry is generated from the pinned KanjiVG
SVG by the unchanged converter. The [draft audit](n1-sources/batch-073-draft-audit.json)
and [execution record](n1-sources/execution-481.json) preserve source, exact
runtime changes, actual-text fonts, baseline metadata, quiz and link checks.
Bundled cmaps contain 克; isolated radical 儿 still needs later actual
native fallback inspection. Cmap absence is not a glyph failure.

This is **one drafted row, zero review-closed or published 073 rows**.
No reviewer or fresh Android/native check has run for this checkpoint;
no unreviewed content is pushed. Earlier deferred source rows stay pending.
Published coverage remains **99/1,228 additions; 1,129 remain**. Compatible
Android `f9b59a2+`, the original review/publication gates and outstanding
physical-phone/general-release/whole-set acceptance remain unchanged.

## Batch 072: published for bounded owner testing

The [publication record](n1-sources/batch-072-publication.json) verifies normally
signed accepted/runtime commit `8b385b89919ef904af6dfdb4b8a8f4fdb79ca775`,
[green CI 42121818907](https://github.com/stop-cran/learning-japanese/actions/runs/42121818907),
and every **8,344 runtime hash** in its immutable public ZIP. The archive has
**8,366 entries /30,706,323 compressed /44,364,191 inflated /44,095,853 retained
bytes**, within unchanged 18,000-entry /42-MiB /80-MiB /56-MiB publishing
guards; contributor evidence remains in Git, excluded from runtime archives.
Terminal evidence publication receives its own CI/ZIP verification before
checkpoint closure. No teaching or tool integration change was needed.

Published coverage is **99/1,228 additions; 1,129 remain**. Current content
contains **1,084 kanji /5,042 words /104 N1-labelled cards**, including 103
named-source members plus the separate 妖 exception. The 100 necessary
support additions are not an N1 vocabulary deck. Batch 073 has not started.
Compatible Android `f9b59a2+` is required; physical-phone, general-release and
whole-set acceptance remain outstanding.

### Combined-tree acceptance

The [combined acceptance record](n1-sources/batch-072-acceptance-audit.json)
closes local acceptance of **充**, necessary **充てる**, and the exact reused
**拡充** component link. Fresh main `05dd4cc5` was already ancestral; teaching,
tools and runtime remained identical to the reviewed snapshot. Fresh checks
passed **372 Python tests without skips**, validation, vocabulary consistency,
manifest freshness, all **8,344 runtime hashes**, original archive budgets,
baseline preservation and exact **99-addition** membership. Mechanical source
checks reproduced **101 distinct complete JMdict families /109 occurrences**,
11 raw character records, all three reading dispositions, two reciprocal
pairs/four directions, pinned six-stroke geometry and actual-text font cmaps.
These byte checks are not a fresh linguistic review.

[Native acceptance](n1-sources/execution-477.json) passed both named cases with
terminal status 0 in **100.843 seconds**. Production ContentSync imported the
full signed Git archive once: **1,084 kanji /5,042 words /104 N1-labelled
cards**, no problems, reading-parser epoch 1. Both curated reading kinds
persisted Good grades; source-only み.たす remained transported but unoffered.
The [dependent visual confirmation](n1-reviews/batch-072-visual-reconciliation.json)
records serial original Claude/GPT sessions, each receiving 24 assigned images,
the complete 536-line fixture, log, route and three complete context files.
The 48 returned image payloads cover 24 unique source captures among 44
archived PNG files; 20 duplicates are not new visual inspections. No
actionable teaching/rendering defect was established. Complementary table
views expose all reading labels/examples despite horizontal clipping; actual
fallback-face identity, every viewport/device, human handwriting/recall and
physical-phone acceptance are not established. Original limitations remain.

Android 475, native 477 and visual 478 evidence was hash/provenance-checked,
not redundantly rerun. The publication record above closes the subsequent
normal signing, owner fast-forward, CI and immutable ZIP gates; this does not
establish physical-phone, general-release or whole-set acceptance.

### Historical textual checkpoint before later acceptance

The same signed teaching snapshot `5544e65205879a67b9fc7a127bb6ef4a15152069`
received independent initial reviews from **Claude Opus 5.5**
(`claude-opus-5.5`) and **GPT-6.1 Sol** (`gpt-6.1-sol`), serially.
Both reviewed complete **充** and necessary **充てる**, plus the exact
link-only reused **拡充** passage, for correctness, scoped coverage and
phone-text comprehensibility. Both found no actionable defect; no teaching
fix was required. The [reconciliation](n1-reviews/batch-072-reconciliation.json)
preserves complete original reports, actual sessions/models, optional
suggestions and source limitations.

Both processes exited normally, with the first report/execution/coverage
archived before the second launch; all internal tool calls were also serial.
Each received all **30 assigned ranges**, including **26 complete applicable
JMdict families** and **11 full raw character records**. This narrower shared
review packet does not mean all 101 source families were independently read.
Simplified public extraction omitted Daijisen definitions; reviewers inspected
the allocation sense in the same supplied coordinator HTML, not a fresh
independent upstream retrieval of that section. The public 拡充 response
truncated after the relevant Daijisen/Nikkoku definitions.

The [execution record](n1-sources/execution-474.json) records 372 passing Python
tests without skips, validation, vocabulary consistency, fresh manifest and
all 8,344 runtime hashes, exact baseline/membership/reading/link audits,
six-stroke reconversion equality and all three bundled font cmaps for the
50 actual affected Han code points. These are not native drawing or rendering
evidence. [Fresh Android acceptance](n1-sources/execution-475.json) subsequently
passed all three RealContentTest cases and the RareHanTest case without skips.

The [native preparation](n1-sources/execution-476.json) compiles both acceptance
cases with the exact full signed `92f3c2ef` Git archive: 1,084 kanji, 5,042 words,
104 N1-labelled cards and all 8,344 runtime hashes, within unchanged budgets.
The fixture prepares both complete new articles, the exact reused component
paragraph, all three reading dispositions, Full/Lite transport, both curated
reading modes, two reciprocal pairs/four directions, six-stroke tracing and
recall, and 51 distinct Han including isolated 亠/儿/厶 across four production
font families. Compilation is not native execution or visual acceptance.
The next checkpoint executes the fixture on an ownership-checked disposable
API35 helper and inspects its actual images before serial dependent visual
confirmation by the original reviewers. Combined-main, signing, owner
fast-forward, CI and exact immutable ZIP acceptance remain later gates;
no publication or batch 073 was attempted.

This is **one textually review-closed row, zero accepted/published batch-072
rows**. Published coverage remains **98/1,228 additions; 1,130 remain**, with
99 necessary published supports, not an N1 vocabulary deck. Compatible
Android `f9b59a2+` is required; physical-phone, general-release and whole-set
acceptance remain outstanding.

### Historical local unreviewed runtime draft

The bounded draft adds **充** and the necessary **充てる（あてる）**
support article, plus the exact component-link-only change in existing
N2 **拡充（かくじゅう）**. All three full readings remain in source order;
practice selects ジュウ and あ.てる with separate linked rows. The rare
spelling 充たす remains qualified reference information, not a rare-pronunciation
claim. Five direct word-quiz guards preserve the inspected allocation overlaps.
The [draft audit](n1-sources/batch-072-draft-audit.json) records the generated
six-stroke geometry, both all-mapped reciprocal pairs, actual-text font
inventory and baseline/runtime preservation.

This is **one drafted row, zero review-closed or published batch-072 rows**.
The next checkpoint is two serial blind initial content reviews from different
actual model families on the same normally signed local snapshot, including
the new support and changed reused passage. Android/native/fallback/visual,
combined-main and publication gates remain pending. Isolated 亠, 儿 and 厶
need actual native fallback inspection; cmap absence is not a glyph failure.
Published coverage remains **98/1,228 additions; 1,130 remain**. The draft's
support is not another published word or an N1 vocabulary-list claim.
Compatible Android `f9b59a2+` is required; physical-phone, general-release
and whole-set acceptance remain outstanding.

### Historical source-preparation checkpoint

The [frozen batch](n1-sources/batch-072-membership.json) selects **充**,
source row 81, after batch 071's
[verified publication](n1-sources/batch-071-publication.json).
The one-character bound reflects **84 applicable complete lexical families**,
not a quota of fifteen. Fifteen comparison and ten quiz-boundary family
occurrences include eight overlaps: **101 distinct complete families**.
The coordinator inspected them all, eleven raw character records and
21 complete existing articles; this is not independent content review.

The [source ledger](n1-sources/batch-072-progress.json) retains all three
metadata readings in order: **ジュウ; あ.てる, み.たす**.
It proposes the existing N2 **拡充（かくじゅう）** for the on key and one
necessary new support, **充てる（あてる）**, for allocation to a purpose.
The latter receives no vocabulary level inferred from its kanji.
**充たす（みたす）** is a real but rare spelling of usual 満たす:
retain a qualified reference row, not a claim of rare pronunciation or a
fabricated word. It is not proposed for reading questions.

The [public evidence](n1-sources/batch-072-source-evidence.json)
records the actual Daijisen spelling-local allocation sense, recovered
from raw HTML after simplified extraction omitted it, and distinguishes
that evidence from failed lookups. The existing homophone 当てる is
not the same written support identity; its broader allotting sense
also prevents an absolute claim of semantic separation.
Five direct proposed word-quiz guards cover inspected allocation/devotion
overlaps, not a transitive synonym clique or all storage/reserve words.

The baseline 拡充 component pair activates one link-only reused change.
Across both mapped supports, there are **two reciprocal pairs / four
directed links**. The other written component, **拡**, has no kanji
card: preserve its metadata, without a broken link or expanded membership.
Pinned six-stroke SVG identity/count and proposed-text font cmaps are
source-stage checks; conversion and actual-text/native visual acceptance
remain later gates. The [font inventory](n1-sources/batch-072-font-preparation.json)
checks 48 proposed Han code points against all three pinned cmaps.
充 and 拡 are present; isolated 亠, 儿 and 厶 require later inspection
of actual system-fallback rendering, not an assumption of glyph failure.

There are **zero drafted, review-closed or published batch-072 rows**.
The next checkpoint is the bounded runtime draft and normally signed
**local unreviewed** snapshot, not review, publication or batch 073.
Published coverage remains **98/1,228 additions; 1,130 remain**, with
99 necessary published support additions, not an N1 vocabulary deck.
Compatible Android `f9b59a2+` is required; physical-phone, general-release
and whole-set acceptance remain outstanding.

## Batch 071: historical textual checkpoint before later acceptance

The [frozen batch](n1-sources/batch-071-membership.json) selects **允**,
source row 80, after batch 070's
[verified publication](n1-sources/batch-070-publication.json).
The [source ledger](n1-sources/batch-071-progress.json) retains all four
readings in order: イン; じょう, まこと.に, ゆるす.
The draft selects only **イン** for recognition through one necessary support,
**允可（いんか）**, with no inferred vocabulary level.
The historical office-title example **雅楽允（うたのじょう）** remains
reference-only, not a claim that じょう is nonexistent or merely a name.
The other kun entries remain qualified lookup glosses, not invented modern
spellings. Explicit `quizKunyomi: []` disables kun questions; old clients ignore it.

The coordinator inspected five complete applicable JMdict families,
19 comparison-family occurrences (one overlap; **23 distinct families**),
six raw character records and 23 actual existing articles.
The [public evidence](n1-sources/batch-071-source-evidence.json) separates
actual permission and historical-office entries from failed/irrelevant
lookups, dictionary recognition from frequency, and raw translations from
the proposed neutral historical-title gloss.
One mapped counterpart, **可**, has no current kanji card: retain it in
word metadata, but do not add a broken link or expand this batch to create it.
The current all-mapped draft therefore has **one reciprocal pair / two
directed links**, no activated baseline pair and no reused-passage edit.
Thirteen direct word-quiz guards are declared from inspected permission,
approval, assent and compliance senses, not a transitive synonym clique.
The [source-stage font inventory](n1-sources/batch-071-font-preparation.json)
checks 31 proposed Han code points against all three pinned cmaps.
允 and 可 are present; isolated 儿 and 厶 require system fallback.
That is not a glyph failure or readability acceptance: inspect their actual
future article rendering at the later native/visual gate.

The [draft audit](n1-sources/batch-071-draft-audit.json) records the generated
four-stroke geometry from the pinned KanjiVG SVG, all four explicit reading
rows, the selected key, actual-text font inventory, exact reciprocal links,
quiz guards and preservation of the baseline and other runtime hashes.
可 remains in the support word's metadata without a broken kanji link.
The support example uses the attested historical permission-obtaining
construction in dictionary form; it is not an invented everyday collocation.

The [textual reconciliation](n1-reviews/batch-071-reconciliation.json)
preserves independent initial **Claude Opus 5.5** and **GPT-6.1 Sol** reports
on signed snapshot `1dc35214`, covering both complete articles, all reading
dispositions, actual choices/guards and phone-text comprehensibility.
Both returned all 35 assigned ranges and found no actionable defect;
optional historical-detail and editorial suggestions remain nonblocking.
The reviewer processes were serial, with complete reports archived before
the next launch. Claude initially overlapped two small guidance reads;
the original report/execution preserves that deviation. A same-session
confirmation re-read those ranges serially without changing any verdict.
That confirmation does not rewrite the initial execution or count as a
third independent review. Teaching is unchanged.

The [execution record](n1-sources/execution-466.json) retains 372 passing
Python tests without skips, content/manifest/vocabulary/budget checks,
exact frozen membership, baseline metadata/stroke preservation, all runtime
hashes, reciprocal links and reconverted pinned geometry. The actual-text
cmap recheck still leaves isolated 儿 and 厶 for later native inspection.
There is **one textually review-closed row, zero accepted or published
batch-071 rows**. Fresh Android, native/font/visual, current-main and
publication gates remain outstanding; the next checkpoint starts with
dedicated Android real-content and rare-Han checks, not another batch.
Published coverage stays **97/1,228 additions; 1,131 remain**, with
98 necessary support additions, not an N1 vocabulary deck.
Compatible Android `f9b59a2+` is required; physical-phone, general-release
and whole-set acceptance remain outstanding.

## Batch 070: historical local unreviewed runtime draft

The [draft audit](n1-sources/batch-070-draft-audit.json) records one drafted
**償** card, its generated **17-stroke** geometry and two necessary support
articles, **償う（つぐなう）** and **補償（ほしょう）**. Both complete sourced
readings remain in their original order, with two selected keys and separate
linked table rows. Neither supporting word has an inferred vocabulary level.
The three all-mapped reciprocal pairs have all six directed links, including
the reused 補 counterpart. The only other reused change links the existing
補償 comparison in 補う; metadata and original exclusions stay unchanged.
Seven direct word-quiz guards cover the two new words and established
loss-covering senses of 補う, 埋める and カバー, not a transitive clique.

The exact pinned KanjiVG SVG is converted with the unchanged production tool,
not hand-edited geometry. The audit checks source membership, full reading
order, dictionary restrictions, baseline metadata/strokes, exact reused
passages, manifest hashes, three curated wrong labels and the actual-text
three-font cmap inventory. These checks are not independent linguistic
review, live-quiz safety or native/phone readability acceptance.

There are **zero review-closed or published batch-070 rows**. This checkpoint
is a normally signed **local UNREVIEWED** snapshot only. The next checkpoint
is two serial blind initial content reviews from different actual model
families on that same frozen snapshot, followed by evidence-based
reconciliation. Android/native/font/visual/current-main/publication gates
remain later work; no reviewer or Android/native run is launched here.
Published coverage remains **96/1,228 additions; 1,132 remain**, with
96 published necessary support additions, not an N1 vocabulary deck.
Compatible Android `f9b59a2+` is required; physical-phone, general-release
and whole-set acceptance remain outstanding.

### Historical source preparation

The [frozen batch](n1-sources/batch-070-membership.json) selects **償**,
source row 79, after batch 069's
[verified publication](n1-sources/batch-069-publication.json).
Earlier deferred rows remain pending. The one-character bound reflects
**77 applicable complete JMdict families**, not a quota of fifteen cards.
Thirteen comparison-family occurrences include two overlaps, yielding
**88 distinct complete families**. The coordinator inspected all of them,
seven complete raw character records and eleven actual existing articles.
This is source preparation, not independent review.

The [source ledger](n1-sources/batch-070-progress.json) proposes both
**ショウ** and **つぐな.う**, retaining the full frozen order.
Two necessary new support articles, **補償（ほしょう）** and
**償う（つぐなう）**, would give each selected reading its own linked row.
Neither word receives a vocabulary level inferred from 償.
The complete 償う family also records つぐのう; that whole-word alternative
does not authorize adding a new character-metadata reading.
The [public evidence](n1-sources/batch-070-source-evidence.json)
distinguishes compensation for losses from making amends for wrongdoing,
without pretending that those uses, 補う, or legal compensation categories
have absolute semantic boundaries.

The proposed all-selected-support audit enumerates three reciprocal pairs
and six directed links: 償–償う, 償–補償 and 補–補償.
No frozen baseline word pair is activated. The reused changes are one
Common words backlink in 補 and a link on the already substantive 補償
comparison in 補う; their easier metadata and original exclusions stay intact.
Loss-covering senses of 補う, 埋める and カバー motivate direct proposed
word-quiz guards, not a transitive exclusion clique.
The pinned SVG's identity/count and bundled-font cmaps are source-stage
checks only; conversion and actual-text/native visual acceptance remain later gates.

At the source-preparation checkpoint there were **zero drafted, review-closed
or published batch-070 rows**. Its next checkpoint was the bounded runtime draft and normally
signed **local unreviewed** snapshot, not review, publication or batch 071.
Published coverage remains **96/1,228 additions; 1,132 remain**.
The 96 published necessary support additions are not an N1 vocabulary deck.
Compatible Android `f9b59a2+` is required; physical-phone, general-release
and whole-set acceptance remain outstanding.

## Batch 069: textual review closed checkpoint (historical)

The [frozen batch](n1-sources/batch-069-membership.json) continues with **儒**,
source row 78, at the existing one-character evidence-bounded size.
Earlier deferred rows remain pending; this is not a claim that all preceding
source rows are complete. The [source ledger](n1-sources/batch-069-progress.json)
retains **32 applicable complete JMdict families**, eleven comparison-family
occurrences (**41 distinct families** after two overlaps), and nine complete
raw character records, all inspected by the coordinator.

No existing article supplies 儒 support. The draft adds one necessary
**儒教（じゅきょう）** article, without an inferred vocabulary level.
The sole sourced **ジュ** and empty kun list remain intact, with one
selected **じゅ** key and its own linked reading-table example.
Confucian thought and scholars are the practical focus, not every teacher,
religion or historical scholar. The [public-source evidence](n1-sources/batch-069-source-evidence.json)
preserves bounded extraction limits and supports a qualified 儒学 comparison:
scholarly emphasis does not create an absolute religion/philosophy divide.
Whole-word Cynic-school and ateji animal senses do not redefine every 儒 compound.

Both written-kanji pairs, **儒–儒教** and **教–儒教**, are linked
in four directions. The only reused passage is one Common words
backlink in 教; its N4 metadata and existing readings remain unchanged.
The unchanged production converter generates sixteen strokes from the pinned
SVG; the [stroke evidence](n1-sources/batch-069-stroke-evidence.json) and
[draft audit](n1-sources/batch-069-draft-audit.json) distinguish exact generation,
baseline/link/reading checks and actual-text cmap inventory from still-pending
native readability and drawing acceptance.

The [textual reconciliation](n1-reviews/batch-069-reconciliation.json) preserves
complete independent initial reports from **Claude Opus 5.5** and **GPT-6.1 Sol**
on signed snapshot `f5061bcd`. Both reviewers covered the complete new 儒 and
儒教 articles and the actual added 教 passage across correctness, scoped
coverage and phone-text comprehensibility. Both found no actionable defect.
All nineteen assigned ranges, including all 41 distinct complete dictionary
families, were returned to both. Reviewer processes and internal tool calls
were serial; each complete report was archived before the next launch.
These byte/range receipts establish access, not comprehension or certification.

Claude's suggestion to add a scholar-word example is **optional**, not a
missing reading or necessary support article. Its named-list verification
limit is retained: the coordinator separately checked the exact frozen raw
response/hash and source row 78, rather than treating KANJIDIC2's old JLPT
field as the community-source evidence. Both reports retain bounded public
page extraction and native/phone limits. No teaching changes were needed,
so no changed-passage confirmation was requested.

This is **textual closure only**, not Android/native acceptance or publication.
The [source checkpoint](n1-sources/execution-448.json) preserves the earlier
proposals separately from the actual draft decisions.
Batch 068's [verified publication](n1-sources/batch-068-publication.json)
remains the latest delivery at terminal `f9e0511f`:
**95/1,228 additions published; 1,133 remain**. The 95 necessary support
additions already published are not an N1 vocabulary deck. Compatible Android
`f9b59a2+` is required; physical-phone, general-release and whole-set acceptance
remain outstanding. Fresh Android, native/font/visual, combined-main, signing,
CI and exact immutable public ZIP gates still apply before batch 070.

## Batch 068: textual review closed checkpoint (historical)

The bounded draft adds **儀**, its exact pinned fifteen-stroke geometry and
eight narrow reused navigation changes. Existing **儀式（ぎしき）**,
**礼儀（れいぎ）**, **行儀（ぎょうぎ）** and **お辞儀（おじぎ）**
supply all necessary support; no new word article or inferred word level is
added. Their metadata and original exclusions remain unchanged.

The [draft ledger](n1-sources/batch-068-progress.json) retains the complete
source-stage proposals separately from the actual runtime decisions.
The sole full and selected reading is **ギ**, with empty kun lists and one
**ぎ** practice key. The new card distinguishes ceremony/formal conduct from
the formal matter/case suffix and the nonceremonial Earth globe example.
Its shape mnemonic makes no historical derivation claim.

All **eight mapped reciprocal pairs / sixteen directions** now have links,
including the reused 式・礼・行・辞 counterparts. The four word changes
add only their missing 儀 component links; the four existing kanji gain
one linked, kana-supplied Common words item each. No easier-deck metadata,
primary reading or stable identity is changed.

The first draft audit exposed a newline-only mismatch: the existing 行 Git
blob uses CRLF, while recorded passages and Python text reads use LF.
The reused-passage helper now normalizes CRLF like manifest text hashing;
regressions retain exact-edit and metadata protection. No teaching or
baseline metadata is changed to work around that mismatch.

Two blind initial reviews of signed `5bfb668d`, using actual
**Claude Opus 5.5** and **GPT-6.1 Sol**, covered the complete new card,
all eight changed reused passages in context, 146 complete lexical families
and ten raw character records. Both identified one minor omission: formal
suffix 儀 needed its typical self/own-side scope and humble nuance.
The [reconciliation](n1-reviews/batch-068-reconciliation.json) records the
source-backed correction at signed `80f5f424`, including
私儀（わたくしぎ）, “as for me,” and both original-session confirmations.
All initial assigned ranges were returned with serial internal tools.
Claude's first confirmation read its report and diff concurrently; that
historical violation is preserved alongside a bounded, single-read repair,
not relabelled as compliant. Exact returned bytes do not prove comprehension.

This checkpoint is **textually review-closed only**, not runtime-accepted
or published. Fresh non-skipped Android, native/font/visual, combined-main,
CI and exact immutable public ZIP gates remain pending. The new 私 in the
qualified example is present in all three pinned bundled font cmaps;
that is not native-rendering evidence. The last accepted publication remains `72f99d82`:
**94/1,228 additions published; 1,134 remain**. The 95 published necessary
support additions are not an N1 vocabulary deck. Compatible Android
`f9b59a2+` is required; native, physical-phone, general-release and whole-set
acceptance are not inferred from source, geometry or cmap checks.

### Historical source-preparation checkpoint

The [frozen batch](n1-sources/batch-068-membership.json) selects **儀**, exact
remaining source row 77. Its [source ledger](n1-sources/batch-068-progress.json)
retains **134 complete applicable JMdict families**, twelve comparison families
and ten raw character records, all inspected by the coordinator. The
[public-entry evidence](n1-sources/batch-068-source-evidence.json) separates
returned definitions from attribution-only sections, uninspected gaiji and
the failed `お辞儀` lookup. This is not independent content review.

The proposal preserves the sole **ギ** reading and empty kun list, with one
**ぎ** practice key. Existing **儀式（ぎしき）**, **礼儀（れいぎ）**,
**行儀（ぎょうぎ）** and **お辞儀（おじぎ）** supply useful support without
new articles. Preserve their N2/N3 word levels, primary readings, identities
and exclusions. Ceremony/formal conduct does not explain every compound:
the source also supports matter/case uses and nonceremonial
地球儀（ちきゅうぎ）, an Earth globe. Dictionary semantic glosses and irregular
whole-word readings do not add unsourced character readings.

All four baseline 儀-word pairs would activate. The all-mapped plan enumerates
**eight reciprocal pairs in sixteen directions**, including the reused
式・礼・行・辞 cards: four missing 儀 component links, four counterpart
backlinks, and four new-card links complete the already existing directions.
No pair is hidden by treating baseline reuse as automatically complete.
No runtime links have been edited at this checkpoint.

The [preparation audit](n1-sources/batch-068-preparation-audit.json) verifies
frozen inputs, complete dictionary re-extraction, baseline preservation and
all **8,329 unchanged runtime hashes**. Fifteen exact pinned SVG paths agree
with KANJIDIC2; conversion remains pending. The
[font preparation](n1-sources/batch-068-font-preparation.json) inventories
81 Han code points across affected existing articles and proposed shapes.
儀・義・人 occur in all three bundled cmaps; standalone 亻 and four pre-existing
component forms do not. This is not a glyph failure or native readability
acceptance; the actual draft and later native checks must verify their scope.

This is a **local source-only checkpoint**, not a draft, review closure or
publication. The latest accepted 067 publication remains `72f99d82`:
**94/1,228 additions published; 1,134 remain**. The 95 necessary support
additions already published are not an N1 vocabulary deck. Compatible
Android `f9b59a2+` is required; physical-phone, general-release and whole-set
acceptance remain outstanding.

## Batch 067: published for bounded owner testing

The [combined acceptance](n1-sources/batch-067-acceptance-audit.json) freshly
checks the current-main tree, all 94 project additions, baseline preservation,
113 dictionary families, reading/link/stroke/font dispositions, 8,329 runtime
hashes and the unchanged archive budgets. All 368 Python tests pass.
The [execution record](n1-sources/execution-437.json) inherits the passing
Android/native gates and bounded visual confirmations without redundant runs.
The original Claude two-receipt read overlap and subsequent serial repair
remain disclosed; this is not an all-internal-reads-serial review execution.

The [publication record](n1-sources/batch-067-publication.json) verifies normally
signed accepted commit `917f55ed`, green CI and every runtime hash in its exact
immutable public ZIP. The initial server-side `commit_refs` rejection left
remote main unchanged; one identical normal owner push subsequently succeeded.
Both attempts are preserved, without a permission/signing bypass or force push.
Published scope is **94/1,228 additions; 1,134 remain**: **1,079 kanji /
5,037 words / 99 N1-labelled cards**, including 95 necessary support additions,
not an N1 vocabulary deck. This batch adds 僧, generated strokes and 僧侶, with
the reused 坊さん comparison link. No 侶 card or next batch is added.
Physical-phone, general-release and whole-set acceptance remain outstanding.

## Batch 067: native preparation checkpoint (historical)

The [textual reconciliation](n1-reviews/batch-067-reconciliation.json) closes
both serial independent initial reviews on the unchanged teaching snapshot.
The [fresh Android record](n1-sources/execution-433.json) retains three
RealContentTest cases and one RareHanTest case with no failures or skips.
Those are host checks, not native or physical-phone acceptance.

The [native preparation](n1-sources/batch-067-native-preparation.json) freezes
the exact full `a45ce301` Git archive: **1,079 kanji / 5,037 words / 99 N1
cards**, content version `68c767f176e68882`. Every one of its **8,329 runtime
hashes** and the original archive budgets pass. The disposable fixture
compiles with one worker, without the host-test heap override; its APK
contains the exact archive and both selected test cases. Temporary Android
source and assets were removed, leaving that worktree clean.

The [execution record](n1-sources/execution-434.json) preserves **49 static
article selectors**, **28 planned article captures**, and four directed
routes: 僧–僧侶 reciprocal links and 僧侶–坊さん comparisons. The prepared
cases use production ContentSync once, check sole curated ソウ and empty
kun lists, and exercise thirteen-stroke reference tracing and recall.
The glyph case plans 32 individual probes and eight whole-word raster probes
across four production font families, including standalone 亻, 曽 and 侶.
These are compiled assertions, not executed results or readability evidence.

Next are native execution with fresh device/port ownership, bounded serial
visual confirmations in the original reviewer sessions, then combined-main,
signing, CI and exact immutable public ZIP acceptance. **93 additions remain
published; 1,135 remain to deliver.** Batch 067 is still local. Compatible
Android `f9b59a2+` is required; physical-phone/general-release and whole-set
acceptance remain outstanding.

### Historical local unreviewed draft

The bounded draft adds **僧**, its pinned thirteen-stroke geometry and the
necessary **僧侶（そうりょ）** support article. The only reused teaching
change links 僧侶 at the existing comparison in **坊さん**; all its prose,
N2 level, primary reading and original exclusions remain intact.
The [draft ledger](n1-sources/batch-067-progress.json) retains the source-stage
proposals separately from actual authored decisions. Both written kanji stay
in 僧侶's metadata; no vocabulary level is inferred.

The complete 113 frozen families and six character records were inspected
again in this draft execution. The sole source reading **ソウ** is retained
and selected, producing one **そう** key and no kun keys. The new word's
exact answer title matches 坊さん, using existing exact-title deduplication
rather than an invented occupation distinction. All mapped currently
cardable pairs link in both directions; **侶** remains explicitly unavailable.

The [draft audit](n1-sources/batch-067-draft-audit.json) checks exact source
bytes/families, baseline metadata and geometry, actual curated/fallback
labels, all 8,329 runtime hashes, reciprocal links and local archive budgets.
The 24 Han code points in all three affected articles were checked against
the three pinned bundled cmaps: only standalone **亻** is absent.
That is not a glyph failure or actual native/phone readability evidence.
Validation, vocabulary consistency and all **368 Python tests** pass;
manifest content version is `68c767f176e68882`.

This is a **local unreviewed draft**, not review closure or delivery.
Two serial blind model-family reviews of the same frozen draft, Android/native,
current-main, CI and exact immutable public ZIP gates remain outstanding.
The [execution record](n1-sources/execution-431.json) preserves the denied
historical-helper read without retry or policy changes, and the corrected
audit-only newline comparison. Latest accepted publication remains
`f0b318eb`: **93 published additions; 1,135 still to deliver**.
The 95 locally added necessary support articles include this unreviewed one;
they are not an N1 vocabulary deck. Physical-phone/general-release and
whole-set acceptance remain outstanding.

### Historical source-preparation checkpoint

The [frozen batch](n1-sources/batch-067-membership.json) selects **僧**,
source row 76. Its [source ledger](n1-sources/batch-067-progress.json)
separates **106 complete applicable JMdict families**, seven comparison
families and six raw character records from proposed teaching decisions.
The coordinator inspected those complete packets, the actual existing
坊さん and 寺 articles, and three proposed distractor cards.
[Public-entry evidence](n1-sources/batch-067-source-evidence.json) retains
the actual returned headings and the attribution-only, gaiji and extraction
limits; no independent review is claimed.

The proposal preserves the sole sourced **ソウ** reading and empty kun list,
with one **そう** practice key. Necessary support **僧侶（そうりょ）**
has no existing article; its spelling, reading and Buddhist noun sense were
checked in the complete family. Keep both 僧 and the not-yet-carded 侶 in its
word metadata, without inferring an N1 vocabulary level. Existing N2
**坊さん（ぼうさん）** overlaps its religious sense and retains its identity,
reading, level and original exclusions. Matching exact answer titles can
retain the app's existing deduplication; register alone does not make these
words safe distractors for one another.

There are no activated baseline/current declared 僧-word pairs. The proposed
support has **one currently cardable reciprocal pair in two directions**;
the future 侶 pair is explicitly deferred until that card exists, not silently
omitted. Extended 小僧 senses, specialist anatomical terms, collective meanings
and historically broader religious usage are retained in source dispositions,
not multiplied into unnecessary support articles or new character readings.
The exact pinned SVG's thirteen paths agree with KANJIDIC2; conversion and
native drawing/font acceptance have not been performed.

This checkpoint changes contributor evidence only. Runtime authoring, two
serial model-family reviews, Android/native, combined-main and publication
gates remain pending for 067. The latest accepted
[066 publication](n1-sources/batch-066-publication.json) remains `f0b318eb`:
**93 published additions; 1,135 still to deliver**, not complete N1 coverage.
Physical-phone/general-release and whole-set acceptance remain outstanding.

## Batch 066: textual review closed; not published

The [frozen batch](n1-sources/batch-066-membership.json) selects **僚**, source
row 75. Its [source ledger](n1-sources/batch-066-progress.json) records
**40 complete applicable JMdict families and seven comparison families**,
six raw character records and ten actual existing articles inspected by the
coordinator. [Public-entry evidence](n1-sources/batch-066-source-evidence.json)
distinguishes returned definitions from gaiji-dependent history, attribution-only
sections and later truncated encyclopedic material.

The local draft preserves full **リョウ** and the empty kun list; explicit
curation offers one **りょう** key and no kun keys. Practice reuses
**同僚（どうりょう）**, retaining its sourced **N3** word level and identity;
no new support article or N1 vocabulary level is necessary. Work association
does not require personal friendship or an absolute equal-rank rule.
The official sense, as in 官僚（かんりょう）, also remains visible in the
source disposition. Dictionary recognition does not establish a frequency
ranking, and specialized staff/organization families are not a support quota.

The draft adds only the missing 僚 component link in 同僚 and the existing
同 card's compound backlink: **two mapped pairs in four directions**, including
the reused kanji. Existing metadata, N3 word level, readings and teaching remain
unchanged. Fourteen paths from the exact pinned SVG are converted by the
unchanged generator; no geometry is hand-edited.

The [draft audit](n1-sources/batch-066-draft-audit.json) records exact frozen
dictionary re-extraction, full reading/curation coverage, all mapped links,
quiz labels and legacy fallback dispositions, baseline preservation, manifest
hashes, archive budget and affected-article Han cmaps. These remain author and
mechanical checks, not native glyph/drawing acceptance.

The [textual reconciliation](n1-reviews/batch-066-reconciliation.json) closes
two blind initial reviews of signed snapshot `6c23db00`, by actual
**claude-opus-5.5** and **gpt-6.1-sol**. Both cover the complete new card and
the actual two changed reused passages across all three facets, with no
actionable defect established. All 24 assigned ranges returned, including
47 complete JMdict families and six raw character records. Reviewer processes
exited serially; their 39/38 tool calls had no observed internal overlaps.
Complete original reports, differing public-fetch truncation limits and four
optional observations remain preserved. No teaching correction or unnecessary
confirmation was manufactured; byte/range receipts do not certify comprehension.

Validator, unchanged manifest `a9ecc100b6c1335c`, all 8,326 runtime hashes and
local budgets pass again. The draft's 368 Python-test result is inherited,
not freshly rerun. [Fresh Android acceptance](n1-sources/execution-425.json)
archives all three RealContentTest cases and RareHanTest with no skips.
Its qualified HOST-only memory setting is not used in native builds.

The [native preparation](n1-sources/batch-066-native-preparation.json) freezes
the exact full signed `175fdf3f` Git archive: **1,078 kanji / 5,036 words /
98 N1 cards**, version `a9ecc100b6c1335c`, all **8,326 runtime hashes** verified,
with unchanged publishing limits. The [compiled fixture](n1-sources/execution-426.json)
plans both mapped pairs in four directions, complete three-article inspection,
N1 selection, meaning, sole curated リョウ, fourteen-stroke trace/recall,
System Back and offline operation. Its 54 static selectors and 32 article
captures are not native acceptance; 36 individual-glyph and four whole-word
raster probes do not establish readability or fallback-face identity.
Serial compilation passed without a HOST heap init; the APK contains the exact
archive, and temporary Android source/assets were removed.

Native execution, original-session serial visual confirmations, current-main,
CI and exact public-ZIP gates remain next. Nothing from batch 066 is published.
Coverage remains **92 additions; 1,136 still to deliver**.

## Batch 065: published for bounded owner testing

[Batch 065](n1-sources/batch-065-publication.json), **倹**, adds necessary
support **倹約 / 倹しい** and the existing 約 common-word backlink. Reviewed
teaching `45c275e7`, textual closure `ae36905b` and bounded visual closure
`848a25e0` precede normally signed accepted publication `1f2da73c`.
Fresh main was already ancestral; no substantive teaching merge occurred.

The [combined acceptance audit](n1-sources/batch-065-acceptance-audit.json)
records **368 Python tests**, validator, vocabulary consistency, manifest
freshness, frozen source bytes, 24 mechanically re-extracted full dictionary
families, exact 92-addition membership, preserved baseline metadata/strokes,
all readings, three reciprocal pairs in six directions, both support
comparisons, pinned geometry and affected Han font cmaps. Its first audit
found the current exclusion ledger still describing the draft before C1:
teaching and both confirmations already included 倹しい/謙虚. Only that
ledger and rationale were synchronized; the failed audit and passing exact
rerun remain archived. No teaching or new linguistic decision changed.

The [visual reconciliation](n1-reviews/batch-065-visual-reconciliation.json)
retains Claude's original two internal overlaps as **nonconformant**, with
five serial original-session recovery calls rereading exactly four affected
resources. GPT's 44 calls were serial; reviewer processes exited serially.
Both families received 30 distinct bounded images; returned image hashes
establish access, not comprehension. Unseen article/table regions and actual
fallback faces remain unverified. Accepted Android 3+1/no-skip and native
two-case terminal-0 evidence were reverified without redundant reruns.
Original HOST memory/permission failures and the qualified HOST-only 2-GiB
init remain distinct; no guest/app heap, archive guard or permission changed.

Accepted [CI 42038166121](https://github.com/stop-cran/learning-japanese/actions/runs/42038166121)
is green. Its immutable public ZIP verifies **all 8,324 runtime hashes**,
manifest `6a940651167e0e94`, **8,346 entries / 30,676,197 compressed /
44,308,916 inflated / 44,040,578 retained bytes**, within unchanged guards.
Terminal evidence publication is checked separately in the control checkpoint
and issue receipt.

Published coverage is **92 additions; 1,136 still to deliver**: 1,077 kanji,
5,036 words, 97 N1-labelled cards, 96 named-source members plus separate 妖.
Two necessary support additions bring the project total to 94, **not an N1
vocabulary deck**. Compatible Android `f9b59a2` or later is required;
physical-phone, general-release and whole-set acceptance remain outstanding.

### Historical batch 065 native execution: checkpoint 419

[Execution 419](n1-sources/execution-419.json) runs both compiled cases to
individual terminal status **0**, with no skips, in **148.883 s**. Production
ContentSync imports the full archive once: **1,077 kanji / 5,036 words / 97 N1**,
version `6a940651167e0e94`, zero problems and reading-parser epoch 1. Full/Lite
source readings stay ordered; only curated **けん / つましい** are offered and
graded. All three mapped pairs in six directions, the support comparison in
both directions, complete four-article semantics, System Back/offline,
meaning, both persisted reading grades, ten reference touch strokes,
ungraded tracing and a persisted drawing miss pass.

The 48 individual glyph and eight whole-word raster probes pass. Four direct
coordinator PNG inspections show readable, distinguishable 倹/儉/険/験/値,
人/亻/阝/馬/約/糸/勺 and 倹約/倹しい across four production font rows,
legible support attachment paragraphs and the source-only reading explanation.
The horizontally scrolled reading table clips the left edge of its first
column in that capture; its scrolling hint remains visible. This is not a
complete screenshot review, identification of fallback faces, phone evidence,
ML Kit recognition or correct human recall.

Owned emulator parent **21240 / QEMU 5416** exit after `emu kill`; independent
postrun checks retain the pre-existing `emulator-5556`, clean worktrees and no
owned process or port listener. Shared adb's SYN probes and an OS TIME_WAIT
connection are recorded, not killed or misreported as empty ports.
At checkpoint 419, bounded dependent visual confirmations in the two original
reviewer sessions and latest-main publication gates were still next. No
reviewer or runtime publication ran in that execution. Its historical
published coverage was **91 additions; 1,137 still to deliver**.

### Historical native preparation

[Execution 418](n1-sources/execution-418.json) prepares the exact full signed
`ee672744` Git archive, version `6a940651167e0e94`: **1,077 kanji, 5,036 words,
97 N1 cards**. All **8,324 runtime hashes / 8,346 ZIP entries** pass the original
archive budgets. The separately named fixture compiles with one worker and
no HOST-only heap init; its APK contains the exact archive and both test classes.
Temporary Android sources/assets are removed, leaving that worktree clean.

The [preparation record](n1-sources/batch-065-native-preparation.json) audits
86 static article selectors and eight directed transitions: all three mapped
reciprocal pairs and the 倹約/倹しい comparison in both directions. Planned checks
retain full ケン・つま.しい・つづまやか, offer only ケン and つま.しい,
and exercise meaning, both reading grades, ten reference strokes, recall,
offline navigation and System Back. Forty-eight individual glyph probes and
eight word-raster probes cover 倹/儉/険/験/値, radical shapes and both support words.
Compilation and matching selectors are **not native or visual acceptance**.

The accepted checkpoint-417 Android results remain unchanged, including the
original permission denial, actual 1-GiB HOST OOM and separately qualified
HOST-only 2-GiB retry. That init is not used for native builds; guest/app heaps
and production guards are unchanged. Next is separate native execution with
fresh device/port ownership, then original-session serial visual confirmations
and combined-main publication gates. No emulator, reviewer or publication ran
here. Published coverage remains **91 additions; 1,137 still to deliver**.

### Historical source preparation

The [frozen batch](n1-sources/batch-065-membership.json) selects **倹**, source
row 62, as one evidence-bounded spelling/reading packet, not a fifteen-card
quota. Its [preparation ledger](n1-sources/batch-065-progress.json) records
**15 complete applicable JMdict families and nine comparison families**,
six raw character records and ten actual existing articles inspected by the
coordinator. The [public-entry evidence](n1-sources/batch-065-source-evidence.json)
qualifies actual returned definitions, the redirected character URL,
attribution-only sections and truncated related-word lists.

Full source **ケン・つま.しい・つづまやか** and order remain frozen.
Proposed practice uses **倹約（けんやく）** and the exact **倹しい（つましい）**
adjective, normally written in kana. The rare spelling flag on **約しい**
does not make the pronunciation archaic. Undotted **つづまやか** remains
character-dictionary lookup information: separate **約やか** is not evidence
that 倹 normally writes that entire word. Necessary support identities,
titles and direct quiz guards remain to be frozen in the actual draft.
Spending-related 倹約 overlaps 節約; modest living, stinginess and the economy
must not be separated by invented absolute rules. Existing 約 will need a
bounded reciprocal compound backlink without changing its N3 metadata.

No runtime card, stroke or support article has been authored here; no
independent review, fresh Android/native/font acceptance or publication is
claimed. Published coverage remains **91 additions; 1,137 still to deliver**.
The next checkpoint authors this same bounded batch, not batch 066.

## Batch 064: native checks passed; parent cleanup recovery archived

[Execution 406](n1-sources/execution-406.json) obtained both named native
terminal status-0 cases without skips in 160.379 seconds. The exact full Git
archive imported once through production ContentSync: 1,076 kanji, 5,034
words, 96 N1 cards, zero problems, version `ae05977ba66f42f5`, parser epoch 1.
The sole curated on-reading, explicit no-kun disposition, both reciprocal
pairs, comparison routes, offline/System Back and persisted reading/drawing
grades passed. Forty glyph probes and eight whole-word raster probes passed;
55 PNGs and the original logs are [indexed](n1-reviews/batch-064-native/execution-406-artifact-index.json).
Only two images received direct coordinator inspection, not independent
visual acceptance. Reference-touch tracing and a recall miss do not establish
ML Kit recognition or correct human recall.

The owned API35 helper on `emulator-5580` (parent 11024 / QEMU 14968) stopped
according to the launcher's receipt. The separate postrun worktree, device,
owned-PID and port verification command was permission-denied before execution.
Its exact command/error is preserved; no retry or alternate command was used.
The parent subsequently executed that exact command successfully; the original
denial remains historical, not rewritten as a success.
[Execution 407](n1-sources/execution-407.json) separately archives the exact
parent recovery and verifies every original indexed artifact, all 55 PNG
headers/dimensions and both named terminal status-0 results. The parent receipt
records both dedicated worktrees clean, owned PIDs absent and only the
pre-existing `emulator-5556` device. Its port inventory is **not empty**:
`127.0.0.1:9377` to `127.0.0.1:5581`, numeric state 3, PID 9520.
No all-ports-free claim or inherited launch authorization follows; any future
launch requires a fresh full ownership guard. No device/process was changed,
no native/Android check was rerun and no new image inspection is claimed.
Original-session serial visual confirmations, integration and publication
remain pending. Accepted
execution-404 Android checks and original textual reviews are unchanged;
no runtime publication or next batch is claimed.

The [frozen membership](n1-sources/batch-064-membership.json) selects **偵**
(source row 66), with eleven strokes, canonical **人**, no. 9, visible **亻**,
full on-reading **テイ** and no sourced kun-reading.
The [source ledger](n1-sources/batch-064-progress.json) records coordinator
inspection of **23 complete applicable JMdict families**, **ten complete
comparison families**, seven raw character records and 17 actual existing
articles. The [public-entry evidence](n1-sources/batch-064-source-evidence.json)
distinguishes returned definitions from attribution-only headings and historical
gaiji gaps. Those are source checks, not independent teaching review.

One necessary **探偵（たんてい）** article is now drafted.
Its detective/investigator sense and separate detective-work/secret-investigation
sense remain distinct, including the dictionary's transitive する use.
A private investigator is a useful context,
not an absolute rule excluding every police use. Existing **刑事（けいじ）**
has both police-detective and criminal-matters senses; its N3 identity is
preserved. Four direct conservative quiz guards on the new article protect
**刑事・調査・調べる・探る**, including activity-sense label overlap,
rather than assuming an exclusion clique through the existing 探る list.
The separate slang **でか** family is not a replacement primary reading.

Both **偵/探偵** and existing **探/探偵** reciprocal pairs now link
in both directions, including one bounded new common-word line on N3 探.
Its metadata, full source readings, easier level and existing examples are
unchanged. The primary batch tool checks the new-character pair; the
supplement explicitly checks the existing-component pair too.
No existing declared
偵 support pair was found. Obsolete **偵知**, baseball-specific **偵察要員**,
the **名探偵/迷探偵** pun, specialist compounds and a work title remain
separately qualified source evidence, not extra practical articles.
Historical dictionary 字訓 do not add kun-readings to the frozen metadata.
No word level is inferred from this N1 kanji.

Both [blind initial reviews](n1-reviews/batch-064-initial-review-checkpoint.json)
used the same signed draft, with actual **Claude Opus 5.5** and **GPT-6.1 Sol**
strictly serially. Claude identified one minor navigation omission: the
substantive 探偵 comparison in existing 刑事 lacked its new article link.
The author's historical optional-link disposition is preserved and superseded;
the general comparison-link rule applies independently of component pairs.
Signed correction `ff6eb789` adds only that Markdown link, preserving every
visible word and all metadata. Both original sessions then confirmed the
correction serially, with six bounded reads each and no observed internal
tool overlap. The [reconciliation](n1-reviews/batch-064-reconciliation.json)
preserves complete reports, actual models/process exits, exact diff and
optional suggestions without claiming another blind review.

The [historical preparation audit](n1-sources/batch-064-preparation-audit.json)
checks exact membership/input hashes, complete extraction, unchanged baseline
metadata/strokes and every unchanged runtime manifest hash.
The [draft audit](n1-sources/batch-064-draft-audit.json) repeats those checks
on the actual draft and verifies all four directed mapped links.
Full **テイ / empty kun** metadata is preserved; only **てい** is offered,
with its own linked reading row. Curated wrong meanings **停・低・値**
are stopping, lowering/height and value/price, not investigative synonyms.
All eleven existing low-distractor labels were inspected; no new
default-four-choice collision was established.

The [stroke evidence](n1-sources/batch-064-stroke-evidence.json) pins the
canonical eleven-stroke SVG/blob and unchanged converter. All **28** Han
in the three complete new/changed articles were checked against all three
unchanged bundled font cmaps. **亻・扌** require fallback, including the
unchanged hand-side explanation inside the changed 探 article; **偵・貞**
occur in all three. Neither cmap result is native rendering certification.
The pending native/visual gate must inspect actual 偵/貞 and look-alikes
停/低/値 plus 人/亻 and 手/扌; prior radical evidence remains inherited.
The [fresh Android archival checkpoint](n1-sources/execution-404.json)
independently verifies all three RealContentTest cases and the RareHanTest case
with no failures, errors or skips. The original execution403 permission denial
and the parent's subsequent exact-command recovery remain separate evidence.

The [native preparation](n1-sources/batch-064-native-preparation.json)
freezes the full signed `bf6204e5` Git envelope, preserving all **8,320**
runtime hashes and original publishing budgets. Its compiled test APK
contains that exact archive and both batch064 test classes. Prepared routes
cover complete teaching passages in **偵・探偵・探・刑事**, both mapped
reciprocal pairs in four directions, the **刑事/探偵** comparison in both
directions, System Back, offline behavior, meaning, the sole curated **てい**
question with an explicitly empty kun set, and eleven-stroke drawing.
**79 static selectors / 46 article capture steps**, **40** individual glyph
probes, **eight** whole-word probes and four production font rows are prepared,
not executed. Temporary Android source/assets were removed after compilation.
Static selectors and raster hashes cannot certify readability or identify
fallback faces; reference-touch tracing and a recall miss do not prove ML Kit
recognition or correct human recall. Native execution, original-session serial
visual confirmation, combined-main acceptance and publication remain pending.
Published coverage remains **90 additions; 1,138 remaining**, not 91.

## Batch 063: published and verified for bounded owner testing

The [frozen membership](n1-sources/batch-063-membership.json) selects **倣**
(source row 59). The [source ledger](n1-sources/batch-063-progress.json)
preserves full **ホウ / なら.う**, ten strokes and canonical **人**, no. 9,
visible **亻**. Coordinator inspection covers **33 complete frozen JMdict
families**, six raw character records and **21 actual existing articles**.
The [public-entry evidence](n1-sources/batch-063-source-evidence.json) separates
actual definitions from attribution-only sections and mechanical examples.
Those source checks remain historical coordinator evidence, not independent review.

Existing **倣う（ならう）** is a genuine reusable N2 identity, not a new
article or a word to relabel N1. Its metadata and exclusions are preserved;
its substantive component introduction now links 倣. Its **model に**
construction differs from instructional **習う**, whose skill takes **を**.
One necessary **模倣（もほう）** support article is now drafted for ホウ,
with no vocabulary level inferred from kanji. The actual character entry
explicitly gives 模倣 as an example; a kana substring alone is not allocation
evidence. Both mapped **倣/倣う** and **倣/模倣** pairs now have reciprocal
links. **模** has no card, so retain its written metadata without a broken
link or an extra kanji addition.

The complete packets retain rare **見倣う・摸倣・傚う・慣らう**, irregular
**倣岸・右へ習え**, search-only forms and the restricted idiom readings
without promoting them into everyday examples or extra 倣 metadata.
The public dictionary's additional historical **ぼほう** for 模倣 does not
invalidate selected **もほう**. Proposed copying/imitation quiz guards require
direct pairs rather than transitive exclusion assumptions; **写す** has an
explicit imitation sense beyond its copying/photography label.
Existing 写・似・則 already have three curated wrong answers.

The draft retains full metadata order and selects both useful readings through
their own linked rows. Its three curated wrong meanings are **放・方・付**,
not the overlapping copy/model meanings of 写 or 則.
Eight direct conservative word-label guards include the six proposed
imitation/copying neighbors and **書き取り・清書**, whose actual written-copying
and fair-copy uses can also fit a bare English copying choice.
The two additional complete frozen families bring the packet to **35**;
this is not an unrestricted Japanese synonym clique.
The exact reused 倣う diff is one component link; its N2 metadata and original
exclusions remain untouched.

The [stroke evidence](n1-sources/batch-063-stroke-evidence.json) pins the canonical
ten-stroke SVG/blob and unchanged converter. The
[draft audit](n1-sources/batch-063-draft-audit.json) separates mechanical
source/baseline/link/reading/geometry and full article-Han cmap checks from
independent linguistic or native acceptance.
All **34** article Han were audited against three unchanged bundled fonts;
**亻・傚** require fallback. The latter is an existing rare spelling in the
reused N2 article, not new kanji metadata. Both are outside the special
RareHan ranges, so its automated test cannot certify their rendering.
The native/visual gate must inspect the reused spelling too; before execution
396, previous 人/亻 native evidence was inherited, not a fresh batch 063 test.
The [initial-review checkpoint](n1-reviews/batch-063-initial-review-checkpoint.json)
archives independent **Claude Opus 5.5** and **GPT-6.1 Sol** reports on signed
draft `ddad655f71c06e7cb2c749de18596863a800a73d`. Both processes exited
successfully and serially; the first complete report archive preceded the
second launch. Both returned all **40 assigned ranges across 36 distinct
files**, including the **35 complete JMdict families**, six raw character
records and full SVG/generated JSON. Both found the three scoped teaching
files **CLEAN** across correctness, scoped coverage and text comprehensibility.
Five Claude suggestions remain optional and are not adopted; GPT reported none.

Strict initial process compliance is **not accepted**: Claude requested the
lexical XML ranges **1–140 and 141–258** together once, causing one overlapping
tool start. Finding **063-P1** received its bounded remedy through two supervised,
separately exiting, single-range confirmations in the original Claude session;
the [reconciliation](n1-reviews/batch-063-reconciliation.json) preserves both
reports and resolves that remedy, not the historical strict-process violation.
GPT had no overlapping starts; neither review exceeded the guidance/XML
range cap or had failed tools. Complete returned bytes are not proof of
comprehension and do not erase the original process violation. Teaching is
unchanged and **textually review-closed, not published**. The execution-390 checks
are inherited, not fresh tests.
The [execution 394 receipt](n1-sources/execution-394.json) independently verifies
the parent-recovered fresh **RealContentTest 3 / RareHanTest 1** results, with
zero failures, errors or skips. The original execution-393 permission denial
remains separate historical evidence.

The [execution 395 preparation receipt](n1-sources/execution-395.json) freezes
the complete signed `53ecd117` Git envelope and compiles the two batch-specific
native test classes. All **8,317 runtime hashes / 8,339 ZIP entries** and the
unchanged byte budgets pass; the packaged APK contains the exact archive.
Content version remains `c19b742b7e6320a7`, with **1,075 kanji / 5,033 words /
95 N1 labels**. The temporary Android source and asset were removed.
Prepared coverage includes both **ホウ / なら.う** readings, both reciprocal
**倣/模倣** and **倣/倣う** pairs in four directions, meaning, ten-stroke
trace/recall, offline routes and System Back. **56 static article selectors /
34 article capture steps**, **44 individual glyph / 8 whole-word raster probes**
and four production font rows are prepared, not native acceptance.
The native fixture specifically includes **倣・放・方・付・人・亻・模・木・傚・習・攵**,
**模倣** and **倣う**. Static Markdown matches and nonblank-raster plans do not
certify actual fallback readability. Fresh device/5580–5581 ownership checks,
both terminal native case-0 results, direct PNG inspection, original-session
serial visual confirmation and combined-main/publication gates were next at
checkpoint 395; no native launch occurred in that preparation checkpoint.

The [execution 396 receipt](n1-sources/execution-396.json) now records both named
native cases passing with **terminal case status 0**, no skips, in **114.805 s**.
The exact full archive passed through production ContentSync **once** with
the expected counts, content version, parser epoch and zero problems.
Both curated reading kinds persisted Good grades; both reciprocal pairs,
System Back, offline routes, meaning and ten-stroke drawing assertions passed.
Fresh ownership checks established read-only API 35 helper `emulator-5580`,
parent **26180 / QEMU 4200**; both exited after `emu kill`, independently checked.
The unrelated `emulator-5556` remained present. Residual post-stop TCP states
are recorded, not misreported as an entirely empty port inventory.

All **45 source PNGs** and complete logs are archived in the
[artifact index](n1-reviews/batch-063-native/execution-396-artifact-index.json).
The coordinator directly requested **14 images / 12 distinct byte hashes**.
Four production font rows show readable, distinguishable target glyphs and
both words, including actual **亻・傚** fallback; fallback faces were not
identified. Paragraph kana wraps without lost text. The reading table
explicitly supports sideways scrolling; the captured shifted viewport clips
the first column, so this is not a full-table visual read. The on-reading,
kun-reading and imitation-backlink captures have identical bytes.
Drawing used reference-touch shapes and a recall miss with the handwriting
model unavailable: this is not MLKit or successful human-recall evidence.
Other captures were not coordinator-inspected. Original-session serial
independent visual confirmations and combined-main/publication gates remain
next. No new reviewer or runtime publication occurred in execution 396;
physical-phone/general-release and whole-set acceptance remain outstanding.

The [execution 397 receipt](n1-sources/execution-397.json) closes the bounded
[native visual supplement](n1-reviews/batch-063-native-acceptance.json).
Original **Claude Opus 5.5 / GPT-6.1 Sol** sessions ran serially and exited 0;
the complete first report and execution archive preceded the second launch.
Each used view-only tools, one call per response, with no overlapping starts,
failed tools or truncated returns. Each freshly read the three teaching files,
four fixture ranges, terminal log, route receipt and **25 PNG names / 20
distinct source byte hashes**. Their approximately 19 visually distinct
returned states are not a competing byte count. Both found no actionable
teaching defect. Claude's wrapping/spacing/chip and drawing-wording suggestions
remain optional, not content fixes or expanded Android scope.

The coordinator additionally inspected the font rows and two reading-table
viewports. **kanji-meaning** exposes both complete reading rows; the shifted
**kanji-on-reading** viewport clips their left labels. This new direct evidence
does not rewrite execution 396's narrower inspection. Actual **亻・傚** fallback
and **倣/放** remain readable in all four rows. Existing textual/source judgments
are inherited, not a fresh dictionary audit. Native/Android checks were not
rerun; reference-touch tracing and recall miss are not MLKit or human-recall
acceptance. Historical **063-P1** remains noncompliant, not retroactively repaired.
At checkpoint 397 no teaching changed and nothing was pushed. Latest-main
integration, combined validation and exact public SHA/CI/immutable-ZIP acceptance
were the next gate. Published batch 062 remained verified at `54fd8ff4`:
**89 additions delivered; 1,139 remaining**. Physical-phone/general-release
and whole-set acceptance remain outstanding.

The [execution 398 combined-tree audit](n1-sources/batch-063-acceptance-audit.json)
freshly verifies the actual integrated tree. Latest main `54fd8ff4` was already
ancestral; a normal non-rewriting merge made no teaching or runtime changes.
All **368 Python tests**, validator, vocabulary consistency, manifest freshness
and unchanged archive budgets pass. Before publication, exact addition membership
was 90 local additions, not 90 published additions. All **8,317 runtime hashes**, baseline
metadata/readings/levels/exclusions/strokes, both reading dispositions, two
reciprocal pairs/four directed links and the activated baseline pair pass.
The 35 complete frozen dictionary families were mechanically re-extracted,
not linguistically re-reviewed. Pinned geometry and all three bundled font
cmaps were checked again. Original reports, dependent confirmations, native
artifact hashes and fresh Android XML were reverified without rerunning
accepted Android/native checks or claiming retroactive strict process
compliance.

The [publication receipt](n1-sources/batch-063-publication.json) records normal
signed acceptance `d656fe9d`, the owner fast-forward push, green CI **41987035886**
and the exact immutable public ZIP: **8,339 entries**, **30,665,486 compressed /
44,289,629 inflated / 44,021,291 retained bytes**, all 8,317 runtime hashes
matching manifest `c19b742b7e6320a7`. Original budgets are unchanged and
contributor-only evidence is excluded. Published coverage is now **90 additions;
1,138 remaining**, with **1,075 kanji / 5,033 words / 95 N1 labels**:
94 named-source members plus separate 妖. This batch adds one necessary support
word, for 91 project-wide, not an N1 vocabulary deck. Both full readings and
their practice subsets are retained; existing 倣う keeps its identity, reading
and metadata. Terminal evidence has unchanged runtime and requires its own
green CI and exact public ZIP verification before checkpoint 398 closes.
Compatible Android `f9b59a2` or later remains required. Physical-phone,
general-release and whole-set acceptance remain explicitly outstanding.

## Batch 062: bounded native/visual checks reconciled; publication pending

The [frozen membership](n1-sources/batch-062-membership.json) selects **俸**
(source row 56) for one evidence-bounded packet. The
[source ledger](n1-sources/batch-062-progress.json) retains the complete frozen
**ホウ / no kun**, ten strokes and **人**, no. 9, visible **亻**.
The source checkpoint inspected **38 complete JMdict families**, six raw
KANJIDIC2 records and twelve actual existing articles. Draft preparation
rechecks those families and adds four complete payment-comparison families:
**42 distinct families**, with seventeen actual existing articles inspected.
No existing article declared 俸 at the source checkpoint, so one necessary
**俸給（ほうきゅう）** support article is now drafted without an inferred
vocabulary level.

The [exact public-entry evidence](n1-sources/batch-062-source-evidence.json)
keeps official-pay associations separate from a government-only rule, annual
salary from an installment schedule, and **年俸（ねんぽう）** from the
incorrect pronunciation ねんぼう. The packet preserves irregular **年棒**,
historical/archaic stipend senses and search-only **俸祿米** without promoting
them into ordinary examples.
The draft supplies the **俸/俸給** and **給/俸給** reciprocal pairs; 給 gains
only one Common words link. It retains all source metadata and selects
**ホウ** through its own linked reading row. **棒・借・付** provide three
curated wrong meanings. Direct salary/income/payment label guards are
declared on the new word, not inferred through existing exclusions.
The [draft audit](n1-sources/batch-062-draft-audit.json) records exact runtime,
source, baseline, link, geometry and font-cmap checks separately from
linguistic review. The draft audit itself is not independent review,
native/phone acceptance or new publication.

The [textual reconciliation](n1-reviews/batch-062-reconciliation.json) closes
the unchanged teaching snapshot `38ab6072` after independent Claude/GPT
initial reviews and two bounded original-Claude dependent confirmations.
Initial process violations and citation corrections remain preserved;
dependent remediation is not retroactive strict initial-process acceptance.

The [execution 383 receipt](n1-sources/execution-383.json) preserves the original
permission denial **before** execution; no start, log or exit artifact existed
at that checkpoint. The approval-capable parent subsequently executed that
exact command once on unchanged content `19615619` and Android `f9b59a2`:
**exit 0, 3m49s, 41 tasks executed**. The
[execution 384 archival receipt](n1-sources/execution-384.json) independently
verifies **RealContentTest 3 + RareHanTest 1**, zero failures/errors/skips,
the exact named cases, post-start timestamps, six provenance hashes,
source/copy XML hashes and the dedicated sibling content root. Batch 061 XML
is not reused as batch 062 acceptance. No redundant Gradle run, permission
workaround, test/assertion change, guest/app heap or archive-guard increase
was made. The qualified host-only 1-GiB core-test setting and original
host-OOM history remain explicit in the evidence.

The [execution 385 preparation receipt](n1-sources/execution-385.json)
freezes the full signed `e157d58c` Git archive: **8,314 runtime hashes**,
**8,336 ZIP entries**, unchanged byte budgets and content version
`545c56b5d4b4e8ef` (**1,074 kanji / 5,032 words / 94 N1 cards**).
The batch-specific fixture compiles with one Gradle worker and its APK
contains the exact archive and both current test classes. Temporary Android
source/assets are removed; production code and runtime content are unchanged.
It prepares production ContentSync **once**, **ホウ / no kun**, ten-stroke
drawing, both **俸/俸給** and **給/俸給** pairs in four directions, System Back
and offline routes. **46 static article selectors / 28 article capture steps**,
44 single-glyph probes including actual **人/亻**, four **俸給** word probes
and four production font rows are preparation, not native-readability acceptance.
The [execution 386 record](n1-sources/execution-386.json) preserves both native
cases passing with individual terminal status **0**, no skips, in **96.065 s**
on owned read-only API35 `emulator-5580`. The exact full archive imports
through production ContentSync **once**, with the expected counts, version,
zero problems and reading-parser epoch 1. Full/Lite ordered **ホウ / no kun**,
curated **ホウ / []**, normalized **ほう / no kun**, persisted Good reading
grade, meaning, both reciprocal pairs in four directions, System Back/offline
routes and ten-stroke reference trace/ungraded practice/recall-miss grade
persistence pass.

The [artifact index](n1-reviews/batch-062-native/execution-386-artifact-index.json)
retains **37 PNGs** and complete raw execution/route/raster receipts.
Twelve coordinator image requests cover **ten distinct image hashes**:
the reading/no-kun and receiving/increase pairs have identical bytes.
Sampled screens show readable examples, long-vowel and employment guidance,
both component links, the reused 給 forward link, meaning/reading feedback
and drawing. Four production font rows display distinct **俸・棒・奉・借・付・
人・亻・木・給・糸・合 / 俸給** without blank/replacement boxes; actual
**亻** fallback is readable, but its face is unidentified. **44 single-glyph
and four whole-word raster probes** pass; hashes alone do not prove readability.
Sideways-scroll reading tables clip offscreen columns; these are not complete
table visual reads. Reference-touch tracing and recall-miss persistence are
not MLKit recognition or correct human recall.

Fresh port/device ownership checks precede launch. Owned parent **17500** /
QEMU **24596** stop with `adb emu kill` exit 0; a separate postrun inventory
confirms both absent, both dedicated worktrees clean and unrelated
`emulator-5556` still present. No teaching/runtime/font/guest-app heap or archive
guard changes, redundant Android384 run, reviewer or publication occur here.
That execution's independent visual gate remained pending.

The [execution 387 visual acceptance](n1-reviews/batch-062-native-acceptance.json)
now reconciles dependent confirmations in the **original Claude Opus 5.5 and
GPT-6.1 Sol sessions**, on unchanged teaching `38ab6072`. Actual process
evidence verifies **28 / 27 serial view calls**, one per response, zero
overlaps, terminal exit 0 and the complete first report/archive before the
second launch. Each reviewer inspected **17 distinct native PNGs** covering
the 37 captures' exact hash groups, the complete three teaching files, three
bounded fixture ranges and the terminal/route receipts. Original and actual
model-visible **900×2000** image payloads are preserved separately from the
**1080×2400** sources; hashes verify bytes, not comprehension.

Both reports establish no actionable defect across correctness, scoped
coverage and comprehensibility within their bounded visible scope. Four font
rows show readable, distinguishable target/look-alike/component glyphs and
both 俸給 characters. The complete visible meaning options are **tiger /
salary; stipend / mosquito / hill; knoll**, not the authored distractor set;
the reading choices are **ホウ / チョウ / オウ / ヨウ**. The intended answers
and feedback are unambiguous. Meaning feedback exits before Next, so it
does **not** establish a newly persisted meaning grade. The sole curated
reading Good and drawing Again persistence remain separately asserted.
The source text, exposed article paragraphs, reciprocal navigation and
explicitly ungraded reference tracing remain consistent.

Horizontal table crops, unseen viewports, the unidentified fallback face,
source-lookup limits and emulator-only evidence remain explicit. Claude's
original process deviations and five optional suggestions are retained;
the dependent visual confirmations do not grant retroactive strict
initial-process acceptance. No teaching fix, accepted Android/native rerun
or new runtime publication was required. Current-main integration, combined
acceptance checks, normal signing/publication, terminal CI and exact public
ZIP hash/budget verification remain the next gate.
Published coverage stays **88 additions; 1,140 to deliver**. No batch 063,
runtime publication or physical-phone/general-release acceptance is claimed.

## Batch 061: bounded native/visual checks reconciled; publication pending

The [frozen membership](n1-sources/batch-061-membership.json) selects **俳**
(source row 54) for one evidence-bounded packet. The
[ledger](n1-sources/batch-061-progress.json) retains the sole source
on-reading **ハイ**, no kun, ten strokes and canonical **人**, no. 9,
appearing as **亻**. Coordinator inspection covers **45 complete frozen
JMdict families**, seven complete raw character records and seventeen actual
existing articles; this is not independent review.

The draft reuses **俳句（はいく）** and **俳優（はいゆう）** without
changing their N2/N3 vocabulary levels, primary readings, titles or exclusions.
No supporting article is added. Both activated baseline pairs link in both
directions; **優/俳優** is included in the all-mapped reciprocal scope and
gains only its missing forward link. **句** has a word article but no kanji
card, so its written metadata remains intact without a broken card link.

The source packet preserves **俳徊** as a search-only spelling of 徘徊,
not an ordinary example, and keeps organization names and haikai's historical/
poetical senses separate. The [public-source evidence](n1-sources/batch-061-source-evidence.json)
records actual headings and failed/partial extraction limits. A labelled
modern-shape mnemonic does not adopt a historical or phonetic derivation.
Proposed practice selects ハイ with both linked support words. The three
curated wrong meanings, **非・悲・借**, avoid 優's actor sense and
芸/演's performance meanings.

The [stroke record](n1-sources/batch-061-stroke-evidence.json) verifies the
exact pinned SVG blob and unchanged converter, with ten strokes and sixteen
points per stroke. The [draft audit](n1-sources/batch-061-draft-audit.json)
checks all **8,311 runtime hashes**, original baseline preservation, all three
reciprocal pairs, the single offered reading key and unchanged archive budgets.
All **368 Python tests** pass. The 33 Han characters in the new/changed
articles are present in the three bundled fonts except **亻**, which requires
system fallback; cmap checks are not native readability evidence.

The [textual reconciliation](n1-reviews/batch-061-reconciliation.json)
closes both model families' teaching review on unchanged snapshot
`2567f5e7b3888f2df3ed560f618341266b471902`. Initial Claude process
noncompliance remains historical; four supervised dependent lexical turns
are prospective remediation, not retroactive initial compliance.
The [execution373 receipt](n1-sources/execution-373.json) preserves the exact
fresh Android command denied before execution. An approval-capable parent
subsequently ran that exact command once against clean content `f75afec0`
and Android `f9b59a2`, completing **41 executed tasks** successfully.
The [execution374 archive](n1-sources/execution-374.json) independently verifies
all six provenance hashes, source/copied XML equality, four exact named cases,
fresh timestamps after the actual start and the dedicated sibling content root:
RealContentTest **3** / RareHanTest **1**, with no failures, errors or skips.
Batch060 XML was not reused, and Gradle was not rerun for archival.
The original denial and host-only heap qualification remain historical;
no guest/app heap, assertion, runtime or archive guard changed.
The [execution375 checkpoint](n1-sources/execution-375.json) prepares and
compiles the [batch-specific native fixture](n1-sources/batch-061-native-preparation.json)
against the exact full `f891cb1e` Git archive: **8,311 verified runtime hashes /
8,333 ZIP entries**, version `d01d660cc41262fe`, **1,073 kanji / 5,031 words /
93 N1 cards**. Existing archive guards pass without changes.
The APK contains the exact archive and both batch061 test classes; temporary
Android source/assets were removed and its dedicated worktree is clean.
The fixture imports through production ContentSync once, with planned
**ハイ / no kun**, meaning/reading feedback, ten-stroke trace and recall-miss
checks, offline routes and System Back. All **three reciprocal pairs**
(**俳/俳句**, **俳/俳優**, **優/俳優**) are covered in six directions.
Its **58 static article selectors / 31 article capture steps**, 44 single-glyph
probes including actual **人/亻**, eight whole-word probes for **俳句/俳優**
and four production font rows are preparation, not native readability evidence.
The [execution376 record](n1-sources/execution-376.json) preserves both native
cases with individual terminal status **0**, no skips, in **108.92 seconds**.
The exact full archive imports once through production ContentSync with the
counts/version above, zero problems and reading-parser epoch 1. Full/Lite
ハイ / no kun, curated ハイ / no kun, persistent Good reading grade,
meaning, all three reciprocal pairs in six directions, System Back/offline,
ten-stroke reference trace/ungraded practice and recall-miss grade persistence pass.
The [artifact index](n1-reviews/batch-061-native/execution-376-artifact-index.json)
pins **40 source PNGs** and complete raw logs/route/raster receipts.
Twelve direct coordinator image inspections show readable/distinct glyphs
in four production font rows, including actual **人/亻**, and readable sampled
article, selection, reading and drawing screens. The actual **亻** fallback
is readable on API35; its face is not identified. Sideways-scroll tables clip
offscreen columns and are not complete-table visual reads. Reference-touch
trace and recall miss are not MLKit recognition or correct human recall.
Fresh 5580/5581 ownership checks passed; owned parent **1528** / QEMU **11340**
stopped with `adb emu kill` exit 0. A separate inventory confirms both absent,
both dedicated worktrees clean and unrelated emulator-5556 still present.
Production code/fonts/guest-app heaps/archive guards are unchanged.
The [execution377 record](n1-sources/execution-377.json) and
[bounded visual reconciliation](n1-reviews/batch-061-native-acceptance.json)
preserve both original reviewer sessions' dependent visual reports on the same
unchanged teaching. Each family inspected **20 distinct PNGs**, all four
teaching files and the assigned native-fixture ranges. Both retain **CLEAN**
correctness, scoped coverage and bounded comprehensibility judgments, without
a new actionable teaching or visible-task defect.

Claude's first visual response paired the font and selection reads, producing
one actual overlap (**061-P3**). Its complete report and audit remain intact.
Two later, separately exiting, single-image original-session turns rechecked
those resources before GPT launched; this is prospective remediation, not
retroactive process compliance. The glyph follow-up also corrects the
original report's understated font-style differences: four different stroke
styles remain readable and distinguishable, while the actual fallback face is
unidentified. GPT's supplement has no overlapping or multi-tool responses.
All **42 actual model-visible 900-by-2000 PNG payloads** are archived separately
from the **40 source 1080-by-2400 files / 20 distinct hashes**.

The actual meaning options are **translate; explanation**, **silkworm**,
**haiku; actor**, and **tree; establish**, not the authored look-alike trio.
The actual reading options are **ナイ・ハン・ツイ・ハイ**. Both complete
visible tasks and feedback have one defensible answer. Cropped sideways-scroll
table cells and unseen article portions are not whole-table/pixel acceptance;
static screenshots do not prove tap chronology or persistence. Original
061-P1/P2 and the new P3 breach stay explicit. Accepted Android374/native376
results are reverified, not rerun. Combined-main and publication gates remain;
this is not delivered teaching, physical-phone or general-release acceptance.
Published coverage stays **87/1,228 additions; 1,141 remain**; the 89
necessary supporting-word additions are unchanged. Accepted batch060 evidence
and its historical limits remain intact, without redundant checks.

## Batch 060: published for bounded owner testing

The [frozen membership](n1-sources/batch-060-membership.json) selects **亭**
(source row 21) for one evidence-bounded packet. Its
[source ledger](n1-sources/batch-060-progress.json) retains ordered
**テイ・チン / no kun**, nine strokes and canonical **亠**, no. 8.
Coordinator inspection covers **51 complete frozen JMdict families**,
six complete raw KANJIDIC2 character records and seventeen actual existing
articles. This is source inspection, not independent content review.

The draft adds one necessary **料亭（りょうてい）** article,
without a vocabulary level inferred from its kanji. Practice selects
テイ; **亭（ちん）**, a garden pavilion, is independently attested and
retained for recognition, not mislabelled as an unmatched source-only reading.
The [Japanese evidence](n1-sources/batch-060-source-evidence.json) separates
actual character/word headings from attribution-only sections. The full
亭 family's performer/restaurant-name suffix senses are restricted to
**てい**, not interchangeable with **ちん**.

No baseline word declares 亭. Both **亭/料亭** and **料/料亭** link in
both directions; existing 料 gains only its forward Common words link.
Existing 停 gains only a link at its labelled modern-shape mnemonic.
Three existing wrong choices, **停・京・享**, avoid the building/height
overlaps of 館 and 高. Two direct conservative word-quiz guards protect
**料亭/レストラン** and **料亭/食堂**, including 食堂's eatery sense
beyond its cafeteria/dining-hall label; these are not unrestricted synonyms.

The [stroke evidence](n1-sources/batch-060-stroke-evidence.json) and
[draft audit](n1-sources/batch-060-draft-audit.json) record actual pinned
SVG conversion and bounded mechanical checks separately from linguistic
and native acceptance. The [textual reconciliation](n1-reviews/batch-060-reconciliation.json)
closes all three facets for complete 亭/料亭 and both actual reused diffs
on unchanged teaching snapshot `ea1dac1a`, using **claude-opus-5.5** and
**gpt-6.1-sol**. Original Claude process findings **060-P1/P2** remain
historical noncompliance; supervised dependent lexical remediation is not
retroactive strict initial acceptance.

The [execution364 blocker](n1-sources/execution-364.json) preserves the original
permission denial **before execution**. An approval-capable parent subsequently
ran that exact command once against clean content `52be1804` and Android
`f9b59a2`, completing **41 executed tasks** successfully. The
[execution365 archive](n1-sources/execution-365.json) independently verifies
all six provenance hashes, source/copied XML equality, four exact named cases,
fresh timestamps after the actual start and the dedicated sibling content root:
RealContentTest **3** / RareHanTest **1**, with no failures, errors or skips.
Existing batch059 XML was not reused, and Gradle was not rerun for archival.
The original denial and host-only heap qualification remain historical;
no guest/app heap, assertion, runtime or archive guard changed.

The [native preparation](n1-sources/batch-060-native-preparation.json) freezes
the complete signed `99d8ace0` Git envelope: **8,331 entries / 8,309 runtime
hashes**, contentVersion `dbf047f0c2e6cd56`, **1,072 kanji / 5,031 words /
92 N1-labelled cards**. Existing budgets and manifest equality pass.
The two test classes compile serially with one worker; the APK contains the
exact full archive. Temporary Android source/assets were removed.
The [execution366 record](n1-sources/execution-366.json) retains provenance,
the fixture diff and compilation receipts.

Prepared coverage uses production ContentSync **once**, full ordered
テイ・チン / no kun and curated テイ / no kun, both **亭/料亭** and
**料/料亭** reciprocal pairs, System Back, offline routes, meaning,
persisted on-reading feedback and nine-stroke drawing. **45 static selectors /
27 article capture steps**, **52** single-glyph probes (including actual
**亠・亻・冖**) and **4** whole-word raster probes were prepared.
Static inspection corrected an exact-heading punctuation mismatch and a
duplicate look-alike in the generated draft before compilation; the final
fixture asserts thirteen distinct intended glyphs.

The [execution367 record](n1-sources/execution-367.json) preserves both native
cases' individual **terminal status 0**, no skips, in **88.09 seconds**.
Production ContentSync imported the exact full archive once, with the expected
counts, contentVersion, zero problems and accepted reading-parser epoch 1.
Meaning, sole curated テイ question and persisted Good grade, no kun log,
both reciprocal pairs in four directions, System Back/offline routes and
nine-stroke touch-reference trace/ungraded practice/recall-miss grade
persistence passed.

The [native artifact index](n1-reviews/batch-060-native/execution-367-artifact-index.json)
pins **36 direct PNGs**, raw logs and route/raster receipts. Eleven coordinator
image inspections show distinct readable 亭・停・京・享・高, actual
亠・亻・冖 fallback components and 料亭 across four production font rows,
plus readable sampled article, selection, reading and drawing screens.
The [execution368 reconciliation](n1-reviews/batch-060-native-acceptance.json)
records original-session **claude-opus-5.5**, then **gpt-6.1-sol**, each viewing
all **19 distinct** screenshot representatives serially. The other seventeen
source PNGs are byte-equivalent copies, not additional independent views.
Their complete reports and actual **900 x 2000** model-visible payloads are
preserved separately from the **1080 x 2400** sources. Both executions exited
0, with no overlapping calls or multi-tool responses; each complete report
and execution audit was archived before the next reviewer started.
A one-image original-Claude clarification supplies its omitted explicit
four-font glyph observations, without replacing the original report.
Neither family established a new actionable teaching or visible-task defect.
Actual meaning choices were mulberry / enjoy; receive benefits /
pavilion; restaurant building / firefly, not the authored distractor trio.
Actual reading choices were ヘイ / テイ / キョウ / バイ; lookup feedback
retains テイ・チン without adding a practice key.
Fallback faces were not identified; sideways-scroll reading tables do not
show every column at once, and 停's native link route was not exercised.
This is not phone, MLKit or human-recall evidence. Original Claude **060-P1/P2**
process noncompliance remains historical, not retroactively accepted.
Fresh 5580/5581 ownership checks preceded the owned read-only API35 helper
(parent **11792**, QEMU **25572**); `adb emu kill` returned 0 and a separate
postrun inventory confirmed both processes absent, both dedicated worktrees
clean and unrelated emulator-5556 still present.

The [execution368 record](n1-sources/execution-368.json) retains the accepted
Android/native results without rerunning them. Bounded independent visual
confirmation is closed. The [combined acceptance audit](n1-sources/batch-060-acceptance-audit.json)
records a fresh fetch and normal merge of current main `48d7110f` (already
ancestral, no conflicts), **368 Python tests**, vocabulary consistency,
validator, manifest freshness, frozen sources, baseline preservation, exact
87-addition local membership, every reading, both reciprocal pairs, generated
strokes, font cmaps and original archive budgets. All **8,309 runtime hashes**
match; accepted Android/native and reviewer evidence was independently
reverified rather than rerun. Runtime teaching is unchanged from `ea1dac1a`.
The [publication record](n1-sources/batch-060-publication.json) records normal
signed fast-forward publication at `7097643bc160103db05e80fc686888cd13313c95`.
Exact-SHA CI [41964226361](https://github.com/stop-cran/learning-japanese/actions/runs/41964226361)
passed. The immutable public ZIP matches every **8,309 runtime hashes**:
**8,331 entries / 30,654,171 compressed / 44,269,593 inflated /
44,001,255 retained bytes**, within unchanged publishing guards.
Published coverage is now **87/1,228 additions; 1,141 remain**,
with **1,072 kanji / 5,031 words / 92 N1 labels / 91 named-source members**
and the separate 妖 exception. The 89 necessary support-word additions are
not the deferred N1 vocabulary deck. Batch061 has not started.
Compatible Android `f9b59a2+`, outstanding physical-phone/general-release
acceptance and all batch059 historical limits remain unchanged.

## Batch 059: published for bounded owner testing

The [publication record](n1-sources/batch-059-publication.json) records normal
signed fast-forward publication of **享**, one necessary **享受（きょうじゅ）**
support article and one narrowly added reused **受** link at
`bdcad7c4b0aec217f42a0fdb880f7a364a49f34f`. Exact-SHA CI
[41956940974](https://github.com/stop-cran/learning-japanese/actions/runs/41956940974)
passed. The immutable public ZIP matches every **8,306 runtime hashes** and
the generated manifest, contentVersion `1f1ad78479e9c1f4`: **8,328 entries**,
30,649,796 compressed / 44,261,811 inflated / 43,993,473 retained bytes.
All original budgets and per-file/path checks pass; contributor evidence
remains in Git and outside the app archive.

Published coverage is now **86/1,228 additions; 1,142 remain**. Current content
contains **1,071 kanji / 5,030 words / 91 N1-labelled cards**, including 90
named-source members and the separate 妖 exception. The 88 added words are
necessary kanji support, not delivery of the deferred N1 vocabulary deck.
Android `f9b59a2+` is required. Physical-phone, general-release and whole-set
acceptance remain outstanding. Historical Claude confirmation noncompliance
remains explicit; bounded remediation is not retroactive strict acceptance.
Batch060 has not started at this publication checkpoint.

### Combined-tree acceptance

The [execution359 audit](n1-sources/batch-059-acceptance-audit.json) records a
fresh fetch and normal merge of current main `633f6002` (already ancestral;
no conflicts or teaching/runtime delta). All **368 Python tests**, validation,
vocabulary consistency, manifest freshness and original archive budgets pass.
The mechanical audit re-extracted all 54 frozen families and checked baseline
985 kanji / 4,942 words / 985 strokes, all **8,306 runtime hashes**, exact
86 local additions, all three reading dispositions, two reciprocal pairs in
four directions, eleven direct word exclusions, pinned eight-stroke geometry
and actual authored-Han font cmaps. Dictionary re-extraction is not a new
linguistic review.

Original two-family reports and dependent confirmations, fresh execution355
Android **3+1** results, both execution357 terminal native cases and all
**48 indexed native artifacts** were reverified without rerunning accepted
work. Original blind reviews used 55 calls each without overlap; Claude's first
confirmation later had one overlapping/multi-tool response, preserved with its
bounded serial follow-up. **059-F1 is resolved**; three optional suggestions
were not adopted. Native visual/drawing, phone and whole-set limits below
remain unchanged. Normal signing, owner fast-forward publication, green
exact-SHA CI and every immutable public ZIP runtime hash are recorded, followed
by a separately verified terminal evidence commit.

### Historical bounded original-session native visuals

[Execution358](n1-sources/execution-358.json) reuses the original Claude and GPT
reviewer sessions serially for dependent visual confirmation of unchanged
`769293c8` teaching. Actual models are **claude-opus-5.5** and **gpt-6.1-sol**.
Each exits 0 after **29 view calls / 20 distinct screenshot payloads**, with
**zero overlapping starts or multi-tool responses**. Claude's complete report
and execution audit are archived before GPT starts. The original reports,
earlier Claude confirmation overlap and its bounded source follow-up remain
unchanged; this does not retroactively establish strict historical compliance.

Both [Claude](n1-reviews/batch-059-visual-claude.md) and
[GPT](n1-reviews/batch-059-visual-gpt.md) find no new actionable teaching or
visible-task defect; **059-F1 remains resolved**. Their
[bounded acceptance record](n1-reviews/batch-059-native-acceptance.json)
separates inherited lexical judgments, newly inspected pixels and the supplied
execution357 operational results. All **35 source screenshots / 20 distinct
hashes / 15 equivalent copies** are accounted for. Actual model-visible
**900×2000** PNG payloads are preserved separately from **1080×2400** sources.
Four production font rows show readable, distinguishable **享・京・厚・高**
and readable **亠・厂・子・口・受/享受**, without blank/replacement boxes.
The recognition example text is visible, but its left reading label is cropped;
neither a complete table nor every article pixel is certified. The fallback
face is unidentified. Static links do not independently prove navigation;
the four transitions and System Back rely on the accepted native assertions.

That was a signed local evidence checkpoint only, without teaching/runtime
changes, Android/native reruns or publication. Combined-current-main integration,
publication checks, signed owner fast-forward, green CI and every immutable
public ZIP runtime hash were then the next gate; the publication record above
supplies those receipts. Compatible Android `f9b59a2+` is required;
physical-phone/general-release and whole-set acceptance remain outstanding.

### Historical native execution checkpoint

[Execution357](n1-sources/execution-357.json) runs the frozen compiled fixture
against the exact full `911431da` envelope on an owned read-only API35 helper.
Both named cases finish with **terminal status 0**, no skips, in **101.725 s**.
Production `ContentSync` imports once: **1,071 kanji / 5,030 words / 91 N1**,
version `1f1ad78479e9c1f4`, zero problems, reading-parser epoch 1. Full and
Lite projections preserve ordered **キョウ・コウ / う.ける**; practice offers
only **きょう**, records its Good grade and produces no kun-reading log.
Both **享/享受** and **受/享受** work in four directions with System Back,
offline meaning/reading sessions and eight-stroke drawing reference tracing.
The trace remains ungraded; the subsequent recall miss persists Draw Again.
This is not MLKit recognition, correct human recall or owner-progress evidence.

The [artifact index](n1-reviews/batch-059-native/execution-357-artifact-index.json)
pins the raw terminal log, route/raster receipts and **35 screenshots**.
Eleven direct coordinator image inspections show readable, distinguishable
**享・京・厚・高**, actual **亠/厂** fallback radicals and **子・口・受/享受**
in four production font rows, with no blank/replacement boxes. The fallback
face is not identified; raster hashes alone are not readability evidence.
Inspected word paragraphs/examples and reciprocal entries remain readable.
Reading tables explicitly support horizontal scrolling; captures with offscreen
columns are not evidence that the whole table was visible simultaneously.
The owned helper (parent **21032**, QEMU **17756**, `emulator-5580`) stopped
with `emu kill` exit 0. A separate inventory confirms both PIDs absent,
both dedicated worktrees unchanged and unrelated `emulator-5556` still present.

This is a signed local native-evidence checkpoint, not runtime publication.
The original two reviewer sessions' serial dependent visual confirmations,
combined-main validation and publication remain pending. Accepted execution355
Android results and historical review/process limits are retained unchanged;
physical-phone/general-release and whole-set acceptance remain outstanding.

### Historical preparation checkpoint

[Execution356](n1-sources/execution-356.json) prepares and serially compiles
the exact full `911431da` Git envelope with production `ContentSync` called
once, not a reduced archive or duplicate parser preflight. All **8,306 runtime
hashes / 8,328 ZIP entries** and the original byte budgets pass. The fixture
uses **1,071 kanji / 5,030 words / 91 N1 cards**, content version
`1f1ad78479e9c1f4`, full ordered **キョウ・コウ / う.ける** metadata and
practice **キョウ / no kun**. Both **享/享受** and **受/享受** are exercised
in four directions with System Back, meaning, persisted on-reading feedback,
eight-stroke reference tracing and offline routes. **44 static selectors /
26 article capture steps**, 36 single-glyph probes including actual **亠/厂**
and four full-word probes are prepared, not native acceptance. The compiled
APK contains both current test classes and the exact archive; temporary Android
source/assets were removed and the dedicated Android worktree is clean.
The [preparation record](n1-sources/batch-059-native-preparation.json) preserves
hashes, the prior-fixture diff and compilation receipts. No emulator or reviewer
was launched. Actual fallback readability, per-case native results, original
reviewers' serial visual confirmations and combined-main publication remain
pending; physical-phone/general-release and whole-set acceptance are outstanding.

Execution353 closed the textual reconciliation on teaching snapshot
`769293c824dc41abb9386e76c4dd5f8c676e48e0`; the original reports and historical
Claude confirmation overlap remain preserved, not retroactively made compliant.
The [execution354 blocker](n1-sources/execution-354.json) preserves the original
permission denial before execution. The parent subsequently ran that exact
command once with approval, without changing permission policy or test assertions.
[Execution355](n1-sources/execution-355.json) independently verifies and archives
the fresh **RealContentTest 3 + RareHanTest 1** results: no failures, errors or
skips, exact named cases, timestamps after the actual start, source/copy hashes
and the dedicated sibling content root. Previous batch058 XML is not reused.
All six provenance hashes match; the qualified host-only 1-GiB test init is
unchanged, with no guest/app heap or archive-guard increase. No Gradle rerun was
needed. This is a signed local evidence checkpoint, not runtime publication.
Native fixture preparation, actual glyph/route checks, original reviewers'
serial dependent visual confirmation and combined-main publication gates remain
pending; physical-phone/general-release and whole-set acceptance are outstanding.

The [frozen membership](n1-sources/batch-059-membership.json) selects **享**
(source row 20) for one evidence-bounded packet. The
[source ledger](n1-sources/batch-059-progress.json) retains all three metadata
readings in order: **キョウ・コウ / う.ける**. Coordinator inspection covered
**50 complete frozen JMdict families**, five raw KANJIDIC2 character records
and nineteen actual existing articles, with bounded returned ranges recorded.
Execution351 adds a local draft, not independent review or delivered teaching.
Four additional complete receiving/acquisition comparison families supplement
those original fifty; all 54 were inspected in bounded fresh returns.

One necessary new **享受（きょうじゅ）** article supports the selected キョウ
reading without an inferred vocabulary level. Existing **教授（きょうじゅ）**
remains a different lexical identity. コウ is qualified source-only lookup
information; 享ける is an attested recognition spelling, illustrated by
生を享ける（せいをうける）, not a general replacement for every 受ける sense.
Full **キョウ・コウ / う.ける** metadata and order remain unchanged;
practice selects only **キョウ**, with an explicit empty kun subset.
Exact Japanese headings and the failed spelling URL lookup remain separately
recorded in the [source evidence](n1-sources/batch-059-source-evidence.json).

Both **享/享受** and **受/享受** link in both directions. The reused 受 card
only gains its forward support link; its metadata is unchanged. Three existing
shape-neighbor distractors and eleven direct conservative word-quiz guards
are recorded in the ledger, not treated as unrestricted synonym rules.
The [stroke evidence](n1-sources/batch-059-stroke-evidence.json) verifies the
actual pinned 3,511-byte SVG/blob and unchanged conversion to eight strokes.
The [draft audit](n1-sources/batch-059-draft-audit.json) checks 49 displayed Han
across the complete new and changed articles. All three bundled font cmaps
cover 47; **亠 and 厂** require system fallback inspection. Cmap absence is
not itself a glyph failure, and no new native or phone evidence is claimed.

Two-family textual review is closed; fresh Android/native/visual and combined-main
publication gates remain pending. Published coverage stays **85/1,228; 1,143 remaining**;
the local draft is not counted as delivered. Compatible Android `f9b59a2+`
is required; physical-phone/general-release and whole-set acceptance remain
explicitly outstanding.

## Batch 058: published for bounded owner testing

The [publication record](n1-sources/batch-058-publication.json) records normal
signed fast-forward publication of **丘**, one necessary **砂丘（さきゅう）**
support article and three narrowly changed reused articles at
`f6d192dba8862a4cb9097410ff630c2ee74aa55e`. Exact-SHA CI
[41948701571](https://github.com/stop-cran/learning-japanese/actions/runs/41948701571)
passed. The immutable public ZIP matches every **8,303 runtime hashes** and
the generated manifest, contentVersion `5e8f3e7e39ea187a`: **8,325 entries**,
30,645,238 compressed / 44,253,753 inflated / 43,985,415 retained bytes.
All original budgets and per-file/path checks pass; contributor evidence
remains in Git and outside the app archive.

Published coverage is now **85/1,228 additions; 1,143 remain**. Current content
contains **1,070 kanji / 5,029 words / 90 N1-labelled cards**, including 89
named-source members and the separate 妖 exception. The 87 added words are
necessary kanji support, not delivery of the deferred N1 vocabulary deck.
Android `f9b59a2+` is required. Physical-phone, general-release and whole-set
acceptance remain outstanding; original review-process limitations are not
relabelled as compliant. At that publication checkpoint, batch059 had not started.

### Combined-tree acceptance

The [execution 349 audit](n1-sources/batch-058-acceptance-audit.json) records a
fresh fetch and normal merge of current main `c064f0c7` (already ancestral;
no conflicts or teaching/runtime delta). All **368 Python tests**, validation,
vocabulary consistency, manifest freshness and original archive budgets pass.
The mechanical audit re-extracted all 68 frozen families and checked baseline
985 kanji / 4,942 words / 985 strokes, all **8,303 runtime hashes**, exact
85 local additions, both reading dispositions, three reciprocal pairs in six
directions, pinned five-stroke geometry and actual authored-Han font cmaps.
Dictionary re-extraction is not a new linguistic review.

Original two-family reports and dependent confirmations, fresh execution345
Android **3+1** results, both execution347 terminal native cases and all
**55 indexed native artifacts** were reverified without rerunning accepted
work. Initial Claude process noncompliance remains explicit; bounded remediation
does not retroactively satisfy that initial contract. The visual, drawing,
phone and whole-set limitations below remain unchanged. This local acceptance
required normal signing, owner fast-forward publication, green exact-SHA CI
and every immutable public ZIP runtime hash; the publication record above
supplies those receipts, followed by a separately verified terminal evidence
commit.

### Bounded original-session native visuals reconciled

The [execution 348 checkpoint](n1-sources/execution-348.json) and
[bounded native acceptance](n1-reviews/batch-058-native-acceptance.json) preserve
the original Claude Opus 5.5 and GPT-6.1 Sol sessions' dependent visual reports.
Both processes exited 0 serially; the first complete report and audit were
archived before the second launch. Each used **36 view calls, one per response,
zero overlaps**, returning all five teaching files, the assigned fixture ranges
and **25 distinct image payloads**. These represent 43 source PNGs with 18
byte-equivalent copies, not 43 independent visual observations. Both found no
actionable defect across the three article-review facets; teaching is unchanged.

The four font rows show distinct readable 丘/兵/近/共 and readable
一/砂/山/丘/砂丘 without replacement boxes. Captured questions use meaning
choices chrysanthemum / hill; knoll / pig; pork / turtle; tortoise, not the
authored look-alikes. Both curated reading questions and drawing feedback are
coherent. The drawing is reference-touch, ungraded practice with an unavailable
handwriting model, followed by a persisted recall miss, **not MLKit recognition
or successful human recall**. Original optional suggestions remain unadopted;
mixed practice/grading app wording is an optional observation, not a new
established content defect.

Source images are 1080x2400; actual reviewer payloads are 900x2000 and are
preserved separately. Horizontal reading-table offsets crop labels in some
views. **Unseen cells and whole-article rendering remain UNVERIFIED**; source
text is not a substitute for missing pixels. Eight coordinator image reads
this execution supplement, rather than replace, the reviewers' provenance.
Fallback-face identity, physical-phone/general-release and whole-set acceptance
remain outstanding. Initial Claude's three overlapping tool starts remain
historical noncompliance; the zero-overlap dependent reviews do not retroactively
certify the initial process contract.

Execution348 was a signed **local evidence checkpoint**, not runtime publication.
Accepted execution345 Android and execution347 native results were not rerun.
**Then-next SAME058:** latest-main integration, all combined-tree acceptance and
normal signing/owner push/green CI/every immutable public ZIP runtime-hash gates
before delivery or batch059. Published coverage then remained **84/1,228; 1,144
remaining**, with compatible Android `f9b59a2+` required.

### Native assertion checkpoint (execution 347)

The [execution 347 checkpoint](n1-sources/execution-347.json) records both
compiled native cases passing with individual terminal status **0**, no skips,
in **102.361 seconds** on the owned read-only API35 helper. Production
ContentSync imported the exact full `00491ddd` envelope **once**: **1,070 kanji /
5,029 words / 90 N1 cards**, contentVersion `5e8f3e7e39ea187a`, zero problems
and reading-parser epoch 1. Full and Lite readings, both curated keys and
persisted Good grades passed. Meaning, all three reciprocal pairs in six
directions, System Back, offline routes, five reference-touch strokes,
ungraded trace and a persisted drawing recall-miss grade passed.

The [artifact index](n1-reviews/batch-058-native/execution-347-artifact-index.json)
preserves complete raw logs, direct PNGs, route/raster receipts and exact
launcher/cleanup provenance. Ten coordinator image inspections show readable,
distinct 丘/兵/近/共 and readable 一/砂/山/丘/砂丘 in all four production font
rows, the N1 count, both reading questions/feedback, reused 丘 examples,
new 砂丘 component links and drawing feedback without blank/replacement boxes.
Other captures awaited the original reviewers' bounded dependent visual checks
at that checkpoint; execution348 above supplies the bounded confirmation.
Raster hashes do not identify fallback faces or certify readability; the
offline reference trace and recall miss are not MLKit or human-recall evidence.

Fresh prelaunch inventory found 5580/5581 free; only owned parent **25124** /
QEMU **19420** was launched and stopped with `adb emu kill` exit 0. A separate
postrun inventory confirmed both processes absent, both dedicated worktrees
clean and unrelated emulator-5556 unchanged. Production code, fonts, guest/app
heaps and archive guards were unchanged; accepted execution345 Android results
were not rerun. No reviewer, runtime publication or batch059 was started.
**Then-next SAME058:** serial dependent visual confirmations in the two original
reviewer sessions, now recorded above; combined-main publication gates remain.
Initial Claude process noncompliance remains historical, not retroactively
accepted. Published coverage remains **84/1,228; 1,144 remaining**; compatible
Android `f9b59a2+` is required. Phone/general-release and whole-set acceptance
remain outstanding.

### Native preparation (execution 346)

The [execution 346 checkpoint](n1-sources/execution-346.json) prepares and
compiles the exact-full-archive native fixture without launching a device.
The [preparation record](n1-sources/batch-058-native-preparation.json) verifies
all **8,303 runtime hashes / 8,325 ZIP entries** and the unchanged publishing
budgets at `00491ddd`, manifest `5e8f3e7e39ea187a`: **1,070 kanji / 5,029 words /
90 N1 cards**. The compiled APK contains both batch058 test classes and that
exact archive; production ContentSync is called **once**, without a duplicate
preflight import or reduced archive.

The fixture covers both curated readings, the new 砂丘 and reused 丘 articles,
the changed 砂 entry and **all three reciprocal pairs in six directions**,
System Back, offline routes, meaning and five-stroke drawing. Static inspection
checks **60 article selectors / 32 article capture steps** against four complete
articles. It caught an ambiguous heading/footer substring before compilation;
the fixture now selects the exact complete 砂丘 heading. The planned 28 glyph
and eight whole-word raster probes require actual native execution and direct
visual inspection; byte hashes and compilation are not readability evidence.

Compilation passed with one worker and no concurrent heavy work. Temporary
Android source/asset were removed and the dedicated Android worktree is clean.
The accepted execution345 Android results below remain unchanged without a
rerun. **Next SAME058 is native execution**, with a fresh device/5580–5581
ownership check, both terminal case0 results, direct PNG inspection and exact
cleanup; then original-session serial visual confirmations and combined-main
publication gates. No native acceptance, runtime publication or batch059 is
claimed. Published coverage remains **84/1,228; 1,144 remaining**; compatible
Android `f9b59a2+` is required. Physical-phone/general-release and whole-set
acceptance remain outstanding.

### Textual closure and fresh Android acceptance

The [execution 344 record](n1-sources/execution-344.json) preserves the
single required fresh Android command's **permission denial before execution**:
interactive approval was unavailable. That attempt produced no fresh results;
existing batch057 XML was not accepted for batch058. An approval-capable parent
subsequently executed the **exact denied command once**, with no permission,
selector, assertion or runtime changes. The [execution 345 archive](n1-sources/execution-345.json)
preserves the original recovery/provenance receipts, fresh XML and complete
Gradle log. The build exited **0**, with **41 tasks executed**. All **three
named RealContentTest cases and one RareHanTest case** passed, with zero
failures, errors or skips.

Archival verification independently checked all six provenance hashes, both
original XML/source-copy hashes, exact case names, timestamps after the actual
start and the dedicated sibling content root. Both worktrees were initially
clean; teaching remains unchanged at `58b53fd3`. No Gradle rerun was needed.
The existing qualified **host-only** core Test 1-GiB init is unchanged;
the original host 512-MiB OOM and permission denial remain historical evidence,
not new failures or native acceptance. Guest/app heaps and archive guards
are unchanged. Native, visual and publication gates remain pending.

The [textual reconciliation](n1-reviews/batch-058-reconciliation.json)
preserves bounded dependent confirmations in **both original reviewer sessions**
on unchanged teaching. Both actual models retain **CLEAN** correctness,
scoped coverage and text comprehensibility for all five teaching files;
no actionable finding or consequential unresolved teaching claim remains
within that scope. No teaching edit was needed. Claude's three suggestions
remain optional, not new requirements.

Each confirmation freshly read the five complete teaching files, both primary
JMdict families and the complete raw 丘 record, plus its own original report
and coordinator-supplied empty teaching diff/baseline diff. Other initial
comparison, source-family, SVG and public-page inspection is inherited,
not a repeated full fresh review. Exact event audits confirm **10 view-only
calls each, one per response, zero overlaps**, terminal serial process exits
and the first complete archive before the second launch.

The initial Claude **three overlaps in two responses remain historical
noncompliance**. Both follow-ups explicitly preserve that limit. The process
disposition is **partially resolved**: bounded remediation is complete, but
the original strict internal-serialization contract is not retroactively
accepted. Textual closure does not erase original reports or process evidence.

The preparation checkpoint above follows this fresh Android archive.
Production single-import native/visual, combined-main and publication gates
remain pending. Fresh Android acceptance is bounded to
the four cases above; no native acceptance, runtime push or batch059 is
claimed. Published coverage remains **84/1,228; 1,144 remaining**.
Compatible Android `f9b59a2+` is required; physical-phone/general-release
and whole-set acceptance remain outstanding.

### Historical initial-review checkpoint

The [original initial-review record](n1-reviews/batch-058-initial-review-checkpoint.json)
preserves blind **Claude Opus 5.5 / GPT-6.1 Sol** reports on the same signed
`58b53fd31b6d55baba32c049fba62ac739feb004` teaching snapshot.
Both report **CLEAN** correctness, scoped coverage and textual comprehensibility
for all five new/changed teaching files, with no actionable teaching finding.
Exact returned-range audits cover all **26 assigned local resources** for each,
including **68 complete JMdict families / 11 raw character records**.
Both independently fetched the bounded public dictionary pages; original
partial-page and recovered local-read limits remain in their reports.

The reviewer processes exited serially, and the complete first original report
was archived before the second launch. However, Claude's execution shows
**three overlapping tool-start events in two responses**, explicitly disclosed
in its report; GPT shows none. This violates the internal one-call instruction.
The history is preserved, not rebranded as strict process acceptance.
The next checkpoint is bounded serial original-session confirmation and
process reconciliation, **not publication or another blind full-dossier review**.
Three nonblocking Claude suggestions remain optional; no teaching edit was
needed or made here. Prior draft validation is inherited on unchanged runtime,
not freshly rerun by this documentation-only checkpoint.

The [draft ledger](n1-sources/batch-058-progress.json) records **丘**, with
both full sourced readings **キュウ / おか** preserved and selected.
The new **砂丘（さきゅう）** support article has no inferred vocabulary
level; alternate **しゃきゅう** and irregular **沙丘** are qualified without
an invented frequency ranking. Existing **丘（おか）** retains its primary
reading, independent **N3** level, title and original **坂** exclusion.
Only its substantive component link and an additive **山** guard change.

All **three selected reciprocal pairs** link both ways, including the
existing **砂** card's new sand-dune link. The **山** card receives a third
safe default wrong answer, **木**, so the new hill answer cannot fill its
legacy random fourth slot. Other metadata and prose on those two reused
kanji cards remain unchanged. The new card uses **兵 / 近 / 共**, not the
overlapping mountain/slope labels, as its three wrong choices.

The [draft audit](n1-sources/batch-058-draft-audit.json) checks all **68
complete frozen families** (65 inherited source families plus three
additional comparisons), exact source membership, baseline invariants,
all **8,303 runtime hashes**, two practice keys, the six directed selected
links and five direct word guards. The unchanged pinned converter generated
**five strokes** from the verified **2,786-byte** SVG. All **37 Han
characters** in the complete new/changed articles have cmap entries in
all three bundled subsets; this is not native readability evidence.

Fresh normal fetch/merge was already up to date before drafting.
The local draft passed **368 Python tests**, validation, vocabulary
consistency, manifest freshness and the original archive budgets.
Its content version is **5e8f3e7e39ea187a**. It adds three runtime files
and changes three reused payloads; **8,297** old runtime hashes remain
unchanged. The source-preparation questions below are historical, not
unresolved claims of draft acceptance.

At that checkpoint, next SAME058 was to resolve the process deviation with bounded serial
original-session confirmation, preserving the original initial history.
Fresh Android,
full-archive native/visual, combined-main and publication gates remain.
That initial checkpoint claimed **no review closure, native acceptance or runtime push**. Published
coverage remains **84/1,228; 1,144 still to deliver**; local
**1,070 kanji / 5,029 words / 90 N1 labels** include this unpublished
addition. Compatible Android `f9b59a2` or later is required; physical-phone,
general-release and whole-set acceptance remain outstanding. No batch059.

### Historical source preparation

The [source ledger](n1-sources/batch-058-progress.json) freezes **丘**,
one remaining source member, at published batch057 base `c064f0c7`.
All **42 complete lexical families**, **23 disjoint comparison families**
and **nine raw KANJIDIC2 character records** were inspected. Full
**キュウ / おか**, grade 8, canonical **一 (1)** and **five strokes**
are preserved in the source evidence, not yet installed as a character card.

Existing **丘（おか）** is a useful exact support candidate; its independent
**N3** level, primary reading and **坂** exclusion must remain unchanged.
Potential new **砂丘（さきゅう）** would support キュウ without an inferred
word level. The complete family retains alternate しゃきゅう and irregular
沙丘; dictionary order does not establish a rarity ranking. The
[Japanese evidence](n1-sources/batch-058-source-evidence.json) identifies
the actual returned headings and the encyclopedia-only extraction limit.
Neither 比丘（びく） nor archaic 丘（つかさ） changes the full source readings.

Mountain/slope labels and legacy fallback choices need deliberate quiz
review, not title-string comparison. All selected reciprocal pairs must
include reused articles and the existing 砂 card if 砂丘 is authored.
No runtime draft, final curation, geometry, font/native acceptance,
independent review or new publication is claimed here.
Published coverage remains **84 additions; 1,144 still to deliver**.

## Batch 057: local unreviewed runtime draft

The [draft ledger](n1-sources/batch-057-progress.json) now records **企**,
one necessary **企てる（くわだてる）** article without an inferred word level,
and the sole substantive component-link addition in existing
**企業（きぎょう）**, whose independent **N3** level and original safeguards
are unchanged. Both selected support pairs link both ways; **企 / 企業**
is also the one activated baseline pair.

Full ordered **キ / くわだ.てる・たくら.む**, grade 8, canonical **人 (9)**
and **six strokes** remain intact. Practice selects **キ / くわだ.てる**;
the separately attested godan verb **企む（たくらむ）** has its own plain
recognition row. Its usual-kana spelling is not an obsolete-pronunciation
claim or a false link to primary くわだてる. The
[Japanese evidence](n1-sources/batch-057-dictionary-evidence.json) verifies
the exact character/verb/compound headings, allocation, attachment and
qualified scheming tendency without an absolute bad-intentions rule.

The unchanged pinned converter generated all six strokes from the verified
**2,966-byte** SVG. The [audit](n1-sources/batch-057-draft-audit.json)
checks exact membership, **194 complete frozen families** (183 original plus
11 additional comparisons), every runtime hash, original baseline metadata
and geometry, two practice keys, two reciprocal pairs, eleven direct word
guards and the original archive budgets. All **52 authored/reused-article
Han characters** have cmap entries in all three actual bundled subsets;
this is not native readability evidence.

Fresh normal fetch/merge was already up to date before drafting.
The local draft passed **368 Python tests**, validation, vocabulary
consistency and manifest freshness at **c16988151f0d2d9c**.
It adds three runtime files and changes only the existing 企業 link;
**8,296** existing runtime hashes remain unchanged.

Next SAME057: two serial blind different-model-family content reviews of
one normally signed teaching snapshot, all three facets across both complete
new articles and the actual reused passage. Reconciliation and applicable
fresh Android/native/visual/current-main/combined-tree/publication gates
remain. **No runtime push or independent acceptance** is claimed.
Published coverage stays **83/1,228; 1,145 remaining**; local
**1,069 kanji / 5,028 words / 89 N1 labels** include this unpublished addition.
Compatible Android `f9b59a2` or later is required; physical-phone,
general-release and whole-set acceptance remain outstanding. No batch058.

### Historical source preparation

The [membership](n1-sources/batch-057-membership.json) freezes **企**, source
row **27**, as one evidence-bounded addition. The
[preparation ledger](n1-sources/batch-057-progress.json) records coordinator
inspection of **167 complete frozen lexical families**, **16 disjoint comparison
families**, seven full raw character records and 17 actual existing articles.
This is source preparation, not independent review or authored coverage.

Full ordered **キ / くわだ.てる・たくら.む**, canonical **人 (9)**,
grade 8 and **six** strokes remain preserved. The exact native families
distinguish ichidan **企てる（くわだてる）** from godan **企む（たくらむ）**.
The former's tiptoe sense alone is marked archaic; the latter's usual-kana
annotation is not evidence that its pronunciation is obsolete or invalid.
Exact Japanese headwords, allocation, useful examples and register
qualification remain the next bounded step, not established by this packet.

Proposed minimal support is the existing **企業（きぎょう）**, retaining
its independent **N3** vocabulary level and direct **会社** guard, plus a
necessary new **企てる** article without an inferred vocabulary level.
No exact native-verb article exists. The recognition/practice disposition of
**たくら.む** remains open; it must not be hidden, relabelled as
くわだてる or called unattested. Additional **企画** and enterprise derivatives
are inspected alternatives, not automatic support requirements.

Adding the card will activate one baseline declared pair, **企 / 企業**.
Its substantive component link and reciprocal support link are pending;
incidental mentions in パイプ・中小・会社・商社 do not create four additional
ownership obligations. Actual **計・図・承** planning/undertaking labels
overlap the proposed meaning and are not safe wrong answers.
Final title, three wrong choices, affected fallback choices and any necessary
direct word guards must be checked against the actual draft.

The exact pinned KanjiVG inventory identifies **04f01.svg**, blob
`f3de6a127c93b832727576d7bc8c69583d31b483`, **2,966 bytes**.
Inventory is not downloaded geometry or native rendering evidence.
SVG conversion/count reconciliation and all final authored-Han/font checks
remain pending. No runtime content, manifest version or published count
changes at this checkpoint: **83/1,228 additions delivered; 1,145 remaining**.
Compatible Android `f9b59a2` or later is required; physical-phone,
general-release and whole-set acceptance remain outstanding.

## Batch 056: local unreviewed runtime draft

The local draft now adds **乏** and its two necessary support articles
**乏しい（とぼしい）** and **貧乏（びんぼう）**, without inferred vocabulary
levels or changes to existing runtime articles. Full ordered readings remain
unchanged; practice selects **ボウ** and **とぼ.しい**, while **とも.しい**
has its own qualified recognition row without a false primary-reading link.
Two support pairs link both ways, and 貧乏 links its existing 貧 component.
The [draft ledger](n1-sources/batch-056-progress.json) records nine direct
word-quiz safeguards, three semantically wrong kanji choices, legacy fallback
inspection and nine additional complete comparison families.

The standard converter generated the pinned four-stroke model; CRLF output
is compared with the earlier LF candidate after newline normalization.
Fresh all-authored-Han cmap checks and structural/source audits are mechanical,
not independent linguistic or native acceptance. Canonical **丿** and **饉**
(in the justified existing-word exclusion 飢饉) require fresh bounded native
fallback checks; no new 饉 card is added. The local snapshot must
receive two serial blind different-model-family reviews before acceptance;
no new content is published. Published coverage remains **82/1,228;
1,146 remaining**, with compatible-client, phone/general-release and
whole-set qualifications unchanged.

### Historical source qualification

The [membership](n1-sources/batch-056-membership.json) freezes **乏**, source
row **10**, as one evidence-bounded addition. The
[preparation ledger](n1-sources/batch-056-progress.json) records author inspection
of **46 complete frozen lexical families**, **nine comparison families**, eight
raw character elements and 13 actual existing articles. This is source
preparation, not independent content review or runtime authoring.

Full ordered **ボウ / とぼ.しい・とも.しい**, canonical **丿 (4)**, grade 8
and primary **four** / alternate **three** stroke-count annotations remain
separate. The exact adjective family establishes both とぼしい and ともしい;
missing priority flags do not establish that the latter is archaic or rare.
Proposed minimal support is **乏しい（とぼしい）** plus **貧乏（びんぼう）**,
with **欠乏（けつぼう）** an alternative, not an automatic third article.
None has an existing matching word article. The bounded
[dictionary evidence](n1-sources/batch-056-dictionary-evidence.json) now verifies
the exact Japanese adjective and compound headings, predicate/adnominal
constructions and constituent ボウ allocation. The two proposed supports are
selected for the next draft, not installed runtime articles.

Daijisen independently recognizes **ともしい** with the same insufficiency
and poverty senses, alongside separate historically illustrated senses.
Its present-day relative frequency/register remains **UNVERIFIED**: neither
those other senses' classical examples nor absent JMdict priority supports
calling the insufficiency reading archaic or rare. Retain a separate recognition
row without falsely linking to a primary ともしい article. Proposed practice
is ボウ and とぼ.しい; final curation still needs the actual reviewed draft.

The comparison evidence preserves overlap with **貧しい・少ない・不足**;
do not manufacture strict money-versus-resources compartments. There are no
activated baseline declared pairs. Current 貧乏 mentions in 貧しい and 金持ち
are comparison passages, not automatic reciprocal-link obligations. Support
scope is two words; final quiz exclusions, reading queue and installed link
ownership remain pending.

The exact pinned four-path SVG is acquired and converted outside runtime with
the unchanged converter. Canonical top 丿 and four primary strokes agree;
the alternate three-stroke annotation remains source metadata, not another
accepted order. All three bundled fonts contain 乏 but lack 丿 and the
source-only SVG label 丶. Retain the canonical radical; fresh RareHan/native
fallback readability remains required. Candidate cmap checks are not native
readability evidence, and 丶 need not enter learner prose.
The [qualification audit](n1-sources/batch-056-qualification-audit.json)
records hashes, conversion, bounded font scope and unchanged runtime.

The source-qualified checkpoint's next step was to fetch/normal merge latest main before drafting, finalize actual
quiz labels/direct guards and reciprocal links, audit all final authored Han,
then freeze a normally signed local draft for two serial blind
different-model-family reviews.
Runtime was unchanged at that source-only checkpoint; published coverage was **82/1,228; 1,146 remaining**.
No batch057, accepted055 test/review rerun or unreviewed content publication.
Physical-phone/general-release and whole-set acceptance remain outstanding.

## Batch 055: accepted bounded owner-testing publication

The [publication record](n1-sources/batch-055-publication.json) records signed
accepted `37586858eefef6b9d07c14cd4efd77a9afa12576`, green CI `41913785373`
and all **8,293 immutable public ZIP runtime hashes** verified. Terminal
`9b5e9fd9f596801eb78078ab14e4c4b35973479d` published its receipts.
Published coverage is **82 additions; 1,146 remaining**: 1,067 kanji /
5,025 word articles / 87 N1 labels, including 86 named source members and 妖.
Curated **ジョウ** and the necessary historical 丞相 support are unchanged.
Accepted fresh Android 3+1, two native terminal case-0 results and both original
visual confirmations retain their exact provenance and limits in that record;
none is claimed as new batch056 evidence. Original archive guards and
compatible Android `f9b59a2` or later remain required. Physical-phone,
general-release and whole-set acceptance are explicitly outstanding.

### Historical local textual review closure

Both blind initial reviews of signed teaching snapshot
`a532c4d436726e6eeb46ff78cc3dc1a039d6f19e` are archived:
[Claude Opus 5.5](n1-reviews/batch-055-initial-claude.md) and
[GPT-6.1 Sol](n1-reviews/batch-055-initial-gpt.md). Each found **CLEAN**
correctness, scoped coverage and textual comprehensibility separately for
the complete **丞** and **丞相** articles. The
[reconciliation](n1-reviews/batch-055-reconciliation.json) establishes no
actionable teaching defect; four optional expansions were not adopted.
The tentative 役人 comparison was adjudicated without a new exclusion:
its broad official category does not establish an equivalent office label.
No teaching change or correction confirmation was needed.

Both processes exited serially and the complete first report/execution
receipt was archived before the second launch. Actual **42/44 tool calls**
returned all **26 assigned resources** for each, including all **14 complete
frozen families**, nine raw character records, seven comparison kanji,
six comparison words, both archived Daijisen sections and the pinned SVG.
**Claude made two internal two-call overlaps; GPT made none.** Neither
had failed or truncated reads. Strict internal serialization was not fully
achieved; original deviations remain recorded. Returned bytes do not prove
comprehension, equal review depth or native-speaker certification.

The [fresh mechanical audit](n1-sources/batch-055-review-source-audit.json)
preserves baseline metadata/geometry and exact original safeguards, all
**8,293 runtime hashes**, **19 authored Han** in all three bundled cmaps,
the unchanged manifest **66fa8fda924b856d** and original archive budgets.
Validator and manifest checks are fresh; **368 Python tests** and vocabulary
receipts are inherited from execution 308 on unchanged runtime, not new tests.
Older **しょうじょう** constituent allocation remains **UNVERIFIED** and
excluded from positive teaching and practice; no missing lexical example
is manufactured for the two source-only kun readings.

Next SAME055: fresh Android **3+1**, supported-native/visual/drawing/
article/Back/offline checks, exact full-envelope ContentSync once per attempt,
then current-main integration and publication acceptance. No content was pushed;
published coverage remains **81/1,228; 1,147 remaining**. Physical-phone,
general-release and whole-set acceptance remain outstanding.

### Historical validated local UNREVIEWED draft

The [membership](n1-sources/batch-055-membership.json) still freezes **丞**,
source row **6**, one bounded addition. Source preparation/qualification at
`55e38131` / `e5446a76` remains historical evidence, not independent review.
Before runtime drafting, normal signed merge `c2004b72` integrated main
`998eca51`. Its 号・番・目 articles are preserved byte-for-byte, with no
overlapping teaching conflict. The original source-preparation base remains
recorded separately; the mechanical draft base is the integrated tree.

The [draft ledger](n1-sources/batch-055-progress.json) and
[audit](n1-sources/batch-055-draft-audit.json) record one 丞 card, one necessary
**丞相（じょうしょう）** support article and **six generated strokes**.
Full ordered **ジョウ・ショウ / すく.う・たす.ける**, grade 9 and canonical
**一 (1)** remain intact. Practice selects only **ジョウ**, with its own
linked row. The [Japanese evidence](n1-sources/batch-055-dictionary-evidence.json)
establishes that allocation and the helping contribution of both components.
Older whole-word **しょうじょう** is recognized without an **UNVERIFIED**
constituent allocation; the two kun readings remain qualified source-only
lookup information. Ordinary 救う/助ける do not license invented 丞 spellings.

All **14 complete frozen families** were inspected at author stage: the
original three lexical/nine comparison families and two additional
[office-title comparisons](n1-sources/batch-055-draft-comparison-jmdict.xml).
The historical-title example is an original role description with full kana
and translation, not a purported quotation or contemporary office claim.
There is **one reciprocal support pair/two directed links**, a substantive
link to existing 相, and no activated baseline pair or reused runtime edit.
Three direct word guards against 大臣・首相・総理大臣 are conservative
translation-overlap safeguards, not transitive closure or interchangeable offices.
The three curated 蒸・乗・水 labels and all **12** legacy short-card fallback
labels were checked. Overlapping 助 already has three distinct wrong choices.

The unchanged stroke generator's output equals the qualified pinned SVG
conversion after normal text LF normalization; its Windows CRLF is preserved,
not a geometry edit. All **19 final authored Han** are present in all three
bundled font cmaps. That is not native readability, drawing or phone acceptance.
The final checks record **368 Python tests**, validator **0 errors**, the
existing **2122/2431 pilot-stage** vocabulary limit, fresh manifest
**66fa8fda924b856d**, all **8,293 runtime hashes**, original baseline preservation
and unchanged archive guards: **8,315 entries**, **43,962,576 retained** /
**44,230,914 inflated** / **30,070,428 local ZIP bytes**.

Next is SAME055's **two serial blind different-model-family reviews** of one
normally signed complete teaching snapshot, then reconciliation and fresh
Android/native/visual/current-main/publication gates. This draft is not pushed,
review-closed or published. Published coverage stays **81/1,228; 1,147 remaining**;
draft counts **1,067 kanji / 5,025 words / 87 N1 labels** are not delivered counts.
Compatible Android `f9b59a2` or later is required; physical-phone/general-release
and whole-set acceptance remain outstanding. No056 before accepted055 publication.

## Batch 054: accepted bounded owner-testing publication

The [publication record](n1-sources/batch-054-publication.json) records signed
accepted merge `ffe45e9fc6eba82e4e0e6c3f53608d916a791eba`, green CI
`41901290268` and its immutable public ZIP: all **8,290 runtime hashes** match,
**8,312 entries**, with the original archive budgets unchanged. Published
coverage is **81/1,228; 1,147 remaining**: 1,066 kanji / 5,024 word articles /
86 N1 labels, including 85 named-source members and the separate 妖 exception.
The one new **且つ** article is necessary kanji support, not an N1 vocabulary deck.

The [combined acceptance](n1-sources/batch-054-acceptance-audit.json) records
**368 Python tests**, source/baseline/exact membership, all reading dispositions,
reciprocal links, generated strokes, all 19 authored Han/font checks, vocabulary,
validator, fresh manifest and budget checks. Four upstream-only articles
九・四・回・度 were preserved verbatim from current main; the only merge conflict
was the regenerated manifest. Batch054 teaching and its practice selections
are unchanged. Full ショ・ソ・ショウ / か.つ metadata remains; only か.つ is offered.
The comparative register claim remains UNVERIFIED and omitted.

Accepted Android **3+1**, native **two terminal case-0** results and both original
reviewer visual confirmations were reverified, not rerun. The
[native record](n1-reviews/batch-054-native-acceptance.json) retains the actual
tested version `fa89fc674144b377`; merged publication uses `8846e9a9dc29d24c`.
The original full envelope passed production ContentSync once. Actual meaning
choices used cedar/chicken/mosquito, not the authored 目・日・助 trio.
Curated かつ and drawing grades were persisted; drawing was geometry-only
reference tracing and a recall miss, not ML Kit recognition or human recall success.

Both visual confirmations used **24 serial calls / 18 returned PNGs** each,
without overlaps or failed/truncated calls. Source 1080 × 2400 captures were
returned at 900 × 2000; both byte sets remain separate. Clipped table columns
and hidden text are not full-article/all-cell certification. 苟 rendered readably
in a shared fallback style; its actual face is unknown, not four bundled designs.
Compatible Android `f9b59a2` or later is required. Physical-phone/general-release
and whole-set acceptance remain outstanding. Terminal publication receipts
are verified separately before yielding; no batch055 starts in this checkpoint.
The earlier local checkpoints below are historical.

### Historical local textual review closure

The [reconciliation](n1-reviews/batch-054-reconciliation.json) preserves
independent **claude-opus-5.5** and **gpt-6.1-sol** initial reports on signed
`4fb51498f6912169499456031380ce2353373397`. Both complete articles,
**且** and **且つ**, are CLEAN separately for correctness, scoped coverage
and textual comprehensibility. No actionable teaching defect was established;
five Claude optional suggestions were adjudicated as nonblocking and not
adopted. GPT proposed none. Teaching and manifest bytes are unchanged.

Both processes exited serially and the complete first report was archived
before the second launch. Actual **56/55 calls** returned all **32 assigned
resources** for each reviewer, including all **31 frozen dictionary families**,
eight raw character records, actual comparison articles, five archived
Japanese dictionary page sections and the pinned SVG. Claude made **one
internal two-read overlap** despite the serial-tool instruction; GPT made none.
Neither had failed or truncated reads. Original reports and the deviation
remain intact; returned bytes do not prove comprehension or equal review depth.

The [fresh mechanical audit](n1-sources/batch-054-review-source-audit.json)
checks preservation, links, readings, geometry, all **8,290 runtime hashes**
and unchanged archive guards. **苟** still requires actual supported-native
fallback/readability inspection. Next are fresh non-skipped Android **3+1**
checks, supported-native routes and original-reviewer visual confirmations,
then combined-main validation and publication acceptance.
Published additions remain **80/1,228; 1,148 remaining**. Compatible Android
`f9b59a2` or later is required; physical-phone/general-release and whole-set
acceptance remain outstanding.

### Historical local unreviewed runtime draft

The [draft audit](n1-sources/batch-054-draft-audit.json) and
[execution 299](n1-sources/execution-299.json) record one **且** card,
one necessary **且つ（かつ）** support article and five strokes generated
from the qualified pinned SVG by the unchanged converter. Full source
**ショ・ソ・ショウ / か.つ** order is preserved; only **か.つ** is selected
for practice. There is one selected reciprocal pair, no baseline activations
and no changed reused runtime article.

The support article uses the two inspected dictionary example frames rather
than inventing a broad attachment or register rule. Its nine direct
exclusions protect actual additive labels and secondary senses; they do not
form a transitive clique. The three kanji distractors are **目・日・助**.
All twelve short-card legacy fallback labels were compared at author stage.
The final authored Han audit explicitly retains **苟** as requiring native
fallback/readability inspection; font cmap coverage is not rendering acceptance.
The unverified comparative register claim is omitted, not converted into a
formal-only or written-only prohibition.

This is a **validated, local UNREVIEWED draft**, not published coverage.
Two serial blind model-family reviews of the same frozen teaching and all
applicable Android/native/visual/current-main/publication gates remain.
Published additions stay **80/1,228; 1,148 remaining**. Physical-phone,
general-release and whole-set acceptance remain outstanding.

### Historical source qualification

The [membership](n1-sources/batch-054-membership.json) selects **且**,
frozen source row 3, against published `672266d5`. The
[source ledger](n1-sources/batch-054-progress.json) records inspection of
**24 complete frozen JMdict families**: six lexical / 160 lines and
18 comparison / 663 lines, eight raw character records and sixteen actual
existing articles. Full **ショ・ソ・ショウ / か.つ**, five strokes and
canonical **一 (1)** remain intact.

The minimal support candidate is **且つ（かつ）**, also spelled 且 and
marked usually kana. **暫且（ざんしょ）** is obsolete and
**苟且（こうしょ）** archaic; **苟且（かりそめ）** belongs to a
separate whole-word family and does not allocate ソ to 且.
The [qualified source evidence](n1-sources/batch-054-dictionary-evidence.json)
now verifies the exact Japanese headings and additive constructions.
Daijisen and Kanjipedia allocate **ショ** through **苟且（こうしょ）**;
it remains archaic recognition, not proposed practice. **ソ・ショウ**
remain explicitly limited source-only metadata, not invented word examples.
Proposed practice is on `[]` / kun `[か.つ]`, with one new support article
and one reciprocal pair; none is runtime metadata yet.

Existing また・しかも・更に and other connective articles expose overlapping
quiz labels; their distinct spellings, senses, easier levels and exclusions
must remain intact. Seven additional complete frozen families and ten actual
additive articles were inspected, bringing the extracted packet to **31 distinct
families**. Nine direct word-guard proposals remain subject to the final draft
title audit; they are not a transitive exclusion clique.

The full pinned five-path SVG matches its inventory blob and was converted
outside runtime content by the unchanged converter. Candidate font cmaps are
mechanical evidence only: **苟** is absent from all three bundled fonts and
requires actual fallback inspection if retained. Every final authored Han and
native readability still need checking. An explicit comparative register claim remains **unverified**:
failed or irrelevant navigation is retained, not treated as an inspected lesson.
Do not repeat that search loop or invent a formal-only rule; acquire exact
evidence if available or keep the draft's teaching claim narrowly additive.
Historical preparation-ledger pending fields remain distinguishable from this
later qualification.

At that source-only checkpoint there were no runtime teaching, manifest,
independent review, fresh Android/native check or publication changes.
Published coverage stayed **80/1,228; 1,148 remaining**.
Compatible Android `f9b59a2` or later and outstanding physical-phone,
general-release and whole-set qualifications remain unchanged.

## Batch 053: accepted bounded owner-testing publication

The [publication record](n1-sources/batch-053-publication.json) records signed
accepted commit `381996ab63d54bec6e39f7ba58be2655ae71b53a`, green CI
`41887646248` and its immutable public ZIP: all **8,287 runtime hashes** match,
**8,309 entries**, original archive budgets unchanged. Published coverage is
now **80/1,228; 1,148 remaining**: 1,065 kanji / 5,023 word articles /
85 N1 labels, including 84 named-source members and the separate 妖 exception.
The two new word articles are necessary kanji support, not an N1 vocabulary deck.

Both original independent textual reviews and dependent visual confirmations
are closed with no actionable teaching defect. Their complete reports and
process limitations remain in the [reconciliation](n1-reviews/batch-053-reconciliation.json).
Fresh combined-tree **368 Python tests**, source/baseline/membership,
readings/links/strokes/fonts, vocabulary, validator and manifest checks passed.
Accepted Android **3+1** and native **two terminal case-0** results were
reverified without rerunning them. The full archive passed production
ContentSync once; the actual reading session exercised both curated kinds.
Actual meaning wrong labels differed from the authored trio; the observed
choices had one defensible answer, not certification of every quiz pool.

The [native record](n1-reviews/batch-053-native-acceptance.json) preserves
21 distinct viewports, clipped-table limits and geometry-only drawing:
reference touches and a recall miss are not ML Kit recognition or human
successful recall. Compatible Android `f9b59a2` or later is required.
Physical-phone/general-release and whole-set acceptance remain outstanding.
Terminal publication receipts are recorded separately before the next batch.
The earlier draft and preparation checkpoints below are historical.

### Retained local unreviewed draft

The [draft ledger](n1-sources/batch-053-progress.json) now records **丙** and
exactly two necessary support articles, **丙（へい）** and **丙午（ひのえうま）**.
Both full readings remain in source order and both are selected for practice.
Two selected 丙 support pairs link both ways; 丙午 also links its existing 午
component without assigning that N5 card new support ownership.
No supporting-word vocabulary level is inferred.

The card uses a labelled modern-shape mnemonic and `structure-unclassified`;
the pinned unchanged converter supplies five runtime strokes. The actual
wrong labels are 内 “within, inner”, 肉 “meat; flesh” and 病 “illness”.
The ledger distinguishes their author-stage semantic check from unperformed
native quiz acceptance and records the specific word-title/guard decisions.
The label and calendar examples are original explanatory examples, not corpus
attestations or independent transfer evidence.

This is **unreviewed local teaching**, not accepted or published content.
Two serial blind different-model-family reviews, reconciliation, fresh
Android/native/visual checks and all integrated publication gates remain.
Published coverage stays **79/1,228; 1,149 remaining**. Compatible Android
`f9b59a2` or later and outstanding physical-phone, general-release and
whole-set qualifications remain unchanged.

### Retained qualified-source checkpoint (before drafting)

The [qualified-source record](n1-sources/batch-053-dictionary-evidence.json)
inspects eight named Japanese dictionary sections across seven raw pages.
Exact **丙（へい）** is a third-rank/class label; **丙（ひのえ）**
is the third heavenly stem. Exact **丙午（ひのえうま）**, also **へいご**,
combines that stem with the Horse branch and is term 43 in the sixty-term
cycle. Ten stems, twelve branches and sixty combined terms remain distinct.
The frozen contract-label sense is restricted to へい; the newly inspected
Japanese entries corroborate rank, not a mandatory legal convention.

Proposed practice selects both **ヘイ / ひのえ**, with exactly two necessary
new support articles: **丙（へい）** and **丙午（ひのえうま）**. No vocabulary
level is inferred from the N1 kanji. These are qualified proposals, not
authored cards or runtime selections. Both 丙 support pairs must link both
ways; the new 丙午 article must also link the existing 午 component, without
silently assigning or rewriting that N5 card. Alternate へいご recognition
must not be presented as the primary reading of a linked ひのえうま model.
Final quiz titles, wrong choices, exclusions and full authored-Han inspection
remain draft-stage work.

The entire pinned five-path SVG agrees with canonical **一 (1)** and the
frozen stroke count: the top bar is stroke 1; the 内-like group is strokes
2–5, with its inner descending stroke reaching the top bar. The unchanged
converter's candidate remains outside runtime content. Shinjigen's fish-tail
and Jitsu's pedestal/shaft-foot origin accounts are not adjudicated: use a
labelled modern-shape mnemonic and `structure-unclassified`, not a settled
origin or phonetic claim. Of 18 candidate characters, **冂** is absent from
all three bundled fonts; supported-native fallback readability remains
necessary if it appears in the future teaching. The other 17 have cmap
entries in all three fonts, not native-readability acceptance.
No runtime teaching, manifest, independent review, Android/native acceptance
or publication is changed. Published coverage stays **79/1,228; 1,149 remaining**.
Compatible Android `f9b59a2` or later and the outstanding physical-phone,
general-release and whole-set qualifications remain unchanged.

### Retained source-preparation checkpoint

The [membership](n1-sources/batch-053-membership.json) selects **丙**,
frozen source row 5, against published `e16c95b3`. The
[source ledger](n1-sources/batch-053-progress.json) records inspection of
**33 complete frozen JMdict families**: 11 lexical / 195 lines and
22 comparison / 687 lines, nine raw character records and eight existing
articles. Full **ヘイ / ひのえ**, five strokes and canonical **一 (1)**
remain intact. No runtime draft, quiz selection or support edit is made.

The standalone family's rank/class/contract-party sense is restricted to
**へい**; its separate calendar sense says especially **ひのえ**.
Candidate support is **丙（へい）** and **丙午（ひのえうま）**, subject
to exact Japanese dictionary qualification and a minimal-support decision.
丙午 also has the documented reading へいご; neither a shared spelling
nor a kana substring establishes unrestricted interchange. The ten stems,
twelve animal branches and sixty-term cycle must not be conflated.

There are no baseline declared 丙/word pairs or existing 丙 word article.
The existing 病 card mentions 丙 only in a labelled modern-shape mnemonic;
that is not lexical support or evidence of historical formation. 三's
quantity meaning must not be treated as an automatically safe wrong answer
for a third-rank title. Pinned SVG inspection, font/native acceptance,
independent reviews and all publication gates remain pending.
Published coverage stays **79/1,228; 1,149 remaining**. Compatible Android
`f9b59a2` or later is required; physical-phone/general-release and whole-set
acceptance remain outstanding.

## Batch 052: published and verified for bounded owner testing

The [publication record](n1-sources/batch-052-publication.json) closes **弐**
at signed acceptance `92d64ec0`, with the narrow existing **二（に）, N5**
reuse and no new word article. Published coverage is **79/1,228 additions;
1,149 remaining**: **1,064 kanji / 5,021 words / 84 N1 labels**, comprising
83 named source members plus the separate 妖 exception.

The [combined acceptance audit](n1-sources/batch-052-acceptance-audit.json)
records a fresh latest-main fetch/non-rewriting merge without conflicts,
368 passing Python tests, validator/vocabulary/fresh-manifest checks,
frozen sources, exact original baseline/exclusion guards, readings, reciprocal
links, pinned strokes, whole-authored-text fonts and unchanged archive budgets.
The exact immutable public ZIP matches the manifest and all **8,283 runtime
hashes**; relevant CI completed successfully.

Fresh Android execution 283's **3+1 non-skipped cases**, accepted native
attempt 3's **two cases**, and both original-session visual confirmations
were reverified, not rerun. The full production import occurred once per article
attempt. Both actual models, **claude-opus-5.5** then **gpt-6.1-sol**, returned
23 serial visual calls and 16 PNG payloads each, without overlap. Original
reports, failures and the initial Claude internal overlap remain preserved.
The [native acceptance record](n1-reviews/batch-052-native-acceptance.json)
distinguishes source PNGs from resized returned payloads and corrects Claude's
self-reported 22 calls to the observed 23 without editing its report.

弋 is readable through a shared fallback of unidentified face; the table's
clipped columns do not establish full-article rendering. Actual meaning choices
use fallback labels, not the authored 式・武・三 trio. Reference-touch tracing,
geometry-only ungraded feedback, recall miss and grade persistence are not
MLKit recognition, successful unaided recall or negative-geometry testing.
Source-only そえ and the independent Japanese whole-heading limit for 弐つ
remain qualified outside practice. Compatible Android `f9b59a2` or later is
required; physical-phone/general-release and whole-set acceptance remain
outstanding. No batch 053 starts in this checkpoint.

### Retained textual-review checkpoint

The bounded draft adds **弐**, six strokes generated by the unchanged pinned
converter, and a narrow alternative-spelling note/backlink in existing
**二（に）, N5**. No duplicate 弐 word article is created. 二 retains its
stable identity, primary reading, title, easier level and written metadata
**[二]**. Exactly one selected support pair links both ways; there are no
activated baseline declared 弐/word pairs. The incidental ordinary 二つ
comparison is not an additional support assignment.

The card preserves full ordered **ニ・ジ / ふた.つ・そえ**, canonical
**弋 (56)** and six strokes. Practice is **ニ only**, with empty kun practice.
弐心's **じしん pronunciation** is marked obsolete, not its entire family.
弐つ remains qualified old/documentary recognition with the Japanese whole-heading
limit disclosed; **そえ** stays source-only without a verified lexical example.
The title **two (formal numeral)** describes a spelling distinction, not a
new numeral meaning. The three actual wrong labels are **式 / ceremony; formula**,
**武 / military; warrior**, and **三 / three**. 二 and 双 already have three
curated wrong choices; their labels are not treated as safe random alternatives.
参's numeral sense is not erased by its participation title. No new word title,
word exclusion, historical formation or modern legal mandate is introduced.

The [draft ledger](n1-sources/batch-052-progress.json) records the exact reused
passage delta, source/reading/quiz/link decisions and pending acceptance gates.
The [draft audit](n1-sources/batch-052-draft-audit.json) records 368 passing
Python tests, validator/vocabulary/manifest checks, exact source and baseline
preservation, all **8,283 runtime hashes** and unchanged archive guards.
The [stroke/font audit](n1-sources/batch-052-stroke-audit.json) checks the
complete new card and changed reused article: **15 of 16 authored Han** are
present in all three bundled fonts; **弋** needs supported-native fallback
readability evidence. Cmap presence and inherited occurrences are not native
acceptance. The local tree has **1,064 kanji / 5,021 words / 84 N1 labels**,
including this unpublished addition, not an increase in delivered coverage.
The historical source records below remain intact.

The [textual reconciliation](n1-reviews/batch-052-reconciliation.json) preserves
both blind initial reports on signed `c7aeff7`: actual **claude-opus-5.5** and
**gpt-6.1-sol** found no actionable defect in either complete teaching file,
including both reused passages, across correctness, scoped coverage and textual
comprehensibility. No teaching changes or correction confirmations were needed;
three Claude optional groups were not adopted. Both processes exited serially,
and the first report was archived before the second launch. Each used **29 tool
calls**, with all **23 assigned resources** returned without truncation or failed
tools. Claude's first two teaching reads overlapped internally, explicitly
self-disclosed; GPT had no overlap. Strict internal serialization was therefore
not fully achieved, and the original deviation is retained. Returned bytes do
not prove comprehension or native readability.

The [fresh mechanical recheck](n1-sources/batch-052-review-source-audit.json)
confirms unchanged runtime/source/baseline/reading/link/geometry/font/manifest
and budget evidence; the 368-test, validator and vocabulary receipts remain
explicitly inherited from the byte-identical draft, not fresh execution-282 tests.
The next checkpoint is fresh Android **3+1** and supported-native full-archive
import, **弋** fallback/readability, meaning/reading/drawing/article/reciprocal/
Back/offline routes and bounded original-reviewer visual confirmation. Latest-main
integration, combined validation, CI and exact public-ZIP acceptance still follow.
Physical-phone/general-release and whole-set acceptance remain outstanding.
Published coverage stays **78/1,228 additions; 1,150 remaining**. No batch 053
or second runner is started.

### Retained qualified-source checkpoint

The [membership](n1-sources/batch-052-membership.json) freezes **弐**,
source row 323, against published `77e9ccf2b86dce58abc09e5eb3c399e79320fe37`.
It is a bounded formal-numeral/shared-identity/rare-reading case, selected
after comparing remaining source candidates rather than source order.
The [source ledger](n1-sources/batch-052-progress.json) records inspection
of all **16 complete frozen JMdict families**: six lexical / 158 lines
and ten comparison / 328 lines, plus nine raw character records and nine
actual existing articles.

Full metadata stays ordered **ニ・ジ / ふた.つ・そえ**, six strokes,
canonical **弋 (56)**. The numeral family includes 弐 alongside 二,
but that does not make every family reading an ordinary reading of each
spelling. 弐つ（ふたつ） has an old/legal-document usage note;
弐心's **じしん** has an obsolete-reading flag. Archaic 副弐（ふくじ）
does not establish **そえ** merely through its English backup gloss.
The [qualified-source record](n1-sources/batch-052-dictionary-evidence.json)
now retains six inspected Japanese dictionary sections across four raw
pages. Daijisen explicitly gives **に【二／弐】**, the documentary
alternative-spelling note, and **弐心（じしん／にしん）**. Kanjipedia
corroborates ニ・ジ and ふたつ. Proposed practice is **ニ only**, with
empty kun practice; all four raw readings remain intact.

**そえ** remains explicitly source-only lookup information: KANJIDIC2
lists it, but no lexical example is established here. Jitsu's **そえる**
and supplement/secondary senses provide related character-dictionary
context, not an exact modern **弐（そえ）** word or productive inflection.
The exact **弐つ（ふたつ）** spelling and old/legal-document note are
verified in the complete frozen JMdict entry, not an independently acquired
Japanese whole-headword entry. These limits must survive drafting.

Existing **二（に）** is a genuine same-family reuse candidate, not an
automatic reason to create a duplicate word article for 弐. A future narrow
alternative-spelling explanation and backlink must preserve 二's identity,
primary reading, N5 level and written-word kanji metadata. No support edit
or quiz selection is committed. 二 and 弐 cannot be treated as different
numeral meanings merely to manufacture wrong answers. Formal-number
comparisons are not extra assignments; no legal mandate, current frequency
or historical formation is inferred.

There are no baseline declared 弐/word pairs or existing 弐 teaching
occurrences. Proposed support is one narrow **二（に）** reuse note, with
the future 弐-card/二-word pair linked in both directions; no duplicate
word identity is needed. The full pinned six-path SVG was inspected:
canonical 弋 consists of stroke 2 and strokes 5–6; the alternative Nelson
一 is stroke 1 and inner 二 is strokes 3–4. Conversion is an external
candidate only, using the unchanged converter. Candidate font coverage is
mechanical evidence, not native readability; standalone 弋 and any other
missing candidate glyphs need supported-native inspection if actually used.
The future entire authored/changed text still needs its own font audit.
No runtime card, independent review, Android/native run or publication occurs here.
Published batch 051 remains delivered: **78/1,228 additions; 1,150 remaining**,
with **1,063 kanji / 5,021 words / 83 N1 labels**. Compatible Android
`f9b59a2` or later is required; physical-phone/general-release and whole-set
acceptance remain outstanding. Continue the same 052 bounded draft cycle.

## Batch 051: retained textual-closure checkpoint

The bounded draft adds **匁**, one necessary **匁（もんめ）** mass-unit
article, and four strokes generated by the unchanged pinned converter.
The [draft ledger](n1-sources/batch-051-progress.json) retains the full
empty on'yomi list and ordered **もんめ・め**. Only **もんめ** is selected
for practice, with its own linked support. **百匁（ひゃくめ／ひゃくもんめ）**
is qualified recognition: the complete JMdict family marks it archaic
and flags **ひゃくめ** as irregular kana usage. Character/suffix dictionaries
support shortening, including the spelling **目（め）**, but no separate
Japanese 百匁 heading was independently verified.

The mass spelling stays **匁**, not the family's historical 文目 spelling.
Pearl use is distinguished from historical silver-money values; no
frequency ranking, legal rule, fixed money conversion or historical
formation is taught. Canonical **勹 (20)** is retained with a labelled
modern-shape mnemonic. Three actual wrong labels are **久** / a long time,
**文** / sentence, writing, and **包** / wrap; enclose. Similar shape or
shared radical does not make their meanings answers to the unit question.
The support word has no inferred vocabulary level.

Exactly one reciprocal kanji/word pair is required; no baseline declared
word pair is activated and no reused teaching passage is changed.
The gram comparison distinguishes unit size rather than treating grams
as synonymous with monme. Direct exclusions must follow actual label
overlap, not shared measurement tags.

The [reconciliation](n1-reviews/batch-051-reconciliation.json) preserves
blind initials by actual **claude-opus-5.5** and **gpt-6.1-sol** at
`07b359c`, followed by both original-session confirmations of `ca54f1e`.
Claude diagnosed a minor omitted qualification; both initials had observed
the irregular-kana evidence, so it is not a uniquely discovered source fact.
The two-line fix explains that flag and the dictionary's shortened-unit
spelling without adopting the unsupported frequency word "usually."
Both original sessions now judge both complete articles CLEAN on all three
facets. Six optional expansion/polish groups remain optional and unadopted.

Reviewer processes were serial, with each original report archived before
the next launch. Initial tool calls were **38/40**: Claude had **one internal
guidance-view overlap**, despite its initial self-report; GPT had none.
Both HTML reads truncated. GPT recovered its final line during the initial;
Claude's partial line 1876 was recovered only in its original-session
confirmation. That incidental line is 目 sense 11, not sense 13 as the
coordinator's confirmation prompt mistakenly said; the unit sense is 1888.
Original reports and corrections are preserved without rewriting history.
Both dependent confirmations used **9 serial view calls**, with no overlap,
failure or truncation. All 23 assigned resources returned after recovery,
not every initial response complete or strictly serial. Supplied dictionary
pages are not fresh retrievals; returned bytes do not prove comprehension.

The [review audit](n1-sources/batch-051-review-audit.json) records fresh
368 passing Python tests, validator/vocabulary/manifest checks, exact source
and baseline preservation, all **8,281 runtime hashes** and original archive
budgets. The [current stroke/font audit](n1-sources/batch-051-review-stroke-audit.json)
checks every authored Han character: **six of seven** are in all three bundled
fonts; **勹** needs supported-native fallback readability evidence.
Its inherited occurrence is not that evidence. No font or app code changed.

This is **local textual closure**, not native acceptance or publication.
Fresh Android/native/visual checks and latest-main/combined-tree/CI/
exact-public-ZIP acceptance remain pending. The source-only checkpoints
and original draft audits are historical, not current unauthored or
unreviewed status. No Android/native run, content push or batch 052 occurs here.
Published coverage remains **77/1,228 additions; 1,151 remaining**.
Continue the same 051 cycle, not 052.

### Retained qualified-source checkpoint

The [qualified-source record](n1-sources/batch-051-dictionary-evidence.json)
and [audit](n1-sources/batch-051-qualified-source-audit.json) add six exact
Japanese dictionary sections from four externally saved raw pages.
Daijisen and Nikkoku qualify **もんめ** as the traditional mass unit;
Daijisen and Nipponica explicitly mention pearl use, so the mass sense is
not labelled wholly obsolete. Keep the frozen JMdict mass spelling
restriction **匁** rather than generalizing the combined 匁／文目 heading.
Historical silver-money uses stay separate, with no fixed yen or universal
ryō conversion and no detailed current legal claim.

Kanjipedia explicitly lists **もんめ・め**. Nikkoku identifies shortened
目（め）, and Daijisen's number-attached suffix gives 百目. Together with
the complete frozen 百匁 family, these qualify bounded shortened-reading
recognition, not an unrestricted number paradigm. A separate Japanese
百匁 headword was not found: machine-generated examples, missing pages
and 百目 pages about a yōkai are not unit-heading evidence. Proposed
practice is only **もんめ**, preserving both full readings and their order;
one necessary standalone mass-unit word article remains unauthored.

The entire pinned four-path SVG was inspected and verified against its
Git blob before unchanged-converter generation of an **external-only**
candidate. Its 勹 group contains strokes 1–2 and agrees with canonical
radical 20; the nested 丿 alternate-index annotation does not replace it.
Kanjipedia and Nipponica give different historical formation accounts;
neither is adopted. Use `structure-unclassified` and a labelled
modern-shape mnemonic, not a component-based etymology.
All three unchanged bundled font cmaps cover 匁, but lack the candidate
component characters **勹・乂・丿**. This is a future native-fallback
obligation if those components are written, not proof of glyph failure
or readable rendering. Eleven candidate characters were checked; a future
draft must audit every character it actually introduces.

No runtime draft, independent review, Android/native run or publication
occurred. The full source/baseline audit, exact 21-family re-extraction
and all 8,278 runtime hashes remain preserved; the original preparation
audit is byte-preserved. Published coverage is still **77/1,228 additions;
1,151 remaining**. Continue the same 051 draft/review/acceptance cycle,
not 052.

### Retained source preparation

The [membership](n1-sources/batch-051-membership.json) freezes **匁**,
source row 122, against published `6af98cb717755690a9ca793e5454a96ebd7a8f9f`.
It is a bounded mass-unit, shortened-reading and spelling-restriction case,
selected after comparing remaining candidates rather than source order.
The [source ledger](n1-sources/batch-051-progress.json) records coordinator
inspection of all **21 complete frozen JMdict families**: three lexical
families / 63 lines and eighteen comparison families / 676 lines. Nine
complete raw character records and nine actual existing articles were also
inspected. The initial escaped 目 metadata line was truncated; targeted
recovery returned it and the remaining 匁/勹 records completely.

Full metadata remains empty on'yomi and ordered **もんめ・め**, four strokes,
canonical **勹 (20)** and source grade 9. The mass sense in JMdict 1536280
is restricted to 匁, unlike the family's historical-money sense; its 文目
alternative must not be generalized to mass. 百匁 has whole readings
ひゃくもんめ / ひゃくめ with separate archaic-sense and irregular-kana
annotations. Exact Japanese headings must still qualify the shortened
reading, usable number forms, spelling and present-day/register boundaries.
No historical money conversion, etymology, legal status or frequency is
inferred from those records. Existing 文/目 articles are not unit-support
articles merely because their characters or readings resemble 文目.

No runtime card, support word, quiz selection, SVG conversion or font/native
acceptance is created here. There are no baseline declared 匁 word pairs or
current 匁/もんめ teaching occurrences. A single necessary standalone
mass-unit article is only a candidate, pending source qualification.
Published coverage remains **77/1,228 additions; 1,151 remaining**.
Continue the same 051 source gate before drafting, independent review and
fresh acceptance; no 052, second runner or premature publication.

## Batch 050: published for bounded owner testing

The [combined acceptance audit](n1-sources/batch-050-acceptance-audit.json)
and [publication ledger](n1-sources/batch-050-publication.json) record signed
accepted commit `5391847e65b1484d0789f5cdbcceba4ab87c3e58`. A fresh
fetch and normal merge found main already integrated, with no teaching changes.
All 368 Python tests, validator, vocabulary consistency, fresh manifest,
frozen-source membership, baseline readings/levels/exclusions, exact links,
stroke conversion, font dispositions and unchanged budgets pass.
[CI run 41835434229](https://github.com/stop-cran/learning-japanese/actions/runs/41835434229)
completed successfully. Its immutable public ZIP matches the manifest and
all **8,278 runtime hashes**: 8,300 entries, 30,608,068 compressed bytes,
44,190,545 inflated bytes and 43,922,207 retained bytes. Contributor evidence
is excluded; safe paths and per-file limits pass. Terminal evidence-commit
CI/ZIP and owner issue readback are recorded by the execution checkpoint
before the next batch; this ledger cannot embed its own eventual commit SHA.

The [native acceptance record](n1-reviews/batch-050-native-acceptance.json)
and [execution 269](n1-sources/execution-269.json) preserve the recovered
native/Android evidence and both original-session visual confirmations.
The original compile permission denial remains historical. Genuine native
attempts 1 and 2 failed on an uncomposed paragraph and an ambiguous selector;
their logs, fixtures and artifacts are retained. The separate accepted
fixture adds an explicit scroll before the unchanged ジン assertion and
narrows the 辰巳 selector. No production, teaching, heap or guard changed.
Attempt 3 has two terminal case-zero results, no skips, in 35.722 seconds.
The full archive passes through production ContentSync once per article
attempt: 1,062 kanji, 5,020 words, 82 N1 cards, no problems, reading epoch 1,
full ordered シン・ジン / たつ and empty on / sole たつ practice. Offline
reciprocal navigation, both 農/震 component links and System Back pass.
Fresh execution-267 Android 3+1 XML names, timestamps and source/copy hashes
were reverified, not rerun or replaced by batch-049 results. The historical
512-MiB host-test OOM and bounded 1-GiB host-only headroom remain distinct
from unchanged native guest/app heaps; that host init was not used for native.

Original **claude-opus-5.5**, then **gpt-6.1-sol**, each inspected the same
twelve accepted screenshots after reading their own original report,
unchanged teaching and actual diff. Their processes exited serially; the
first report was archived before the second launch. Each made **19 serial
view calls**, with zero overlaps, failures or truncations, returning twelve
actual image payloads. Complete reports and read receipts are preserved.
These are dependent visual confirmations, not new blind initial reviews
or reviewer-executed native tests. Source PNGs are 1,080 × 2,400; the view
tool returned 900 × 2,000 PNGs. Both byte sets and their separate hashes and
dimensions are archived, not falsely equated.

No actionable visual defect was established. 辰/農/震/長 are distinguishable
in four production font rows; 28 Paint probes support four raster styles
for those characters and one shared Gothic-like fallback for 厂/氵/已.
That fallback is readable, but its actual face is unknown, not four bundled
designs. The reading table's right edge and initial bottom input toolbar
limit the viewports; hidden columns, whole articles, quiz/drawing sessions
and physical phones are not certified. Twelve additional hash-equivalent
viewports are not extra independent reads. Exact temporary cleanup and
owned-helper shutdown receipts are retained; the Android worktree is clean.

**Published:** **77/1,228 additions delivered, 1,151 remaining**, including
batch 050's 辰 card, generated strokes, necessary 辰 word article and the
two reviewed 農/震 component links. Current totals are 1,062 kanji,
5,020 words and 82 N1-labelled cards: 81 named source members plus 妖.
No batch 051 begins in this checkpoint.
Compatible Android `f9b59a2` or later remains required; physical-phone,
general-release and whole-set acceptance remain explicitly outstanding.

### Retained textual closure

Two blind, read-only initials using actual **claude-opus-5.5** and
**gpt-6.1-sol** reviewed the same signed draft `cc51de4`.
Both complete new articles and **both exact 農/震 component-link additions**
were assigned from the start and separately judged CLEAN for correctness,
scoped coverage and textual comprehensibility. No actionable defect or
consequential unsupported teaching claim was established. The explicitly
source-only ジン row still has no verified lexical allocation; closure does
not convert that disclosed limit into a verified usage.

The [reconciliation](n1-reviews/batch-050-reconciliation.json) preserves both
complete original reports and one Claude optional wording/voicing group,
not adopted. No teaching fix or changed-text confirmation was necessary.
The reviewers exited serially, with **34/36 tool calls**, zero internal
tool overlaps and zero XML-range violations. Each initial metadata call
truncated within the final 龍 element; targeted recovery completed it.
All **21 assigned resources** were returned after recovery, not every
individual call untruncated. Exact returned prefixes/ranges and process
receipts establish byte coverage, not comprehension. Both reviewers used
the supplied dictionary pages; neither freshly retrieved them upstream.
Claude's reused-passage line citations are off by one; both actual deltas
are at line 22. Original reports remain unchanged.

The [fresh review audit](n1-sources/batch-050-review-audit.json) records
368 passing Python tests, validator/vocabulary/manifest/budget checks,
complete source/baseline/reading/link/stroke/font checks and all
**8,278 runtime hashes**. Teaching and runtime are unchanged.
At that textual checkpoint, fresh non-skipped Android 3+1, supported-native shape/fallback readability,
full-archive single production import, article/reciprocal/Back/offline
routes and bounded independent visual review remained next; the evidence
checkpoint above now closes those gates. Latest-main,
combined checks and publication gates follow, not precede, that acceptance.
The batch remains local and unpublished: **76/1,228 additions delivered;
1,152 remaining**. No 051 or reopening of accepted 049.

### Retained draft evidence

The qualified sources now support one necessary **辰 たつ** sign article,
one kanji card and **seven exact pinned-converter strokes**. Full
シン・ジン / たつ metadata and order are preserved; only たつ is selected
for practice. The ジン row explicitly retains the source-only lexical
allocation limit instead of inventing an example. No vocabulary level
is inferred from the N1 kanji.

The actual three wrong labels are 農 / agriculture; farming,
震 / quake; tremble, and 長 / long, chief. Their ordinary secondary
senses do not make those labels answers to the Dragon-sign question.
There is no standalone 竜/龍 word card and no established direct
word-label collision requiring an exclusion. The one declared 辰 pair
links both ways; there are no baseline declared pairs to activate.
Only the substantive component introductions in **both 農 and 震**
gain a link. Both exact deltas belong in the initial review scope.

The [draft audit](n1-sources/batch-050-draft-audit.json) records complete
frozen-source re-extraction, baseline/metadata/reading/link checks,
all runtime hashes, generated geometry, whole-authored-text font cmaps
and combined-tree checks. The [stroke audit](n1-sources/batch-050-stroke-audit.json)
keeps actual missing cmap characters and their native-fallback obligations:
32 of 34 Han characters across both new and both changed articles occur
in all three fonts; **厂 and 氵** need supported-native readability evidence.
All 368 Python tests, validator, vocabulary check, fresh manifest and local
archive budgets passed at the draft checkpoint; all **8,278 runtime hashes**
matched. Those historical checks were not linguistic or native acceptance.
The textual closure above now follows that draft; Android/native,
integration and publication acceptance remain pending.

### Retained source qualification

The [qualified-source record](n1-sources/batch-050-dictionary-evidence.json)
adds eight exact Japanese dictionary/encyclopedia sections from seven saved
raw pages. Actual 辰 たつ and 辰年 たつどし headings qualify the sign and
year expression; the character entry's explicit 戊辰 ぼしん example and
separate compound heading qualify シン without substring allocation.
Full **シン / ジン / たつ** remains unchanged. ジン has no independently
verified lexical example in this bounded evidence: retain it as explicitly
qualified character-source lookup information, not an invented example or
an invalid/obsolete/name-only reading claim. Proposed practice selects only
たつ with one necessary standalone sign article; no extra calendar article.

The complete pinned **seven-path SVG** was inspected before external
unchanged-converter candidate generation. Its general-radical group is
the whole 辰 (161), not the visible 厂 group. Use a labelled modern-shape
mnemonic and `structure-unclassified`; no historical/phonetic account is
adopted. All three packaged cmaps cover nine of ten candidate characters;
**厂 is absent** and needs actual fallback/readability evidence if authored.
Cmap absence is not a glyph failure, and no native result is claimed here.
Historical hour alternatives, traditional bearing versus modern
compass points, 辰巳 southeast and lunar-month boundaries remain explicit.
Those source-stage candidate checks are now followed by the unreviewed
draft above. No teaching or runtime acceptance is claimed; published
coverage is unchanged.

[Batch 050](n1-sources/batch-050-progress.json) selects only **辰**,
frozen source row **1070**, on published base `b189ed6`.
The [membership](n1-sources/batch-050-membership.json) records the fresh
complexity comparison: 辰 has 26 complete lexical families and three
source readings, versus 竜's 174 families and five readings.
Navigation probes 戌 and 龍 are outside the frozen named set and are not
selected. Neither source-order position nor a shared reading establishes
membership or a need for another card.

The packet preserves full **シン / ジン / たつ**, seven strokes,
grade 9 and canonical radical **辰 (161)**. Coordinator inspection covers
**26 lexical and 17 disjoint comparison families**, eight complete raw
character records and fifteen actual existing articles.
There is no activated baseline declared word pair.
Existing 農 and 震 contain substantive 辰-shaped component descriptions;
the two link-only edits must be assigned explicitly in initial reviews.
The incidental branch sequence in 午 does not require broad backlink work.

The dispositions distinguish the Dragon sign from the creature 竜/龍,
historical 辰 east-southeast from 辰巳 southeast, the twelve signs from
sixty calendar combinations, and lunar month three from Gregorian March.
The source retains competing historical hour mappings.
Whole-word 壬辰 じんしん and 時辰 じしん do **not** by themselves establish
辰's ジン allocation; that lexical allocation remains explicitly unverified.
No reading is dropped or labelled obsolete/name-only by assumption.
辰砂/辰沙 preserve the spelling restriction on しんさ; 辰星's multiple
astronomical senses remain separate rather than becoming a universal gloss.

Standalone 辰 たつ support and sole-kun practice were proposed at the
source stage and are now authored in the unreviewed local draft.
No extra dragon, astronomy, historical or mineral article is
committed; support-word levels are not inferred from N1 kanji.
The [preparation audit](n1-sources/batch-050-preparation-audit.json)
checks exact frozen inputs, complete re-extraction, original baseline
invariants and unchanged runtime hashes. It is not independent linguistic,
font, native or publication acceptance. Japanese-heading and SVG qualification
now have the bounded evidence above; all post-draft acceptance gates remain.
Published coverage stays **76 / 1,228**, with **1,152 remaining**.
Batch 049 is not reopened; physical-phone, general-release and whole-set
acceptance remain explicitly outstanding.

## Batch 049: published for bounded owner testing

The [publication receipt](n1-sources/batch-049-publication.json) records accepted
commit `228d5fa`, published recovery head `8af945e`, green content CI
`41820500539` and all **8,275 runtime hashes** in the exact immutable public ZIP.
Both original GitHub server-error request IDs remain historical evidence.
One authorized ordinary owner-scoped fast-forward succeeded after service
backoff and fresh unchanged-main verification; no authorization, signing,
permission or archive guard was changed. Accepted teaching/runtime bytes were
unchanged, so reviewers, Android and native checks were not repeated.

This brings bounded published additions to **76 / 1,228**, with **1,152 remaining**.
The [native acceptance](n1-reviews/batch-049-native-acceptance.json) and original
review reports retain their viewport, fallback-face and source-inspection limits,
including the host-only memory retry. Compatible Android `f9b59a2` or later is
required. Physical-phone, general-release and whole-set acceptance remain
explicitly outstanding. Final evidence-commit CI/archive and owner issue readback
are recorded externally before checkpointing for batch 050.

[Batch 049](n1-sources/batch-049-progress.json) selects only **丑**,
frozen source row 2, on accepted published base `e91eec0`.
Selection compared 丑's 19 complete lexical families and two source readings
with 辰's 26 families and three readings; it was not source-order selection.
A navigation probe of 戊 was rejected because it is outside the frozen named set.
The [membership](n1-sources/batch-049-membership.json) preserves full
**チュウ / うし**, four strokes, grade 9 and canonical radical **一 (1)**.
The packet retains **19 lexical and 19 disjoint comparison families**,
seven complete raw character records and coordinator inspection of seventeen
actual existing articles. No baseline declared word pair is activated.

The source dispositions separate the second/Ox sign from the existing animal
noun 牛 (うし), whose sourced N3 vocabulary level and direct 牛肉 exclusion
remain unchanged. Calendar compounds are whole-word candidates until exact
Japanese headings establish allocation; the raw 丁丑 reading ひのとのうし
is retained rather than silently normalized. Historical north-northeast differs
from 丑寅's northeast; competing hour mappings and the twelfth lunar month
must not become one universal modern interval or Gregorian December.
Night expressions retain broad versus clock-specific senses, rare ateji and
search-only spelling flags. Seasonal day expressions do not make every
丑の日 a summer-only date or 土用 a synonym of Saturday.
No historical ritual instruction is selected.

At source preparation, standalone support, practice keys, distractors,
direct exclusions and link changes were still unselected. The
[preparation audit](n1-sources/batch-049-preparation-audit.json) checks exact
frozen inputs/re-extractions, source membership, baseline invariants and
unchanged runtime hashes; it is not linguistic or native acceptance.
The subsequent [qualified evidence](n1-sources/batch-049-dictionary-evidence.json)
and [audit](n1-sources/batch-049-qualified-source-audit.json) resolve eight exact
Japanese dictionary sections on seven saved raw pages. Daijisen and Kanjipedia
qualify standalone うし; Daijisen qualifies whole 丑年 うしどし. Daijisen's
explicit 丁丑 character example plus the actual Nikkoku heading ていちゅう
qualify チュウ allocation; Nikkoku 辛丑 しんちゅう corroborates calendar use.
Nikkoku's alternative ひのとうし differs from frozen JMdict ひのとのうし:
both remain recorded, without a silent source correction. Inline recognition
can use ていちゅう without selecting that alternative or another word article.

The draft now supplies one `words/丑.md` sign article, sole うし practice and
`quizOnyomi: []`, retaining full チュウ / うし metadata. Omission from practice
is a bounded usefulness decision, not an obsolete, invalid or name-only label.
The kanji and word titles are **Ox zodiac sign**. Three wrong labels are
五 **five**, 互 **mutual** and 土 **earth, soil**, checked against actual
comparison cards and applicable frozen families. A conservative direct
丑/牛 word guard protects associated-animal label overlap; 牛/牛肉 is not
a transitive exclusion. Existing 牛's reading, N3 vocabulary level and
original 牛肉 guard remain unchanged. The one required reciprocal pair
is 丑 ↔ `words/丑.md`; no baseline declared pair is activated. Both existing
寅 articles receive only a narrow link at their substantive 丑寅 comparison.
These exact link diffs belong in the initial reviews, not a reopening of 048.
The historical hour alternatives and lunar-month boundary are qualified;
traditional 北北東 and the dictionary's thirty-degree bearing are not
silently equated to an exact modern sixteen-point compass bearing.
丑寅 うしとら is independently qualified as northeast.

The complete pinned four-path SVG was inspected before generating the runtime
stroke file with the unchanged converter; it equals the qualified external
candidate exactly. Its general-radical 一 group is the middle horizontal,
stroke 3. The draft uses a labelled modern-shape mnemonic and
`structure-unclassified`; no historical or phonetic account is selected.
Fresh draft inspection covers all 38 complete families, seven raw character
records, eight actual pre-existing articles, all eight qualified Japanese
sections and the full SVG. Full authored/touched-text font checks find 23 of
25 Han characters in all three unchanged fonts; inherited 宀/氵 require an
explicit supported-native/visual disposition. Cmap presence is not readability.

The [draft audit](n1-sources/batch-049-draft-audit.json) records complete
baseline preservation, exact membership/reading/link/geometry checks and all
**8,275 runtime hashes**. Current main `5f460b8` was merged normally at
signed `dae3cf7`, including language-metadata tooling. Combined-tree validation,
vocabulary consistency, manifest regeneration, archive budgets and **368 Python
tests** pass; EN remains schema 1 with explicit en/ja language fields.
The initial exact reused-text audit detected Git CRLF versus `read_text` LF;
the external adapter normalizes line endings before enforcing the exact two
link edits, without changing repository tooling or permitting extra edits.
An intermediate external-adapter indentation error was corrected before the
successful audit; neither failed attempt is an acceptance.

The [textual reconciliation](n1-reviews/batch-049-reconciliation.json) now
closes two blind initial reviews on signed draft `0e73a41`, using actual
`claude-opus-5.5` and `gpt-6.1-sol`. Both reviewed the two new articles and
both exact 寅 link changes from the start, returning separate correctness,
scoped-coverage and comprehensibility verdicts for all four scopes.
No actionable defect or consequential unresolved claim was established.
Four Claude optional groups remain nonblocking and were not adopted; no
teaching changes or repeat confirmations were needed.

The [review audit](n1-sources/batch-049-review-audit.json) preserves both
complete original reports and execution receipts: serial process exits,
39/38 tool calls, zero internal overlaps or XML-range violations, and all
24 assigned resources returned per reviewer. Returned bytes do not prove
comprehension. The first report was archived before the second launch.
A launcher-wrapper failure occurred before Copilot started; its record is
preserved, and it was not a reviewer or a permission denial. Claude fetched
the pinned SVG independently; GPT fetched the actual Nikkoku 丁丑 entry.
The supplied seven dictionary pages are not independent fresh retrievals.

This is local **textual closure**, not publication or native acceptance.
Fresh combined-tree checks still pass all 368 Python tests and all 8,275
runtime hashes without a teaching or manifest change. Every fresh
Android/native/visual, latest-main and publication gate remains. No
Android/native run, push or batch 050 occurs here. Batch 048 is already
published and verified for bounded owner testing, not reopened by the
historical draft section below.
Published coverage remains **75 additions; 1,153 still to deliver**.
Physical-phone/general-release and whole-set acceptance remain outstanding.
Earlier sections retain historical checkpoint wording; their publication
ledgers record subsequent acceptance.

## Batch 048: local unreviewed draft

[Batch 048](n1-sources/batch-048-progress.json) bounds the next addition to
**寅**, frozen source row 256, on accepted published base `3b2f689`.
The [membership](n1-sources/batch-048-membership.json) fixes one character
after a fresh comparison of 寅 (12), 丑 (19) and 辰 (26) complete
lexical-family workloads. The frozen packets retain **12 lexical and 14
disjoint comparison families**, seven complete raw character records and
preparation-stage coordinator inspection of twenty actual existing articles.
This draft execution reread all 26 families, seven raw records, nine actual
existing articles, all eight qualified Japanese sections and the full SVG.
Full source
readings **イン / とら**, eleven strokes, grade 9 and canonical radical
**宀 (40)** are preserved.

The packet distinguishes the Tiger sign from the existing animal noun
`words/虎.md`, also とら, whose sourced N3 level and approved 酔っ払い
exclusion remain untouched. Standalone 寅's historical east-northeast sense
differs from 丑寅 (うしとら), northeast. Its first-lunar-month sense is
not Gregorian January; the historical hour has competing dictionary
mappings. The [qualified-source evidence](n1-sources/batch-048-dictionary-evidence.json)
records eight exact Japanese dictionary sections across seven raw pages.
Daijisen explicitly gives 甲寅 (こういん); the actual Nikkoku 甲寅
heading corroborates term 51 and きのえとら. イン is qualified calendar
recognition, omitted from practice by bounded usefulness choice,
not invalid, obsolete or name-only. Full イン / とら metadata remains.
One necessary standalone とら sign article and sole-kun practice are now
drafted; no vocabulary JLPT level is inferred.

Daijisen's ウ冠 (うかんむり) heading and the complete pinned eleven-path
SVG qualify the visible 宀 top radical. Runtime geometry is generated
with the unchanged converter and equals that pinned candidate. All three
bundled fonts cover 寅 but lack standalone 宀 and 氵 in the authored
text, including the changed 演 article. Both occur in accepted base
content; the whole comparison audit also flags 虍 and 黃. Carry their
system-fallback readability into fresh native/visual acceptance; cmap checks are not that
acceptance. Kanjipedia's additional つつしむ is recorded as
an external inventory difference, not silently added to frozen readings
or illustrated with an invented word. Its historical formation account
is not selected for teaching. Traditional 東北東 remains distinct from
丑寅's northeast; Daijisen's thirty-degree description must not become
an exact modern sixteen-point compass equivalence.

At the accepted base there was no declared word pair or standalone sign-support
article. The new `words/寅.md` gives two translated examples, a direct
虎 quiz guard and one reciprocal pair with the new kanji card. No
transitive 寅/酔っ払い guard is inferred; original 虎/酔っ払い and
猿/馬鹿 guards remain unchanged. Actual kanji choices 演 / 黄 / 申
mean perform/stage, yellow and humbly say; 申's additional Monkey sign
does not identify the Tiger. Full applicable character records, dictionary
families and actual displayed labels support the bounded quiz audit.
The substantive 寅-shaped mnemonic in the existing N3 演 article gains
only a component link; its performance teaching and metadata are untouched.
午's incidental branch sequence does not by itself require a backlink.
The historical
[preparation audit](n1-sources/batch-048-preparation-audit.json) stays byte-preserved;
the [qualified-source audit](n1-sources/batch-048-qualified-source-audit.json)
adds exact Japanese sections, pinned SVG/converter and candidate font receipts
to fresh source/re-extraction, baseline and unchanged runtime checks.
The [draft audit](n1-sources/batch-048-draft-audit.json) records the current
source/baseline/readings/links/geometry/font, validation and archive checks.
This is an unreviewed local teaching draft, not linguistic acceptance,
native/phone acceptance or publication. Next conduct the same 048's
two serial blind different-model-family reviews on its signed snapshot;
fresh Android/native and publication gates still follow. Do not start 049. Accepted 047
is not reopened. Published coverage
remains **74 additions; 1,154 still to deliver**, not complete N1 coverage.
Earlier sections below retain their historical draft-stage wording;
their batch publication ledgers identify subsequent acceptance.

## Batch 047: local unreviewed draft

[Batch 047](n1-sources/batch-047-progress.json) bounds the next addition to
**卯**, frozen source row 130, on accepted published base `ab874b6`.
The [membership](n1-sources/batch-047-membership.json) fixes one character
after a complexity comparison of 辰・卯・丑・寅, not source-order selection.
The complete frozen packets retain **22 lexical and 17 disjoint comparison
families**, seven raw character records and coordinator inspection of nineteen
actual existing articles. Full source readings **ボウ・モウ / う**, five
strokes, grade 9 and canonical radical **卩 (26)** are preserved.

The packet separates the Rabbit sign from the living animal noun
`words/兎.md` (うさぎ), restricted year readings and search-only spellings.
Standalone 卯 has a second-lunar-month sense; the whole word 卯月 (うづき)
names the fourth lunar month. Neither is simply a Gregorian month number.
The [qualified-source evidence](n1-sources/batch-047-dictionary-evidence.json)
records eight exact Japanese dictionary sections across seven raw pages.
Daijisen explicitly allocates ボウ in 己卯・丁卯; an actual 辛卯 (しんぼう)
heading corroborates calendar recognition. ボウ remains recognition-only by
bounded usefulness choice, not obsolete or name-only. モウ remains explicitly
raw-source-only without an independently established word; no invented example,
invalidity claim or historical reading-class assertion is authorized.
卵・柳・印 supply inspected shape/component comparisons, not etymology.

Exact standalone う headings support one necessary sign article and sole-kun
practice in the local draft. Full ボウ・モウ / う metadata remains.
Daijisen 節旁 and the raw 卩 record agree on ふしづくり; the entire pinned
five-path SVG confirms the right-side 卩. Runtime geometry is generated with
the unchanged converter and must exactly match the qualified external candidate.
This is not visual or native acceptance. No baseline declared word pair is
activated and no existing runtime article changes.
The [preparation audit](n1-sources/batch-047-preparation-audit.json)
checks exact source bytes and complete re-extractions, baseline invariants
and unchanged runtime hashes; its historical bytes are preserved by the
[qualified audit](n1-sources/batch-047-qualified-source-audit.json).
The draft adds only `kanji/卯.md`, `words/卯.md` and `strokes/卯.json`.
No vocabulary level is inferred from the N1 kanji. One required reciprocal
pair connects the new kanji and sign article. Actual 卵, 柳 and 印 cards
provide three wrong kanji labels after their full meanings were checked;
the generic mark/sign of 印 is not the Rabbit branch. Direct 卯/兎 and
卯/東 word guards protect associated-animal and historical-east overlap
without asserting synonymy or transitive exclusions. Existing exclusions,
including 虎/酔っ払い and 猿/馬鹿, remain unchanged.

The [draft audit](n1-sources/batch-047-draft-audit.json) and
[stroke/font audit](n1-sources/batch-047-stroke-audit.json) record source,
baseline, exact membership, reading/link, manifest, budget and font checks.
Fresh complete frozen-family, selected Japanese-section and actual comparison
reads are distinguished from inherited historical receipts. Of 23 authored Han
characters, 21 occur in all three bundled fonts; 卩 and the source-link label's
旁 require fallback, with 旁 new to the exact base. Those glyphs require explicit
supported-native/visual disposition before publication, not a font substitution
or an inferred acceptance. Font cmap presence is not native readability.
This is an unpublished, independently unreviewed
draft; two serial blind different-model-family reviews, reconciliation,
fresh Android and applicable native/visual/integration/publication gates remain.
Do not begin 048. Published coverage remains
**73 additions; 1,155 still to deliver**, not complete N1 coverage.

## Batch 046: local unreviewed draft

[Batch 046](n1-sources/batch-046-progress.json) bounds the next addition to
**酉**, frozen source row 1105, on accepted published base `d76f2dd`.
Its [membership](n1-sources/batch-046-membership.json) and complete frozen
packets retain **16 lexical and 17 disjoint comparison families**, seven
raw character records and coordinator inspection of sixteen actual existing
articles. Full source readings are on **ユウ** and kun **とり**; seven
strokes, grade 9 and canonical radical **酉 (164)** are preserved.

The source packet distinguishes the Rooster sign from the living bird 鳥
and domestic chicken 鶏, and retains their food senses for later quiz review.
The [dictionary evidence](n1-sources/batch-046-dictionary-evidence.json)
records eight exact Japanese dictionary sections across seven raw pages.
Standalone **酉 とり** is verified; the character heading explicitly allocates
**ユウ** in **辛酉 しんゆう**, also read **かのととり**.
One necessary `words/酉.md` sign article and sole kun practice are drafted,
not independently reviewed. ユウ remains corroborated recognition, not source-only,
obsolete or name-only. The historical hour has multiple dictionary
mappings; its west and lunar-eighth-month senses do not make 酉 a replacement
for ordinary 西 or Gregorian August. Raw KANJIDIC2 radical-name
**ひよりのとり** differs from the verified Japanese heading **ひよみのとり**;
preserve the raw string rather than silently correcting it or teaching it as
established. **とりへん** is verified as a positional component name.
The alcohol sense of the whole expression 日読みの酉 does not make the
standalone sign noun an ordinary word for alcohol.
Pinned KanjiVG geometry verifies seven paths; the runtime strokes are generated
with the unchanged converter and exactly match the qualified external candidate.
Six-path 西 supplies a modern-shape comparison. 酉's extra interior
horizontal is not proof of historical derivation from 西.

The [draft audit](n1-sources/batch-046-draft-audit.json) and
[stroke/font audit](n1-sources/batch-046-stroke-audit.json) cover the three
runtime additions, fresh manifest, exact source membership, all baseline
metadata/strokes and authored-Han font coverage. The preparation and
qualified-source receipts remain byte-preserved historical records.
One reciprocal pair, 酉 / `words/酉.md`, is required; no baseline pair is
activated and no existing runtime article changes. Complete actual 配, 曲
and 画 cards supply three wrong kanji labels. Direct 酉/鳥 and 酉/鶏 word
guards conservatively protect the sign/associated-animal labels; 酉/西
protects the historical west sense. These are direct pairs, not transitive
synonym claims. Existing exclusions and both original 虎/酔っ払い and
猿/馬鹿 safeguards are unchanged.

Two serial blind different-family initial reviews, evidence-based reconciliation,
fresh non-skipped Android, applicable native/visual checks and all combined-main
publication gates remain pending. Font cmap presence is not native readability
or physical-phone acceptance. Do not push this unreviewed draft or begin 047.
Published coverage remains **72 additions; 1,156 still to deliver**.

## Batch 045: local unreviewed draft

[Batch 045](n1-sources/batch-045-progress.json) bounds the next addition to
**巳**, frozen source row 300, on accepted published base `a4f16c4`.
Its [membership](n1-sources/batch-045-membership.json) and complete frozen
packets retain **16 lexical and 16 disjoint comparison families**, six raw
character records and inspection of nine actual existing articles.
Full source readings are on **シ** and kun **み**; three strokes, grade 9
and canonical radical **己 (49)** are preserved. 己 and 已 remain separate
comparison characters, not additional batch members or replacement IDs.

The [dictionary evidence](n1-sources/batch-045-dictionary-evidence.json)
records **nine exact dictionary entries and one attributed editorial section
across eight raw pages**, not ten independent dictionaries or full-page reads.
Daijisen and Kanjipedia verify standalone **巳 み**, and explicitly allocate
**シ** in **上巳 じょうし**; Daijisen also verifies its alternative じょうみ.
The standalone JMdict family includes both み and し: シ is genuinely
corroborated recognition, not source-only, obsolete or name-only.
One necessary `words/巳.md` sign article and sole kun practice are now drafted,
not independently reviewed; no festival article is needed merely to offer another key.
The calendar families distinguish the Snake sign,
the living animal 蛇, the twelve-sign set and the sixty-term cycle.
Year expressions retain whole-word alternatives and spelling restrictions;
search-only へび年/ヘビ年 are not ordinary example spellings.
The actual Daijisen み entry permits approximately 10 a.m., an interval
around that time, or 10 a.m.–noon: no universal 9–11 a.m. conversion.
Lunar month four is not simply Gregorian April. 巳の日's frozen archaic
label is recorded, not generalized
to every contemporary cultural use. 辰巳's southeast sense is not
standalone 巳's historical south-southeast sense.

The complete pinned target SVG has three paths, inside a variant 己
radical group. The runtime stroke file is generated with the unchanged
converter and matches the qualified external candidate exactly.
Separate pinned 己/已 SVGs and the attributed look-alike editorial
support a modern third-stroke **upper-start** distinction, not different
bottom finishing endpoints or an all-font/native acceptance claim.
Kanjipedia's radical-image filename `48.png` is an asset name, not authority
to replace frozen canonical **己 (49)**. Prefer a labelled modern-shape
mnemonic and `structure-unclassified` rather than claim a settled origin.

The [qualified-source audit](n1-sources/batch-045-qualified-source-audit.json)
records the earlier exact inputs, complete re-extraction, baseline safeguards
and unchanged runtime hashes; the historical
[preparation audit](n1-sources/batch-045-preparation-audit.json) is byte-preserved.
The [draft audit](n1-sources/batch-045-draft-audit.json) and
[stroke/font audit](n1-sources/batch-045-stroke-audit.json) check the current
three runtime additions and fresh manifest. One reciprocal pair,
巳 / `words/巳.md`, is required; no baseline word pair is activated and
no existing teaching passage changes. Actual existing 包, 巻 and 記
provide three semantically wrong kanji choices. The direct 巳/蛇 word
guard conservatively protects the displayed Snake-sign/animal labels;
it is not a claim that the Japanese nouns are interchangeable.
Both original 虎/酔っ払い and 猿/馬鹿 safeguards remain unchanged.

The draft retains full シ/み metadata, selects only み, and supplies
qualified historical hour/direction/month recognition rather than ordinary
scheduling examples. Native 巳/己/已 and radical/font readability remain
unverified; cmap checks and pre-existing occurrences are not native evidence.
Two serial blind different-model-family initial reviews, evidence-based
reconciliation, fresh non-skipped Android, applicable native/visual checks
and all combined-main/publication gates remain pending. Do not push this
unreviewed draft, reopen accepted 044 or begin 046.
Published coverage remains **71 additions; 1,157 still to deliver**.

## Batch 044: local unreviewed draft

[Batch 044](n1-sources/batch-044-progress.json) bounds the next addition to
**亥**, frozen source row 17. Its [membership](n1-sources/batch-044-membership.json)
and complete source packets retain **17 lexical and 19 disjoint comparison
families**, seven raw character records and inspection of nine actual existing
articles. Full source readings remain on **ガイ, カイ** and kun **い**, in that
order; six strokes, radical 亠 (8) and grade 9 are preserved.
The [dictionary evidence](n1-sources/batch-044-dictionary-evidence.json) now
records five exact Japanese entry sections across four raw pages, not five
independent dictionaries or full-page inspections. One necessary **亥 い**
sign-noun article and sole kun practice are now drafted, not independently
reviewed. ガイ is
independently allocated in 辛亥 しんがい and 癸亥 きがい but remains recognition-only;
カイ is retained as frozen-KANJIDIC2-only and unselected, without an invented
example or a claim that its omission elsewhere invalidates it.

The draft compares the sign with accepted 猪 and 豚 without substituting a
sign noun for a live-animal noun. It distinguishes the twelve-sign cycle from
the sixty-term sense of 干支; it does not extend the twelve-sign えと sense to
every reading of that word.
Historical hour, direction and lunar-month senses retain their local register
labels. The packet supplies alternative historical hour intervals, not a
universal modern-clock conversion. Daijisen's actual い entry permits both a
two-hour interval around 10 p.m. and one following 10 p.m.; use a qualified
historical explanation, not a universal 9–11 p.m. rule. Its historical kana
ゐ is not a new modern reading, and lunar month ten is not simply October.
The pinned SVG has six paths, including the top 亠 group. Runtime geometry
generated by the unchanged converter must match the qualified non-runtime
candidate exactly. The [stroke audit](n1-sources/batch-044-stroke-audit.json)
records conversion and whole authored/comparison Han font-cmap checks, not
native tracing or visual acceptance.
No カイ compound occurs in these 17 lexical
families; that is not proof of global lexical absence or permission to erase
the sourced reading. The [preparation audit](n1-sources/batch-044-preparation-audit.json)
checks exact frozen inputs, complete re-extraction, baseline safeguards and
unchanged runtime hashes. It is not independent linguistic or native acceptance.
The [qualified-source audit](n1-sources/batch-044-qualified-source-audit.json)
adds exact entry/range/hash and geometry checks without replacing that
historical preparation receipt. The draft maps exactly one reciprocal
亥 / words/亥.md pair, with no activated baseline pair or reused passage.
The three inspected kanji choices are 刻, 交 and 亡; animal and calendar
labels are not made synonymous merely by their topics. The sign-specific
word label has no established ordinary synonymous current choice, so no
new direct exclusion is added. Independent review must still check this
decision against actual meanings and fallback choices.
The [draft audit](n1-sources/batch-044-draft-audit.json) records mechanical
checks; two-family review and acceptance/publication gates remain pending.
Published coverage remains **70 additions; 1,158 still to deliver**.

## Batch 043: local unreviewed draft

[Batch 043](n1-sources/batch-043-progress.json) bounds the next addition to
**麟**, frozen source row 1226, with one necessary **麒麟 きりん** word
article and 24-stroke geometry from the existing converter. The coordinator
inspected **50 complete frozen JMdict families**: 13 lexical, 12 initial
comparison and 25 additional disjoint comparison families, plus six raw
character records, 18 actual word articles and three kanji distractor
articles. The [membership](n1-sources/batch-043-membership.json) and historical
[preparation audit](n1-sources/batch-043-preparation-audit.json) remain intact.
This is author inspection, not independent review or publication.

The frozen full metadata remains **リン**, with no kun-reading. Radical 鹿 (198),
grade 9 and both source stroke-count annotations, **24 then 23**, are retained.
The [dictionary evidence](n1-sources/batch-043-dictionary-evidence.json)
records seven exact Japanese source sections and the pinned SVG. Its
verified blob has 24 paths, matching the primary count. Kanjipedia separately
labels a 23-stroke old form; this does not identify the exact glyph intended
by KANJIDIC2's unlabelled alternate annotation. The converted geometry
matches the pinned 24-path SVG; alternate evidence is not silently discarded.
Kanjipedia attributes a 鹿 plus phonetic 粦 analysis to Shinjigen; adopting
that analysis is optional, not permission to invent component history.

麒麟 きりん is the sole support article, with only **リン** offered for
practice and its own linked reading-table row. Its giraffe sense is usually
kana; the separate qilin sense
does not carry that flag. The archaic extraordinary-horse sense is restricted
to alternate 騏驎 in the frozen entry. 麒麟児 names a child prodigy;
botanical names, astronomical usage and the proverb have their own
restrictions, not a general rule that every compound means giraffe or genius.
Exact Japanese headings now corroborate キ plus リン allocation and both
animal identities. Daijisen additionally recognizes a gifted-person sense
of bare 麒麟, broader than the young-person 麒麟児 compound; retain that
source distinction when inspecting quiz choices. The word has no inferred
vocabulary level and does not invent a casual gifted-person example.
Usual-kana spelling applies to the giraffe sense, not a claim that the
pronunciation is rare. Kanjipedia's additional kun きりん differs from the
frozen empty kun list: document it without silently adding a practice key.

No baseline 麟 pair was activated. The sole new support pair is reciprocal;
no out-of-batch 麒 card was added. Eleven direct word-choice guards cover
four broad animal/creature labels, six person/individual labels and 鴻鵠's
great-person sense. 人物's ordinary talented-person secondary sense was
inspected, not dismissed because its title differs. Abstract 才能/能 and
adjectival 偉大 are not person nouns; 鹿 and 鳳凰 are distinct identities.
These guards are direct pairs, not transitive synonym cliques, and all
existing comparison articles remain unchanged. The actual kanji distractors
鹿/米/舞 have distinct meanings and already have three choices of their own.

The [draft audit](n1-sources/batch-043-draft-audit.json) records source,
baseline, exact tiger/monkey safeguards, metadata/readings, links, geometry,
whole authored/comparison Han and font coverage, validator/manifest,
Python/vocabulary and unchanged archive-budget checks. It is not linguistic
certification. **23 of 28 authored Han** are present in every bundled font.
New **粦・騏・驎・麒** and inherited **凰** require actual supported-native
fallback/readability and visual evidence before publication; inherited
comparison-only **广** also remains applicable. Cmap absence is neither a
demonstrated tofu failure nor a fallback pass. The initial reused zero-new-glyph
audit assertion exposed these four additions; they remain explicit pending
gates, not removed teaching or a silent font-acceptance claim.
Resume this same 043 at the signed unreviewed snapshot for
serial blind two-family reviews; fresh applicable Android/native/visual,
combined-main and publication checks still belong to later checkpoints.
No reviewer or Android/native process ran during drafting; nothing was pushed.
Accepted [batch 042](n1-sources/batch-042-publication.json) remains published
at terminal `be775040`: **69 additions delivered; 1,159 remain**.
Physical-phone/general-release qualifications remain outstanding; this local
source checkpoint does not change delivery or acceptance.

## Batch 042: historical textual-stage checkpoint

The bounded 雛 draft adds one kanji card, one necessary word article and
18-stroke geometry converted from the pinned SVG. It preserves all five
full readings and offers only **ひな・ひよこ**, with a separate linked
reading-table row and example for each. スウ is technical recognition in
post-hatching 育雛; ス and ジュ retain explicit source-only qualifications.
The word article keeps bird/doll/novice senses and usual-kana flags local to
their readings rather than presenting unrestricted substitution.

The coordinator inspected another **24 complete disjoint frozen families**
and the actual additional comparison cards: **67 families total**, not
67 supporting words. One support mapping, one reciprocal pair and 14 direct
word-choice safeguards are recorded in the
[draft ledger](n1-sources/batch-042-progress.json). Baseline articles, easier
levels and the tiger/monkey safeguards remain unchanged. Mechanical draft
checks cover all 34 authored Han characters; 33 are in every bundled font,
while the inherited radical glyph 隹 still needs applicable native/fallback
confirmation. They do not establish Android/native or physical-phone acceptance.

Two blind, different-family initial reviewers assessed the same signed
`79091e7` teaching snapshot. Both found no actionable teaching defect; their
[reconciliation](n1-reviews/batch-042-reconciliation.json) retains three optional
groups, complete original reports and source-based qualifications. Teaching
is unchanged, so no changed-passage confirmation was necessary. Exact execution
records verify all 41 assigned resources returned, including all 67 families,
24 comparison cards/articles and seven supplied Japanese dictionary sections.
The processes exited serially, with Claude's report archived before GPT started.
Claude's first two teaching reads overlapped once; the recorded 55/54 calls
and 1/0 internal overlaps do not establish strict tool serialization.
Supplied-source inspection is not independent upstream retrieval or proof
of comprehension. The original report's compressed usually-kana summary is
qualified against the actual entries: only the bird sense for ひな, both
bird and novice senses for ひよこ. The teaching already states this correctly.
Two failed launcher starts are preserved separately from successful reviews.

Fresh non-skipped Android, applicable native/article/visual acceptance and
combined-main publication gates remain pending. This is local textual
closure, not publication; public delivery remains **68 additions, 1,160 remaining**.

## Batch 042: historical source-preparation checkpoint

[Batch 042](n1-sources/batch-042-progress.json) freezes **雛**, source row
1168, for one evidence-bounded addition. All **43 complete frozen JMdict
families** were coordinator-inspected: 36 lexical families across all spelling
positions and seven disjoint comparisons. Five raw character records and six
existing bird/doll/child articles were inspected. The
[membership](n1-sources/batch-042-membership.json) and
[preparation audit](n1-sources/batch-042-preparation-audit.json) keep this
source-only work separate from teaching acceptance.

Full readings remain **スウ・ス・ジュ; ひな・ひよこ**, with 18 strokes,
radical 隹 (172) and grade 9. The exact ひな family has bird and festival-doll
senses; the separate ひよこ family has bird and novice senses. Shared 雛
spelling does not authorize unrestricted sense transfer. Bird-sense usual-kana
notation does not make the doll sense usually kana; the search-only ひよっ子
form is not ordinary spelling evidence. Small birds are not necessarily young
birds, and domestic chicken is not the entire chick category.

育雛 いくすう and 鳳雛 ほうすう are possible スウ anchors, not accepted
practice yet. Exact Japanese headings, allocation, register and useful examples
remain pending, especially the ambiguous equipment gloss in 育雛器. No lexical
ス or ジュ anchor was established in this packet; preserve the readings without
calling them invalid or name-only. Festival voicing, botanical names, technical
terms and promising-person idioms retain their own boundaries. No mandatory
extra support articles or historical/phonetic explanation has been adopted.

No declared baseline 雛 pair or existing 雛 word article was found. Runtime
cards, strokes and manifest remain unchanged. All source/baseline/runtime
mechanical checks and the extraction tests are recorded separately; they do
not establish linguistic correctness or native rendering acceptance.
Resume the same 042 with exact dictionary qualification before drafting.

Accepted [batch 041](n1-sources/batch-041-publication.json) is published at
terminal `035d6b0`: **68 additions delivered; 1,160 remain**. This new source
checkpoint does not increase delivery or claim physical-phone/general-release
acceptance. The older 041 narrative below preserves its textual-stage snapshot.

## Batch 041: historical textual-stage checkpoint

The bounded [draft ledger](n1-sources/batch-041-progress.json) now records
one 隼 card and one necessary はやぶさ word article, with ten strokes generated
from the pinned KanjiVG revision. All three readings remain in source order;
practice selects only はやぶさ. シュン has an archaic-compound recognition row;
ジュン is qualified character-source information without a selected lexical
anchor, not an invalid or name-only reading.

The coordinator inspected **25 complete frozen families**, including seven
additional broad-category and secondary-person comparisons. One reciprocal
pair and five direct word-quiz safeguards are recorded. Existing comparison
articles, their easier levels/readings and both accepted tiger/monkey guards
remain unchanged. The shape mnemonic is not etymology; the bird-name
explanation does not impose exclusive hawk/falcon taxonomy.

Both blind initial model-family reviews found no actionable defect in the
same frozen teaching snapshot, `75b4ae8`. The
[reconciliation](n1-reviews/batch-041-reconciliation.json) preserves both
complete reports, four nonblocking optional groups and actual process limits.
The two reviewer processes ran serially; Claude's one overlapping pair of
bounded XML reads is disclosed, not reported as strict tool serialization.
Both assigned scopes returned completely. Source access was supplied frozen
evidence, not independent upstream retrieval. Teaching remains unchanged.

This is **local textual closure**, not another published addition.
Fresh applicable Android/native/visual and combined-main/publication gates
remain pending. Published progress remains
67/1,228 additions, with 1,161 remaining. Physical-phone/general-release
acceptance remains explicitly outstanding.

### Preserved source qualification

The following source-stage observations preserve executions 182/183.
Their pending proposals describe those earlier snapshots, not the current draft.

[Batch 041](n1-sources/batch-041-progress.json) freezes **隼**, source row
1164, as one evidence-bounded addition. The coordinator inspected all
**18 complete JMdict families**: seven containing 隼 in any spelling position
and eleven disjoint exact comparison families. Seven complete raw KANJIDIC2
character records and nine existing comparison articles were also inspected.
The [membership](n1-sources/batch-041-membership.json) and
[preparation audit](n1-sources/batch-041-preparation-audit.json) separate
source inspection from teaching acceptance. 鷲, 鳶 and 鷺 were tentative
navigation candidates absent from the frozen named set, not added scope.

All source readings remain ordered: **シュン, ジュン; はやぶさ**.
The ordinary native falcon noun has usual-kana notation; grade-9/name-use
metadata does not make it name-only. A single はやぶさ support article is a
candidate, not yet authored. 鷹隼 ようしゅん is explicitly archaic in JMdict;
it must not become a "common words" anchor merely to force on-reading practice.
No ジュン word anchor was established in the inspected lexical families.
At the preparation checkpoint, exact Japanese character/word headings,
allocation, qualified lookup-only wording and final quiz subsets were pending.

Execution 183's [dictionary evidence](n1-sources/batch-041-dictionary-evidence.json)
now qualifies those reading proposals from five exact named Japanese source
sections. Daijisen and Kanjipedia independently list both on-readings and
はやぶさ. Daijisen marks ジュン as a conventional reading classification,
not name-only or measured commonness. The exact 鷹隼 ようしゅん entry in
Nihon Kokugo Daijiten supplies the hawk-and-falcon noun and historical evidence;
the archaic flag remains specifically JMdict's. Keep シュン as recognition-only
and ジュン as qualified character-dictionary information, each in its own row.
The proposed quiz lists are **empty on / はやぶさ kun**, not metadata deletion.
Only one necessary native noun article is proposed; no archaic compound article
is needed merely to populate practice.

The native noun sources distinguish a particular falcon from broader collective
use. Neither every occurrence's exact species nor an exclusive contrast with
鷹 is established. Actual 鷹 and 鳥 word labels support two proposed direct
guards; additional broad-category and secondary-person labels still need their
own full-family/quiz inspection at draft time. Kanjipedia's source-specific
origin analysis and alternative 鶻 spelling are recorded, not required
learner material or an excuse to expand the font/etymology scope.
The original lookup failures and misleading simplified Weblio extraction remain
explicit; successful raw headings, not URL success alone, support qualification.

Accepted 鷹 already teaches **hawk; falcon**. Do not manufacture an exclusive
hawk-versus-falcon distinction or use that label as a wrong falcon answer.
鳥 is the broader category. Any new support needs direct applicable quiz
guards, not transitive assumptions. 隹 is the canonical radical; comparisons
with 集's 木 base, 十 and 準 do not establish a historical or phonetic origin.
The complete packets also distinguish historical 隼人 and plant-name 隼人瓜
from per-character reading allocation, and kana-only spacecraft はやぶさ
from the native bird noun. Exact 速 そく is a gear suffix here, not source
evidence for 速い はやい or a はやぶさ etymology.

No declared baseline 隼 pair was found. At the source-only checkpoint, runtime
cards, strokes and manifest were unchanged; SVG conversion, independent teaching
review and fresh native acceptance had not started. Source inputs, exact packets, all original
metadata/strokes (with the two previously reviewed word exclusions) and every
current runtime hash are audited separately. Source-only extraction tests do
not certify linguistic correctness.

Accepted [batch 040](n1-sources/batch-040-publication.json) is published at
terminal `a93d39d`: **67 additions delivered; 1,161 remain**. The older batch
narratives below preserve their earlier local checkpoints. The current local
draft does not increase the delivered count or claim phone/general-release
acceptance. Continue the same 041 with serial blind independent review of the
signed draft; no batch 042 or second runner.

## Batch 040: peng textual review closed, acceptance pending

[Batch 040](n1-sources/batch-040-progress.json) freezes **鵬**, source row
1220, for a bounded mythical-bird and source-gloss check. All **25 distinct
complete JMdict families** were coordinator-inspected: nine lexical families
and sixteen disjoint comparison families. This initial source preparation was
not independent content review or publication. Execution 175 adds the
bounded local draft [鵬](../kanji/鵬.md) and one necessary
[鵬 (ほう)](../words/鵬.md) support article, without a vocabulary-level claim.
Both source readings remain ordered; practice selects only ホウ. The
おおとり row and word explanation retain its documented lexical alternate.
Direct broad-category quiz guards are recorded individually; comparison
articles remain unchanged. Draft validation and pinned stroke/font evidence
are recorded separately from two-family review, pending fresh Android,
applicable native/visual and combined-main publication acceptance.
Four supplemental complete dictionary families cover 動物, 生き物 and the
distinct せいぶつ／なまもの identities spelled 生物, for 29 families in all.

The frozen KANJIDIC2 gloss is "phoenix"; the applicable JMdict families
distinguish the **peng**, a giant mythical bird, from 鳳凰's fenghuang.
The raw gloss remains intact. The subsequent
[qualified-source record](n1-sources/batch-040-dictionary-evidence.json)
preserves seven exact Japanese dictionary sections and their inspection
ranges/hashes. Daijisen distinguishes the 鵬 of *Zhuangzi* from 鳳 referring
to 鳳凰; Kanjipedia independently documents 鵬 as an imaginary giant bird,
with **ホウ** and lexical **おおとり**. Full metadata remain in source order.
The shared おおとり family does not permit unrestricted bird-spelling
substitution or the performer spelling 大トリ.

Only **鵬 (ほう)** is drafted as necessary support and selected on-reading
material. おおとり is a documented lexical alternate, retained for recognition
rather than a second question; it is not name-only or invalid. The word-level
ぼう variant does not change the frozen sole on-reading. 鵬翼 and 鵬程 are
verified alternative literary anchors, not mandatory additions or ordinary
aviation/travel vocabulary. A historical literary 鵬程 example supports that
use, not invented casual collocations. Both independent initial reviewers
accepted this bounded teaching; no vocabulary-level assignment is inferred.

No declared baseline 鵬 pair was found. Existing bird and wing comparisons
were inspected unchanged; 翼's article teaches つばさ, not 鵬翼 ほうよく.
The pinned nineteen-stroke SVG has been converted with the existing generator;
the [draft audit](n1-sources/batch-040-draft-audit.json) and
[stroke/font audit](n1-sources/batch-040-stroke-audit.json) record exact checks.
The [textual reconciliation](n1-reviews/batch-040-reconciliation.json)
preserves two blind different-family initial reviews on signed `baa525f`,
with no actionable defect and four nonblocking optional groups. Both complete
reports and actual model/process/read evidence remain intact: 39/44 tool
calls, zero internal overlaps and zero XML-range violations. All assigned
teaching, 29 complete families, raw metadata, comparisons, guidance and seven
supplied Japanese sections returned. GPT's missing auxiliary source-file
lookup and irrelevant simplified web extractions remain explicit limits;
the coordinator separately reverified exact frozen membership and hashes.
The sourced phonetic explanation is valid optional enrichment, not a reason
to call the labelled mnemonic incorrect. Teaching is unchanged; no follow-up
review was needed. Fresh Android and applicable native/visual/combined-main
publication gates remain pending.
The historical [preparation audit](n1-sources/batch-040-preparation-audit.json)
checks frozen inputs, full-family membership and exact baseline/runtime
preservation, not linguistic certification.

Accepted [batch 039](n1-sources/batch-039-publication.json) remains published
at terminal `3c1735f`: **66 additions delivered; 1,162 remain**. This
local textually review-closed draft is not added to that delivered count and makes no new
Android/native/phone claim. Compatible Android `f9b59a2` or later remains
required; physical-phone/general-release acceptance is explicitly outstanding.

## Batch 039: many-reading goose unreviewed local draft

Batch 039 now drafts **鴻**, source row 1219, with two necessary support
articles, without independent acceptance or publication. Its [membership](n1-sources/batch-039-membership.json) selects one
grade-9, five-reading character after comparing the frozen 鴻 and 鵬 records;
this is not alphabetical selection. Full コウ・ゴウ and
おおとり・ひしくい・おおがり order is preserved.

The [source ledger](n1-sources/batch-039-progress.json) records all 17 complete
lexical families containing 鴻 at any written position and 20 disjoint
comparison families, fully coordinator-inspected. It distinguishes the
usually-kana ひしくい species noun, shared おおとり spellings, figurative
鴻鵠/鴻毛 candidates, poetic/historical compounds and the ホンモン product
name. Frozen taxonomy and proverb translations are evidence to qualify,
not independently certified teaching. The original frozen packet did not
establish ゴウ or おおがり anchors; absence there was not invalidity.

The [exact Japanese evidence](n1-sources/batch-039-dictionary-evidence.json)
now qualifies all five readings without changing metadata. Actual Daijisen
**大雁／鴻（おおがり）** verifies an alternate name for ヒシクイ and, separately,
ガチョウ; this reading is lexical recognition, not merely source-only.
Kanjipedia and Daijisen support コウ in **鴻鵠（こうこく）**, large birds
figuratively representing great persons, with an attested proverb context.
The authored support is one native **鴻（ひしくい）** article and one
**鴻鵠** article, not a required additional 鴻毛 article. Practice selects
コウ・ひしくい; both have their own linked reading rows.
おおとり and おおがり remain documented but unselected.
ゴウ is narrowly character-source-only in this bounded inspection, not
invalid, universally absent or name-only.

Usually-kana spelling does not make ひしくい a rare pronunciation. Current
scientific taxonomy remains unverified and excluded from proposed teaching.
The shared おおとり spelling family does not license unrestricted substitution
of 鴻 for 鳳凰, and the frozen proverb's phoenix gloss is not established
component taxonomy. The exact Japanese proverb uses large birds as its
metaphor. No everyday-frequency or vocabulary-level claim follows.

Eleven named external entry sections and both complete frozen packets
were freshly coordinator-inspected for this qualification; whole downloaded
HTML pages and independent reviewer retrieval are not claimed. Actual
support/comparison quiz labels and secondary senses are now inspected against
the actual articles, with ten additional disjoint complete families (47 total).
Two reciprocal pairs are accounted for, with no declared baseline 鴻 pairs.
Direct generic-bird/animal/living-thing guards, the shared large-bird new-word
pair and the magnanimous secondary-sense 鴻鵠/鷹揚 guard are recorded without
changing existing cards or making exclusions transitive.

The [draft audit](n1-sources/batch-039-draft-audit.json) and
[stroke/font audit](n1-sources/batch-039-stroke-audit.json) record source
identity, baseline preservation, exact pinned 17-stroke reconversion, whole
authored Han/font inspection and local checks: 28 of 29 authored Han are in
all three bundled fonts; only inherited 凰 is missing, with no new fallback
glyph. This is not fresh native acceptance. The labelled modern-shape
mnemonic is not etymology; vocabulary levels and current Latin taxonomy are
not inferred. The native examples use ordinary kana spelling; 鴻鵠 uses the
attested 鴻鵠の志 phrase rather than an invented casual collocation.
Fresh independent reviews, any new fallback's supported native disposition,
Android and combined-tree/public-archive gates remain pending. The original
source-only audits remain historical, not current no-draft assertions.
Published coverage remains **65 additions;
1,163 still to deliver**, with compatible Android and outstanding
physical-phone/general-release qualifications unchanged.

## Batch 038: mythical-bird published with bounded native acceptance

Batch 038 now has one **鳳** card and one necessary **鳳凰（ほうおう）**
support article, without an inferred vocabulary level. Full ホウ・フウ order
and the empty kun list remain unchanged; only ホウ is selected with its own
linked example. Traditional male/female pairing, lexical おおとり and the
Chinese-versus-Western phoenix distinction are qualified in the teaching.
One reciprocal pair and a conservative direct 鳳凰/鳥 quiz-label guard are
recorded; no baseline article is changed and no 凰 kanji card is added.

The three kanji distractors are 風, 鶴 and 鷹, with their actual titles and
complete articles inspected. Six existing word articles support comparison
and the original picture/cloth-pattern examples. The full pinned 82-line
SVG converts to 14 strokes with the existing generator, with exact
reconversion recorded in the [stroke/font audit](n1-sources/batch-038-stroke-audit.json).
All 14 Han in the two authored files and all 79 across the ten unchanged
comparison articles were checked against the three pinned bundled fonts.
**凰 is newly introduced and absent from all three cmaps:** actual bounded
native fallback and original-reviewer visual acceptance now pass in the
[native record](n1-reviews/batch-038-native-acceptance.json). The character
is readable and distinct from 皇, 鳳 and 風 under four configured production
families, but uses the same unidentified Gothic-like system fallback raster,
not four bundled font designs. Cmap absence alone is not a glyph failure.

The [mechanical draft audit](n1-sources/batch-038-draft-audit.json) checks
exact source membership, baseline preservation, mappings, readings, runtime
changes and budgets. It does not establish linguistic closure.
Two blind initial reviews, **Claude Opus 5.5** and **GPT-6.1 Sol**, reviewed
the same unchanged signed teaching snapshot `e18a46a`. Their
[reconciliation](n1-reviews/batch-038-reconciliation.json) establishes no
actionable textual defect; four optional expansion groups remain nonblocking.
Both complete original reports and actual model/read/process receipts are
preserved. The first process exited and its report was archived before the
second launch. Claude's one internal two-tool overlap is recorded, not
misrepresented as serial tool compliance; GPT had none. Both used supplied
dictionary evidence, not independently retrieved upstream sources.

The [review audit](n1-sources/batch-038-review-audit.json) verifies returned
ranges for both complete teaching files, all 45 distinct dictionary families,
seven raw character records, ten comparison articles, guidance and six supplied
Japanese entry ranges. The seven-family core overlaps the lexical packet and
was not reread or counted separately by either reviewer. Fresh 361 Python
tests, content/vocabulary checks, unchanged manifest, source/baseline/link/
reading/stroke/font audit and original budgets pass. No teaching correction
or unnecessary textual follow-up was made.

Two native terminal cases pass with no skips: one full production import
offline, reciprocal/system-back navigation and 16 native glyph probes.
The exact complete archive imports once with 1,050 kanji, 5,007 words,
70 N1-labelled cards, zero problems and accepted-reading parser epoch 1.
Eight original-Claude visual returns support bounded readability; their
900×2000 bytes are separately archived from the 1080×2400 sources.
Offscreen article/table contents, including horizontal clipping, are not
certified.

Fresh named Android tests pass 3+1 with no failures, errors or skips.
The [combined-tree acceptance audit](n1-sources/batch-038-acceptance-audit.json)
rechecks their exact XML/log/root/timestamp/hash evidence against unchanged
runtime, without rerunning resolved native/Android gates. Fresh 361 Python
tests, content checks, pilot vocabulary coverage (2,122/2,431), manifest,
source/baseline/link/reading/stroke/font audit and original budgets pass after
latest-main integration. The normally signed accepted commit `de06fc0c`
is owner-published with exact green CI and all **8,241** runtime hashes
verified in its immutable public ZIP. Original archive budgets, safe paths
and per-file limits pass; contributor-only evidence remains excluded.
The [publication record](n1-sources/batch-038-publication.json) preserves
these receipts. Terminal evidence publication is checked separately before
the coordinator yields; no batch 039 is started here.
Published coverage is now **65 additions; 1,163 to deliver**.
Compatible Android `f9b59a2` or later is required; physical-phone/
general-release acceptance remains explicitly outstanding.

### Preserved qualified-source preparation

The [frozen batch 038](n1-sources/batch-038-membership.json) selects **鳳**,
source row 1218, with grade-9/name-use classification, 14 source strokes and
ordered ホウ・フウ readings; its frozen kun list is empty.
The [source ledger](n1-sources/batch-038-progress.json) records complete
coordinator inspection of 34 lexical and 11 disjoint comparison JMdict
families. The seven-family core overlaps lexical evidence.

At the preceding source checkpoint, one necessary 鳳凰（ほうおう）support
article was proposed, not authored.
Six [exact dictionary entry/range/hash receipts](n1-sources/batch-038-dictionary-evidence.json)
now support ホウ allocation in that compound and the qualified traditional
male 鳳 / female 凰 explanation. This does not require every modern motif
to depict two separate birds or assign a fixed sex to a fictional character.
Use **Chinese phoenix / fenghuang** without importing the Egyptian/Western
phoenix's rebirth-from-ashes account; contextual or fantasy overlap is not
categorically ruled out. The exact Daijisen compound also records a crest
depicting the bird, supporting a scoped decorative-motif explanation.
JMdict recognizes lexical 鳳（おおとり）, although KANJIDIC2 places おおとり
under nanori rather than kun; do not silently change metadata classification.
Daijisen and Kanjipedia call it kun; this is not evidence that it is name-only.
The separate 大取（り）/大トリ last-performer entry does not make 鳳 its
ordinary spelling. No confidently allocated フウ example was established in
the bounded packet or inspected Japanese sections, not proof that it is
invalid or absent elsewhere. Kanjipedia lists ホウ・ブウ; its origin
paragraph's 凡（ハン→フウ） concerns the component, not an allocated 鳳
reading example. Preserve frozen ホウ・フウ and the empty kun list, with
only ホウ proposed for practice; do not manufacture a フウ anchor.
The search-only 鳳蓮草
spinach spelling and irregular species spellings are not teaching anchors.
凰 is not an addition in the frozen named set.

The complete core seven and comparison eleven families were freshly read;
the full 34-family lexical inspection is inherited from execution 157,
not claimed as a fresh whole reread. Distinct membership remains 45.
Original partial, unrelated and failed lookups are retained explicitly;
downloaded full pages are not claimed as fully inspected. Actual comparison
cards/quiz labels, support examples, strokes and all authored Han/font checks
were still pending at that source-only checkpoint.

That source-only checkpoint claimed no runtime, manifest, stroke, independent
review, fresh Android/native or publication change. Published coverage remains **64 additions;
1,164 still to deliver** after batch 037. Preserve the compatible-client
and outstanding physical-phone/general-release qualifications.

## Batch 037: snake published for bounded owner testing

The [frozen batch 037](n1-sources/batch-037-membership.json) contains only
**蛇**, source row 970. Its [source ledger](n1-sources/batch-037-progress.json)
records 108 complete lexical, eight original comparison and 23 disjoint
supplemental comparison JMdict families: **139 distinct families**.
Execution 149's complete original inspection is inherited, not a fresh
execution 151 lexical reread. The latter freshly inspected the complete core,
original comparison and supplemental packets. The eight-family core overlaps
lexical evidence; it does not increase the distinct count.
All four on-readings and the native へび remain in frozen source order.

Existing N2 蛇口 (じゃぐち) is the one baseline activation, with only its
substantive component backlink added; identity, vocabulary level and コック
exclusion remain unchanged. Necessary 蛇 (へび) and 蛇行 (だこう) support
articles are now reviewed without inferred vocabulary levels. Three reciprocal
pairs are recorded. Practice selects ジャ, ダ and へび with separate linked
reading rows; the complete source inventory remains unchanged.
The [qualified dictionary evidence](n1-sources/batch-037-dictionary-evidence.json)
now records seven exact Japanese entry/range/hash receipts. Daijisen assigns
蛇口 to ジャ and 蛇行 to ダ; じゃこう is a documented alternative, not an error.
委蛇 (いい／いだ), flagged obsolete in frozen JMdict, has ト・タル/classical
タリ constructions; Kanjipedia's character examples support 蛇's イ allocation.
It remains recognition-only. The frozen ヤ remains explicitly source-only:
no confidently allocated word was established, not a universal absence claim.
Kanjipedia's differing タ/イ inventory does not replace the frozen イ/ヤ.
Daijisen's separate じゃ lexical sense documents a heavy drinker, shortened
from 蛇之助; its historical quotation does not alone prove obsolete usage.
This is not ordinary へび meaning a drunk person. Actual full comparison cards,
displayed labels and complete applicable families support eight direct quiz
safeguards: broad animal/creature/organism and separate drunk-label overlaps
for 蛇, and broad bend/curve/wandering/unsteadiness labels for 蛇行. These are not unrestricted synonym
claims or transitive cliques. 虫・蚊・蛍 provide three distinct incorrect kanji
labels. The apparent 蛇スープ/えびスープ source discrepancy is retained but
excluded from teaching, not silently corrected.

The [draft audit](n1-sources/batch-037-draft-audit.json) records exact source
membership, frozen hashes, complete re-extractions, all original baseline
metadata/geometry and the two accepted 虎/猿 guards. The
[stroke/font audit](n1-sources/batch-037-stroke-audit.json) verifies the pinned
eleven-stroke reconversion and all 31 Han in the complete new and changed
articles. Thirty have glyphs in all three unchanged bundled fonts; **它 has
fresh bounded native fallback acceptance** in the
[native record](n1-reviews/batch-037-native-acceptance.json). Its system fallback
is readable and distinct, not four bundled designs or an identified face.
The modern-shape mnemonic is not an etymology. Cmap checks
and source hashes do not certify readability or linguistic correctness.

Batch 036 is [published and verified](n1-sources/batch-036-publication.json)
at terminal `8a8b538`: **63 additions delivered; 1,165 remain**.
Batch 037 has [combined-tree local acceptance](n1-sources/batch-037-acceptance-audit.json),
361 passing Python tests, unchanged runtime manifest and archive guards,
two serial blind different-family reviews with original-session confirmations,
and [evidence-based reconciliation](n1-reviews/batch-037-reconciliation.json).
Two findings are resolved; three optional groups and the original process,
source-access, disagreement and launcher-bound snapshot limitations remain.
Fresh Android checks passed three real-content cases and one rare-Han case.
Two actual native terminal cases verify the single full import, glyph probes,
offline support routes, reciprocal navigation and system Back. Eight images
received dependent original-Claude visual confirmation; returned images were
downscaled, and offscreen table/full-article contents remain unverified.
[Normal signed owner publication](n1-sources/batch-037-publication.json)
at accepted `a1871eac` passed exact green CI and immutable-public-ZIP
verification: all **8,238 runtime hashes**, manifest equality and unchanged
archive guards. This delivers **64 additions; 1,164 remain**, with
1,049 kanji, 5,006 words and 69 N1-labelled cards (68 named source members
plus the separate 妖 exception). Two necessary support words bring the
project's new-support total to 64; one reused support article changed.
Terminal evidence-only publication and its own CI/archive/issue receipts
are recorded in the live coordinator checkpoint; no teaching is changed.
Compatible-client and outstanding physical-phone/general-release limits
remain unchanged. Batch 038 had not started at that publication checkpoint.

## Batch 036: historical beast textual review

The account below preserves its earlier textual checkpoint; the publication
record above supersedes the pending delivery status without erasing evidence.

The [frozen batch 036](n1-sources/batch-036-membership.json) contains only
**獣** and needs two support articles: 獣 (けもの) and 獣医 (じゅうい).
Its [draft ledger](n1-sources/batch-036-progress.json) preserves all three
source readings in order; questions select ジュウ and けもの.
The alternate けだもの is genuinely attested for animals, not unmatched,
obsolete or insult-only. Exact Digital Daijisen headings also document its
abusive person sense. The alternate is explained on the same lexical article,
not duplicated or hidden by changing full metadata.

The initial source packet has 167 distinct complete JMdict families: the original
139 inspected at execution 144 and 28 supplemental comparisons inspected
at execution 145. Core families overlap rather than add to that count.
The [external evidence](n1-sources/batch-036-external-evidence.json) records
actual raw dictionary headings because simplified extraction omitted the
definitions. Dictionary inclusion is not a usage-frequency ranking.
Both blind model-family initials read that same signed snapshot. The
[reconciliation](n1-reviews/batch-036-reconciliation.json) preserves all four
original reports and the two original-session correction confirmations.
The source-backed corrections explain that writing 獣 for けだもの is outside
Joyo reading guidance, not a rare or obsolete pronunciation, and add the direct
獣/生き物 creature-label safeguard. One disjoint complete comparison family
brings the reviewed union to **168**, not another fresh read of the original
167. The actual Daijisen notation guide verifies its ▽ mark.

There are two required reciprocal pairs, no activated baseline pairs and
no reused article edits. Sixteen conservative direct word-quiz guards protect
the general beast label against animal/category labels; they do not make
different species synonyms. No vocabulary level is inferred from the kanji.
Pinned 16-stroke conversion and whole authored-text font checks are recorded
separately from independent linguistic or native acceptance.

Batch 035 is [published and verified](n1-sources/batch-035-publication.json)
at terminal `285df83`: **62 additions delivered; 1,166 remain**.
This textually closed local batch is not another delivered addition.
Fresh Android/combined-main/publication gates remain pending; compatible-client
and outstanding physical-phone/general-release limits are unchanged.
The initial Claude process had one internal tool overlap and a partial
Wiktionary retrieval; both are preserved, not claimed as serial/full lookup.
Its confirmation inherited the original two dictionary excerpts, while GPT
freshly reread them. All changed teaching, new family and notation-guide
confirmation reads returned completely. These are textual checks, not
native-speaker certification or physical-phone evidence.

## Batch 035: historical deer source preparation

The original source-only account below is historical; its publication record
above supersedes the pending status and totals without erasing that checkpoint.

The [frozen batch 035](n1-sources/batch-035-membership.json) contains only
**鹿**. Its [source-preparation ledger](n1-sources/batch-035-progress.json)
preserves 202 complete frozen JMdict families: 193 lexical families and nine
comparison families. Nine core lexical families and all nine comparison
families were inspected; the other 184 lexical families remain explicitly
pending. Extraction and hashes are not full linguistic review.

The initial inspection verifies 鹿/しか as a useful native animal noun and
identifies the existing N3 馬鹿 article's required component-link activation.
馬鹿 is whole-word ateji, not evidence that 鹿 supplies か in ばか.
Standalone 鹿/か is archaic; 鹿の子/かのこ has separate pattern, cloth,
mochi and archaic fawn senses. Full ロク/しか/か source order is frozen,
but final reading dispositions, support, quiz choices and teaching remain
pending. No card, support article, stroke file or runtime manifest changes
have been made in this source checkpoint.

Batch 034 is now [published and verified](n1-sources/batch-034-publication.json)
at terminal `e8176eb`: **61 additions delivered; 1,167 remain**.
Batch 035 is not another delivered addition. Resume the same bounded batch
for remaining family inspection and authoring before independent review;
compatible-client and outstanding physical-phone/general-release limits
remain unchanged.

## Batch 034: historical draft checkpoint

The account below preserves the pre-review checkpoint; its publication
record linked above supersedes the pending gates and totals.

The [frozen batch 034](n1-sources/batch-034-membership.json) adds **猪**
and one necessary 猪 (いのしし) article. All three readings remain in source
order: チョ, い and いのしし. Only いのしし is selected; チョ has verified
compound recognition, while the separately attested い noun is archaic.
The grade-9 name-use classification does not make the animal noun name-only.
No supporting-word vocabulary level is inferred from the kanji.

The [draft ledger](n1-sources/batch-034-progress.json) records 60 complete
frozen dictionary families in two packets, three reading dispositions and
one reciprocal pair. There are no activated baseline word pairs or reused
teaching edits. All original metadata, geometry and the two accepted
tiger/monkey safeguards remain preserved. Actual raw Digital Daijisen
headings were inspected because simplified extraction returned Wikipedia
or omitted definitions; those unsuccessful extractions are not evidence.

The [draft audit](n1-sources/batch-034-draft-audit.json) verifies source
membership, baseline/runtime preservation, links, readings, pinned 11-stroke
reconversion and unchanged budgets. All 17 displayed Han were audited:
16 occur in all three bundled cmaps; 犭 already appears in exact-base cards.
This does not constitute fresh native rendering or physical-phone acceptance.
361 Python tests, validation and manifest regeneration passed.
Two serial blind different-family reviews, fresh Android and combined-main
publication gates remain pending. No unreviewed content is published.

Batch 033 is now [published and verified](n1-sources/batch-033-publication.json)
at terminal `5f4ee985`: **60 additions delivered; 1,168 remain**.
The local batch-034 draft is not another delivered addition.
Compatible Android `f9b59a2` or later is required; physical-phone/general-release
acceptance and final whole-set reconciliation remain outstanding.

## Batch 033: historical textual closure checkpoint

The account below preserves the pre-publication checkpoint; the publication
record linked above supersedes its pending publication gates and totals.

The [frozen batch 033](n1-sources/batch-033-membership.json) adds **豚**
and one necessary 豚 (ぶた) word article. The existing N5 豚肉 (ぶたにく)
article changes only its component backlink. Both full source readings,
トン and ぶた, remain in order; only ぶた is selected. 養豚 (ようとん)
supplies compound recognition without an extra support article or a claim
that the unselected reading is rare.

Both blind model-family initials established no actionable defect in the
unchanged teaching and accepted the two drafted direct word-quiz guards:
豚/豚肉 for the ordinary pork sense and 豚/ぶうぶう for the child-language
pig noun. Digital Daijisen's actual noun definition supports the latter;
JMdict's car-only noun sense does not negate that separate evidence.
The [reconciliation](n1-reviews/batch-033-reconciliation.json) preserves
both original reports, three nonblocking suggestions and actual execution
receipts. All assigned teaching, 160 complete dictionary families, raw
metadata, three kanji/eight word comparisons and current guidance returned.
Both reviewer processes and their internal tool calls were serial.
Claude relied on supplied external evidence; GPT independently fetched the
豚 and 養豚 entries and directly inspected the supplied raw Daijisen section.
Returned text and model agreement are not linguistic or native certification.
No teaching change or unnecessary confirmation was required.

The [fresh audit](n1-sources/batch-033-review-audit.json) verifies 361 Python
tests, validation, unchanged manifest, exact source/baseline/link/reading
checks, pinned 11-stroke reconversion and archive budgets. All 22 displayed
Han were audited: 20 occur in all three unchanged bundled cmaps; missing
炒 and 豕 already appear in exact-base cards. Inherited pilot/font evidence
is limited to unchanged production scope, not new native acceptance.
The two earlier reviewed baseline guards, 虎/酔っ払い and 猿/馬鹿, remain
preserved. Fresh batch-033 Android, latest-main integration, signing,
owner publication, green CI and every immutable public ZIP runtime hash
remain pending. Public coverage stays **59 additions; 1,169 to deliver**;
local drafted coverage is not delivery. Compatible Android `f9b59a2` or
later is required; physical-phone/general-release acceptance and final
whole-set reconciliation remain explicitly outstanding.

## Batch 031: monkey published and verified for bounded owner testing

The [frozen batch 031](n1-sources/batch-031-membership.json) adds **猿**
and activates the component link in the existing N3 猿 (さる) article.
No new support word or vocabulary level is added. Both full readings remain
in source order; only さる is selected. 類人猿 (るいじんえん), "ape,"
supplies compound recognition for エン. Broad animal usage, the Monkey sign
written 申, compound voicing in 日本猿 and insulting person uses are kept
distinct.

The [draft ledger](n1-sources/batch-031-progress.json) records 177 complete
dictionary families in three bounded packets, two reading dispositions and
one activated reciprocal pair. A narrow additive 猿/馬鹿 exclusion addresses
the existing derogatory fool/idiot sense in an uncontextualized word quiz.
All other reused metadata, easier levels, titles, readings and prose remain
unchanged. Both blind model-family initials independently accepted this exact
guard and established no actionable defect in the unchanged teaching.
The [reconciliation](n1-reviews/batch-031-reconciliation.json) preserves both
complete original reports and two optional navigation/spelling-presentation
suggestions. All assigned teaching, 177 full families, raw metadata, five
kanji/ten word comparisons and current guidance returned completely.
Reviewer processes exited serially; Claude started the two teaching-file
reads together once and disclosed that breach, while GPT had no internal
overlaps. Both independently fetched the actual 猿 entry; only GPT fetched
類人猿 and independently counted the families. No equal-depth, wholly serial
internal-tool or native-speaker certification is claimed. No teaching fix or
unnecessary full-packet confirmation was required.
The 13 generated strokes match the pinned SVG reconversion. All 20 Han in the
new/changed files were audited: 18 occur in all three bundled font cmaps;
missing 犭 and 袁 already appear in the exact-base 犬 and 園 cards,
respectively. No new fallback code point or native certification is claimed.
The [acceptance audit](n1-sources/batch-031-acceptance-audit.json) preserves
the original execution-125 permission denial and exact parent recovery:
all three RealContentTest cases and one RareHanTest case passed without
failures, errors or skips against this dedicated content checkout.
The fresh combined-main checks passed 361 Python tests, validation,
vocabulary consistency, exact baseline/source/link/reading/stroke/font
audits and manifest/archive budgets. Both reviewed additive baseline
quiz guards, 虎/酔っ払い and 猿/馬鹿, remain explicit exceptions.

The [publication record](n1-sources/batch-031-publication.json) verifies
normal signed owner publication at accepted `29775f9`, green CI and all
8,218 runtime hashes in the exact immutable public ZIP. This delivers
**58 additions; 1,170 still to deliver**: 1,043 kanji, 4,998 word articles,
63 N1 labels and 62 named-source members plus the separate 妖 exception.
Compatible Android `f9b59a2` or later is required; physical-phone/general-release
acceptance and final whole-set reconciliation remain explicitly outstanding.
Earlier sections retain their historical states.

## Batch 030: tiger textually review-closed, not published

The [frozen batch 030](n1-sources/batch-030-membership.json) adds **虎**
and activates the component link in the existing 虎 (とら) article.
That word retains its N3 vocabulary label, identity, readings and teaching.
The reciprocal link and one narrowly justified additive quiz exclusion change;
no new word article is needed.
Both sourced readings remain in order; only とら is selected. コ has
the verified 虎穴 (こけつ) recognition example, with literal tiger-den
and figurative dangerous-place meanings separated from English "lion's den."
The animal and colloquial drunk-person senses remain distinct.

The [draft ledger](n1-sources/batch-030-progress.json) records 136 complete
lexical/comparison families, both reading dispositions and one activated
baseline/reciprocal pair. The eight strokes are generated at the pinned
KanjiVG revision. Of 14 displayed Han, 13 are in all three unchanged bundled
cmaps; 虍 already appears in the exact baseline 劇 card. This is not new
native or phone certification. Two blind model-family initial reviews both
identified the 虎/酔っ払い secondary-sense overlap: Claude called it optional,
whereas GPT established a minor ambiguity in an uncontextualized word quiz.
Animal-focused article prose does not contextualize a quiz showing only 虎.
The direct exclusion is added on 虎; 酔っ払い/酔う remains unchanged.
Both original sessions confirmed the exact safeguard and preserved
酔っ払い/酔う comparison; Claude withdrew its no-guard judgement.
The [reconciliation](n1-reviews/batch-030-reconciliation.json) retains
all four original reports. This is a shared observation, not a unique
model discovery merely because the initial labels differed.
The initial Claude run had one internal read overlap; later runs had none.
All prescribed initial scope returned; supplied versus independently
fetched dictionary evidence and bounded confirmation limits remain explicit.
Fresh Android/combined-main/publication gates remain pending.

The batch audit now applies all recorded exact replacements for a reused
article together. Its only permitted metadata exception is an explicitly
recorded, distinct, strictly additive `quiz_exclusions` safeguard; every
original exclusion and other metadata field must remain unchanged.
This is grounded in batch 030's inherited secondary-sense finding, not
permission to rewrite existing cards or widen exclusions transitively.
Fresh 361 Python tests and source/baseline/link/reading/stroke/font/manifest/
budget checks passed at the corrected teaching snapshot `ad82bdd`.
The conservative whole-file Han check includes the new nonrendered
exclusion metadata: 16 characters, 15 in all three bundled cmaps.
The original learner-visible body and inherited 虍 disposition are unchanged.

Batch 029 is now [published and verified](n1-sources/batch-029-publication.json)
at terminal `625cc32`: **56 additions delivered; 1,172 still to deliver**.
This local draft does not increase the published count. Compatible Android
`f9b59a2` or later is required; physical-phone/general-release acceptance
remains explicitly outstanding. Earlier sections retain historical states.

## Batch 029: bear textually review-closed, not published

The [frozen batch 029](n1-sources/batch-029-membership.json) adds **熊**
and one necessary 熊 (くま) word article. Both full readings remain in
source order; only くま is selected. ユウ has the specialized 熊胆
(ゆうたん) recognition example, not an animal-noun question or a medical
recommendation. The animal meaning, kana spelling, cub voicing and lexicalized
rake name are distinguished from English verbal "bear." No word level is
inferred from the kanji.

The [ledger](n1-sources/batch-029-progress.json) retains 113 complete
lexical/comparison families, one reciprocal pair, zero baseline activations
and one direct animal-category guard. The
[reconciliation](n1-reviews/batch-029-reconciliation.json) preserves both
blind different-family initial reports: no actionable defect, two optional
alternate-reading/repetition suggestions and unchanged teaching. The alternate
熊胆 heading is observed in both reports, not a unique model discovery.
All assigned local ranges returned completely. Reviewer processes exited
serially; Claude issued two bounded XML reads together (one overlapping
start), while GPT had none. Both independently inspected 熊胆; only GPT
independently fetched the 熊 animal entry. Exact process and source limits
remain explicit rather than claiming equal-depth or wholly serial tool work.

Batch 028 is [published and verified](n1-sources/batch-028-publication.json)
at terminal `d7c6c89`: **55 additions delivered; 1,173 still to deliver**.
Local batch 029 does not increase that count. Fresh 353 Python tests,
source/baseline/link/reading/stroke/font/manifest/budget checks passed.
Of 26 displayed Han, 25 are in all three unchanged bundled cmaps;
灬 is already displayed in the exact baseline 火/熱/照/点 cards.
This is not new native certification. Fresh Android/combined-main/CI/public-ZIP
gates remain pending. Compatible Android `f9b59a2` or later is required;
physical-phone/general-release acceptance remains explicitly outstanding.
Earlier sections retain their historical checkpoint states.

## Batch 028: turtle/tortoise textually review-closed, not published

The [frozen batch 028](n1-sources/batch-028-membership.json) adds **亀**
and one necessary native-noun support article in a local textually review-closed batch.
All four readings remain in source order; only かめ is selected.
キ has a verified 亀裂 (きれつ), "crack; fissure; rift," recognition
example. キュウ and キン remain source-only within this lesson, not
claimed absent from dictionaries or offered as animal-noun alternatives.
The broad animal meaning includes aquatic turtles and land tortoises.
The unexpected 乙 indexing radical stays separate from the animal meaning
and the explicitly labelled modern-shape mnemonic.

The [ledger](n1-sources/batch-028-progress.json) preserves 108 complete
lexical/comparison JMdict families, all reading dispositions, one reciprocal
pair and a direct animal-category quiz guard. No baseline component pair
is activated, no reused teaching changes and no vocabulary level is inferred.
The [external evidence](n1-sources/batch-028-external-evidence.json) records
actual sections, simplified-extraction omissions and an excluded wrong-entry
redirect. Source/draft checks are not independent review or native evidence.

Batch 027 is [published and verified](n1-sources/batch-027-publication.json)
at terminal `55ca3c1`: **54 additions delivered; 1,174 still to deliver**.
This local batch does not increase that count. The
[reconciliation](n1-reviews/batch-028-reconciliation.json) preserves both
blind different-family initial reports: no actionable defect, four optional
taxonomy/navigation/attribution/order proposals, unchanged teaching. All
assigned local ranges returned completely. Reviewer processes exited
serially, but Claude issued four concurrent guidance reads (three overlapping
starts); GPT had none. Original reports and actual model/read/process limits
remain preserved. Both independently fetched the actual Nikkoku animal/crack
definitions; simplified Daijisen/Jitsu bodies were absent, so their raw
reading lists remain supplied evidence, not independent reviewer retrieval.
Fresh Android/combined-main/publication gates remain pending.
Compatible Android `f9b59a2` or later and the explicitly
outstanding physical-phone/general-release status remain unchanged.
Earlier sections retain their historical checkpoint states.

## Batch 027: pigeon/dove draft, not reviewed or published

The [frozen batch 027](n1-sources/batch-027-membership.json) adds **鳩**
and one necessary word article, 鳩 (はと), in a local unreviewed draft.
All four source readings remain in order; only はと is selected for questions.
キュウ has a verified 鳩舎 (きゅうしゃ) recognition example. ク and
あつ.める remain explicitly source-only within this lesson, not invented
ordinary bird-name readings or a recommendation to replace 集める's spelling.
The gathering sense in 鳩首 is separately supported by actual dictionary notes;
grade-9 metadata does not make the ordinary noun a name-only reading.

The [ledger](n1-sources/batch-027-progress.json) retains 70 complete
JMdict lexical/comparison families, all four reading dispositions, one
reciprocal pair and two direct bird/animal category-label safeguards.
No baseline component pair is activated and no word level is inferred.
The [external evidence](n1-sources/batch-027-external-evidence.json) distinguishes
actual inspected definitions from empty extracted dictionary headings.
The [draft audit](n1-sources/batch-027-draft-audit.json) verifies frozen
inputs, exact baseline/runtime preservation, membership, readings, links
and unchanged archive guards. The [stroke/font record](n1-sources/batch-027-stroke-audit.json)
checks pinned 13-stroke geometry and all 28 displayed Han in all three
unchanged bundled cmaps. These are not independent review or native evidence.

Batch 026 is [published and verified](n1-sources/batch-026-publication.json)
at terminal `bfd9820`: **53 additions delivered; 1,175 still to deliver**.
Batch 027 does not increase that count. Two serial blind different-family
reviews, reconciliation, fresh Android and combined-main/publication gates
remain pending. Compatible Android `f9b59a2` or later is required;
physical-phone/general-release acceptance is explicitly outstanding.
Earlier sections below retain their historical checkpoint states.

## Batch 026: crane textually review-closed, not published

The [frozen batch 026](n1-sources/batch-026-membership.json) adds **鶴**
and one necessary word article, 鶴 (つる), in a local textually review-closed batch.
Both full readings remain in source order; only つる is selected. カク
has a qualified 鶴翼 (かくよく) recognition example, not a quiz key.
The [ledger](n1-sources/batch-026-progress.json) records all 57 complete
lexical/comparison families, one reciprocal pair, no activated baseline
pair and two direct category-label exclusions. No vocabulary level is inferred.

The raw KANJIDIC2 crane/stork glosses remain preserved. Actual modern
dictionary entries establish the ordinary crane noun separately from
コウノトリ, stork; poetic たず and origami おりづる are qualified rather
than silently added to the metadata. The [external evidence](n1-sources/batch-026-external-evidence.json)
distinguishes inspected dictionary sections from empty headings and preserves
raw-download provenance without claiming identical simplified output.

The [draft audit](n1-sources/batch-026-draft-audit.json) verifies exact source
membership, baseline/runtime preservation, reading/link dispositions and
archive budgets. The [stroke/font record](n1-sources/batch-026-stroke-audit.json)
verifies pinned 21-stroke geometry and all 13 displayed Han in all three
unchanged bundled cmaps. These checks are not new native or phone evidence.
The [reconciliation](n1-reviews/batch-026-reconciliation.json) preserves both
blind different-family initial reports: no actionable defect, three optional
shape/style/navigation proposals, unchanged teaching. All assigned local
ranges returned completely. Reviewer processes exited serially, but Claude
issued three concurrent guidance reads (two overlapping starts); GPT had
none. The original reports and actual model/read/process limits are retained.
Both independently fetched the crane/poetic/stork dictionary sections; GPT
also fetched the two compound definitions, while Claude used identical supplied
facts and frozen families for those. These are not equal-depth or native
certification. Fresh non-skipped Android and combined-main/publication gates
remain pending.

Batch 025 is [published and verified](n1-sources/batch-025-publication.json):
**52 additions delivered; 1,176 still to deliver**. This new local draft
does not increase published coverage. Compatible Android `f9b59a2` or later
is required; physical-phone/general-release acceptance remains explicitly
outstanding, not a blanket veto on bounded owner testing.

## Batch 024: sea-bream draft, not reviewed or published

The [frozen batch 024](n1-sources/batch-024-membership.json) adds **鯛**
and one necessary support article, 鯛 (たい), sea bream, in a local
unreviewed draft. Both complete source readings, チョウ and たい, remain
in order; only たい is selected, with its own linked reading row.
The [ledger](n1-sources/batch-024-progress.json) distinguishes this draft
from the **50 published additions; 1,178 still to deliver** after batch 023.

All 71 applicable lexical families and ten comparison families are retained
and author-inspected. They support the sea-bream noun, voiced まだい compound,
and the distinction between fish and fish-shaped たい焼き. Names containing
鯛 do not all designate sea bream; the raw source's English "red snapper"
gloss is preserved separately, not generalized into an unrestricted translation.
The [external evidence](n1-sources/batch-024-external-evidence.json) records
actual dictionary headings, the initial URL redirect and omitted simplified
page sections. Unavailable historical gaiji are not evidence for an origin claim.

The [draft audit](n1-sources/batch-024-draft-audit.json) verifies frozen inputs,
exact dictionary extractions, original baseline preservation, all prior runtime,
one reciprocal pair, no activated baseline pair and one direct 鯛/魚 quiz guard.
The [stroke/font record](n1-sources/batch-024-stroke-audit.json) verifies
19 generated pinned strokes and all 14 displayed Han in all three unchanged
bundled cmaps. This is not new native or physical-phone evidence.
353 Python tests, structural validation, manifest freshness and local budgets
pass. Vocabulary coverage remains the existing incomplete pilot stage.
Two serial blind model-family reviews, reconciliation, fresh non-skipped
Android checks and combined-main/publication gates remain pending.
No word level is inferred; compatible-client and outstanding physical-phone/
general-release qualifications remain unchanged.

## Batch 023: sweetfish published and verified

The [frozen batch 023](n1-sources/batch-023-membership.json) contains **鮎**
and one necessary support article, 鮎 (あゆ), sweetfish/ayu. Its
[batch ledger](n1-sources/batch-023-progress.json) preserves all four
metadata readings in source order and selects only **あゆ**. The complete
28 lexical/comparison families and exact external dictionary evidence
distinguish the Japanese fish noun from the character's catfish sense.
The raw KANJIDIC2 English glosses remain preserved; the teaching gloss uses
the exact JMdict species identity instead of generalizing to trout or smelt.
Historical formation explanations are not adjudicated; the visible-shape
mnemonic is explicitly not etymology.

One reciprocal support pair and one direct 鮎/魚 category safeguard are
recorded, with no activated baseline pair, reused teaching change or inferred
vocabulary level. Pinned 16-stroke geometry and original baseline preservation
are checked mechanically. The displayed 广 and 鯰 forms are absent from the
bundled font cmaps; their bounded supported-native disposition is now recorded
separately, not inferred from cmap absence or previous unrelated tests.

Both blind initial reviewers, actual `claude-opus-5.5` and `gpt-6.1-sol`,
reviewed the same signed teaching snapshot `43428b8`: both articles, all
28 complete dictionary families, five kanji/five word comparisons and all
three textual facets. Neither established an actionable defect or consequential
textual uncertainty. The [reconciliation](n1-reviews/batch-023-reconciliation.json)
preserves both original reports and four nonblocking Claude suggestions;
teaching remains unchanged without unnecessary confirmation reviews.

Reviewer processes exited serially and the first report was archived before
the second launch. Actual internal overlapping starts were **1/0**: Claude
read two bounded guidance passages together despite the one-call instruction.
The [execution audit](n1-sources/batch-023-review-audit.json) preserves that
deviation, zero XML range violations and complete returned assigned ranges;
returned bytes are not comprehension or native certification.

Fresh 353 Python tests, validator, unchanged manifest, vocabulary consistency
at its existing pilot stage and source/baseline/reading/link/stroke/font/budget
audits passed. Neither 广 nor 鯰 belongs to the inherited 40-character
fallback target set; no exact prior native disposition for them was established.

This batch is **published and verified for bounded owner testing**.
The [native acceptance](n1-reviews/batch-023-native-acceptance.json) retains
two actual terminal-status-0 cases, sixteen glyph/look-alike probes and one
complete production import per article attempt. Original-Claude directly
inspected five final screenshots in its original session: seven serial calls,
no actionable visual defect. 广 and 鯰 are legible and distinct in all four
configured families, with Gothic-like fallback rather than four bundled
designs. Offscreen table cells and the continuing row remain unverified.
The initial punctuation-selector failure and exact one-line harness-only fix,
both execution denials and parent recovery remain preserved.

The [combined-tree audit](n1-sources/batch-023-acceptance-audit.json) verifies
fresh Android 3+1 with no failures, errors or skips, 353 Python tests and
all source/baseline/reading/link/stroke/font/manifest/budget checks. Latest
main added only localization instructions through a normal signed merge;
N1 teaching and runtime stayed unchanged, so successful native/Android
checks were not redundantly repeated.

The [publication record](n1-sources/batch-023-publication.json) retains
signed acceptance `5fa725f`, green CI `41611151264` and every **8,195 runtime
hash** in the exact immutable public ZIP. All unchanged guards passed:
8,216 entries, 30,473,634 compressed bytes, 43,943,856 inflated bytes and
43,675,573 retained bytes. Published coverage is **50 additions; 1,178 still
to deliver**: 54 named source members plus the separate 妖 exception.
Compatible Android `f9b59a2` or later is required. No new session/drawing
retest or physical-phone evidence is claimed.
Physical-phone/general-release acceptance remains explicitly outstanding.

## Batch 021: silkworm published and verified

The [frozen batch 021](n1-sources/batch-021-membership.json) contains **蚕**
and one necessary support article, 蚕 (かいこ), silkworm. Its
[draft ledger](n1-sources/batch-021-progress.json) preserves all four source
readings in their original order. Only **かいこ** is selected for questions;
サン in 養蚕 and older/bound こ in 春蚕 remain recognition material, while
テン is explicitly source-only without an allocated teaching example.
The animal, cocoon, silk material and broader insect category are distinguished.
The support article has no vocabulary level inferred from its kanji and adds
one direct 蚕/虫 quiz safeguard.

The four bounded packets preserve 64 complete frozen JMdict families,
including all 48 with an 蚕-containing spelling. Historical standalone and
broader moth senses are kept separate from the ordinary larva lesson.
No existing baseline word declares 蚕, so no baseline component pair is
activated; the necessary new support pair links both ways. Existing accepted
繭 and 桑 teaching is unchanged. Source checks, generated strokes and font
cmaps are not independent review or phone evidence.

Both blind different-family initial reviews covered the same frozen teaching,
all 64 families and the actual comparison cards. The
[reconciliation](n1-reviews/batch-021-reconciliation.json) preserves both
complete original reports, three nonblocking optional dispositions and the
initial Claude internal read overlaps (7, versus GPT's 0). Reviewer processes
exited serially; the internal overlap is not reported as strict compliance.
No actionable defect or consequential unresolved claim remains.

The exact execution083 Gradle permission denial and parent exact-command
recovery are retained. Fresh RealContentTest 3/3 and RareHanTest 1/1 passed
without errors, failures or skips against this sibling checkout. The
[combined-tree acceptance audit](n1-sources/batch-021-acceptance-audit.json)
records 353 Python tests, frozen-source/baseline/reading/link/pinned-stroke/font
checks, manifest freshness and unchanged budgets. Latest main was already
integrated; runtime is unchanged from the recovered Android check.

The [publication record](n1-sources/batch-021-publication.json) records
accepted signed commit `f479944`, green CI `41601039760` and all 8,189
immutable public ZIP runtime hashes, with manifest version
`964691d97d61fa10`. All unchanged publishing guards pass.
This is **published and verified for bounded owner testing**:
**48 additions; 1,180 still to deliver**, with 52 named source members plus
the separate 妖 exception. Physical-phone/general-release acceptance is
explicitly outstanding; compatible Android `f9b59a2` or later is required.
Cmap checks do not establish a new native or phone pass.

## Batch 020: butterfly published and verified

The [frozen batch 020](n1-sources/batch-020-membership.json) contains **蝶**
and one necessary supporting article, 蝶 (ちょう), butterfly. Its sole
sourced on-reading **チョウ** is selected; both full and curated kun lists
are empty. The grade-9 classification is not a name-only restriction.
The [batch ledger](n1-sources/batch-020-progress.json) distinguishes this
review-closed teaching from published coverage and preserves 96 complete
lexical/comparison families across four bounded packets.

The support article has no vocabulary level inferred from its kanji.
One reciprocal pair and one direct 蝶/虫 category exclusion are recorded;
existing cards, metadata and exclusions are unchanged. The new meaning quiz
uses the actual 葉・世・採 labels, not the broader overlapping 虫 category.
The historical kana spelling てふ and word forms ちょうちょう/ちょうちょ
are separated from the modern single-character reading prompt.

Both blind different-family initial reviews covered the same frozen teaching,
all 96 families and actual comparison cards. The
[reconciliation](n1-reviews/batch-020-reconciliation.json) preserves both
complete original reports, five nonblocking optional dispositions and the
initial Claude internal read overlaps (2, versus GPT's 0). No teaching
correction or consequential unresolved claim remains; no unnecessary repeat
review was performed.

The exact execution079 Gradle permission denial is preserved alongside its
parent exact-command recovery. Fresh RealContentTest 3/3 and RareHanTest 1/1
passed without errors, failures or skips against this sibling checkout.
The [combined-tree acceptance audit](n1-sources/batch-020-acceptance-audit.json)
records 353 Python tests, source/baseline/reading/link/pinned-stroke/font checks,
manifest freshness and unchanged archive budgets. Latest main was already
integrated; no runtime change required repeating the recovered Android checks.

The [publication record](n1-sources/batch-020-publication.json) records
accepted signed commit `e3eeeb3`, green CI `41597325069` and every
immutable public ZIP runtime hash (8,186), with manifest version
`1021a2b2a00be884`. All unchanged publishing guards pass.
Published coverage is **47 additions; 1,181 still to deliver**.
Compatible Android `f9b59a2` or
later is required; physical-phone/general-release acceptance remains
explicitly outstanding, not inferred from source, cmap or JVM checks.

## Batch 019: mosquito published and verified

The [frozen batch 019](n1-sources/batch-019-membership.json) adds **蚊** and
reuses the existing N2 word article 蚊 (か), adding only its substantive
component link. No new support article, word level, primary reading or
exclusion is introduced. The [draft ledger](n1-sources/batch-019-progress.json)
preserves both ブン and か, selecting only the native animal noun for practice.
Digital Daijisen explicitly assigns 飛蚊症 (ひぶんしょう), seeing floaters,
to ブン; this medical recognition example is not a source-only reading.

Four complete packets preserve 65 lexical/comparison/example families,
including all 44 containing 蚊. Existing 虫 remains excluded against the
mosquito word; the new kanji uses three distinct wrong labels, 文・枚・改.
Both blind model-family initial reviews covered the same signed snapshot,
the new card and complete reused article, all 65 families and eight actual
comparison cards. The [reconciliation](n1-reviews/batch-019-reconciliation.json)
retains both original reports and a bounded original-Claude confirmation.
The modern short-reading source limitation and contextual counting-gloss
suggestion were withdrawn; whole-word reading polish remains optional.
No teaching change was needed. Claude's initial paired guidance reads remain
a disclosed process deviation, not retroactively corrected by the follow-up.

This is **published and verified for bounded owner testing**. The
[acceptance audit](n1-sources/batch-019-acceptance-audit.json) preserves the
exact execution 075 Gradle denial and parent-approved execution of that command:
fresh RealContentTest 3/3 and RareHanTest 1/1, zero errors, failures or skips,
with exact XML/log hashes, timestamps and the dedicated sibling root verified.
The fresh normal main merge was already up to date. Reviewed runtime is
unchanged; 353 Python tests, validation, manifest freshness, exact source/
baseline/reading/link/stroke/font audits and unchanged budgets passed.
The [publication record](n1-sources/batch-019-publication.json) records signed
accepted `78ef50d`, green CI `41593736884` and every **8,183 runtime hash**
from its exact immutable public ZIP. All nineteen learner-visible Han are
covered in the unchanged bundled cmaps; inherited pilot/native/all40/160font
scope is not a fresh native or phone pass.
**46 additions are published, 1,182 remain**. Compatible Android `f9b59a2`
or later is required; physical-phone/general-release acceptance remains
explicitly outstanding. Whole-set reconciliation and overall completion
remain pending.

## Batch 018: cocoon published and verified

The [frozen batch 018](n1-sources/batch-018-membership.json) contains **繭**
and one necessary standalone support article, 繭 (まゆ). No existing article
is changed. The [draft ledger](n1-sources/batch-018-progress.json) preserves
ケン・まゆ・きぬ in full source order and offers only まゆ.
The native Daijisen character heading explicitly assigns ケン to 繭糸;
that silk-production example is retained for recognition, not an extra quiz.
The source-only きぬ disposition acknowledges JMdict's whole-word
繭糸/きぬいと record without inferring ordinary standalone 繭/きぬ
spelling or character allocation from a kana substring.

Four complete packets retain **44 dictionary families**, including all
nineteen containing 繭. The teaching separates the cocoon covering, insect,
pupa and silk material, and distinguishes the eyebrow homophone 眉.
The [draft audit](n1-sources/batch-018-draft-audit.json) verifies exact source
membership, preserved baseline metadata/geometry, one reciprocal support
pair and the regenerated manifest. The
[stroke/font record](n1-sources/batch-018-stroke-audit.json) verifies the
pinned eighteen-stroke conversion and all twelve learner-visible Han
characters in all three unchanged bundled fonts; there is no new
outside-subset glyph. Cmap checks are not fresh native or phone evidence.

Both blind model-family initial reviews covered the same signed snapshot,
both teaching files, all forty-four families and the actual comparison cards.
The [reconciliation](n1-reviews/batch-018-reconciliation.json) preserves the
original reports, Claude's initial paired-read deviation and a bounded
original-session confirmation of the actual Daijisen character heading.
No teaching correction was needed; the proposed source-attribution change
and optional specialist/history expansions were withdrawn.

This is **published and verified for bounded owner testing**. Its
[publication record](n1-sources/batch-018-publication.json) preserves the
exact execution 071 Gradle denial and parent recovery, fresh non-skipped
Android 3+1 cases, combined-main checks, green CI and all 8,181 immutable
public ZIP runtime hashes at terminal `6855aed`.
At that checkpoint **45 additions were published; 1,183 remained**.
The compatible-client and outstanding physical-phone/general-release
qualifications remain unchanged; this is not complete N1 coverage.

## Batch 017: firefly published and verified

The [frozen batch 017](n1-sources/batch-017-membership.json) contains **蛍**,
one necessary animal-noun article and a single component link in the existing
N2 vocabulary article 蛍光灯. Its metadata, level, reading and exclusions
remain unchanged. The [draft ledger](n1-sources/batch-017-progress.json)
records both full source readings, ケイ and ほたる, and two reciprocal pairs.
Both readings are selected using exact lexical identities and the explicit
native character heading, not a substring of a compound's pronunciation.

Four complete dictionary packets retain 72 families. The
[native source record](n1-sources/batch-017-external-evidence.json) separates
the usually-kana noun, older 螢 spelling, firefly-family scope and historical
secondary senses. Two direct word guards protect the broader 虫 label and
the documented remaining-fire sense against 火; they are not unrestricted
synonym claims. No incomplete historical gaiji rendering is used as etymology.

The [stroke/font audit](n1-sources/batch-017-stroke-audit.json) verifies the
pinned eleven-stroke conversion. All 27 Han characters in the teaching were
checked against the unchanged bundled fonts: 26 are present; the older 螢
needs system fallback. Its [bounded native acceptance](n1-reviews/batch-017-native-acceptance.json)
now records eight probes across four configured production families: 螢 is
readable and distinguishable from 蛍, with the same Gothic fallback rather
than four distinct bundled older-form designs. The pilot's forty-target
font evidence is not extended to cover it by assumption.

This is **published and verified for bounded owner testing**.
The [reconciliation](n1-reviews/batch-017-reconciliation.json) preserves two
blind different-family initials on the same unchanged signed snapshot, all
three teaching files and all 72 dictionary families. Neither established an
actionable defect; four optional observations remain nonblocking. A bounded
original-Claude confirmation withdraws its mistaken dynamic-body inference
after inspecting the actual static Daijisen character and noun entries.
The [review audit](n1-sources/batch-017-review-audit.json) records serial
reviewer process exits and complete assigned returned ranges. Claude's initial
six-comparison-read overlap and GPT's truncated optional inventory introduction
remain disclosed; later serial work does not retroactively establish strict
initial compliance. Original-Claude dependent inspection of five native PNGs
found no actionable viewport defect; it is not another blind source review.
The original envelope, ambiguous-selector and ghosted-dialog attempts remain
preserved separately from the final two genuine terminal-status-0 cases.
The final attempt imported the entire exact archive through production
ContentSync once and exercised offline article, reciprocal-link and Back routes.
It does not claim a new meaning/drawing session or physical-phone test.

The [publication record](n1-sources/batch-017-publication.json) preserves fresh
non-skipped Android 3+1, combined-main source/baseline/reading/link/stroke/font
checks, 353 Python tests, green CI and every immutable public ZIP runtime hash
at accepted `becadff`. Published coverage is **44 additions; 1,184 still to
deliver**: 48 named source members plus the separate 妖 exception. Supporting
word levels are not inferred from kanji. Compatible Android `f9b59a2` or later
is required; physical-phone/general-release acceptance remains explicitly
outstanding. This is not complete N1 coverage.

## Batch 016: historical textual-closure checkpoint

The [frozen batch 016](n1-sources/batch-016-membership.json) contains **菊**
and one necessary supporting plant-noun article, 菊 (きく). Its
[draft ledger](n1-sources/batch-016-progress.json) preserves the single
source on-reading **キク** and explicitly empty kun list. Actual native
dictionary headings independently establish that the standalone noun uses
an on-reading; no native reading or vocabulary level is inferred.

Four full dictionary packets retain 152 families, including all 96
families containing 菊. Main-word spelling flags are kept distinct from
compound flags. The [native evidence](n1-sources/batch-016-external-evidence.json)
qualifies ornamental/food uses and historical or specialist secondary senses.
Seventeen conservative direct word guards protect broad plant labels and
documented secondary overlaps, not unrestricted equivalence or frequency.
One reciprocal pair is required; no baseline article is edited.

This is **textually review-closed local teaching**, not another published addition.
The [draft audit](n1-sources/batch-016-draft-audit.json) and
[stroke/font record](n1-sources/batch-016-stroke-audit.json) retain source,
baseline, reading, link, pinned-geometry and cmap checks. The
[reconciliation](n1-reviews/batch-016-reconciliation.json) preserves two blind
different-family initial reports on the same unchanged signed teaching,
with no actionable defect. Three optional suggestions remain nonblocking.
An original-Claude bounded confirmation completes its missing historical
guidance tail and confirms those dispositions, without a full packet rereview.
The [review audit](n1-sources/batch-016-review-audit.json) preserves actual
serial process exits, complete assigned teaching/family/comparison returns,
and the initial instruction-read overlap and guidance omission. Later tail
completion is not retroactive process compliance. Fresh Android and
combined-main/CI/immutable-public-ZIP gates remain pending. Published
coverage remains **42 additions; 1,186 still to deliver**.
Physical-phone/general-release acceptance remains explicitly outstanding.

## Batch 015: tree and resin published and verified

The [frozen batch 015](n1-sources/batch-015-membership.json) contains **樹**
and one necessary supporting article, 樹脂 (じゅし), resin. Its
[batch ledger](n1-sources/batch-015-progress.json) preserves both source
readings and selects only **ジュ**. The native spelling 樹/き is explained
as a dictionary-recognized alternative to 木/き; the material sense's
restriction to 木 is kept separate from broader character glosses.
No duplicate native-tree article or vocabulary level inferred from kanji
is added.

Four complete dictionary packets retain 234 families, including all
185 families with a 樹 spelling, their restrictions and all senses.
The [native evidence](n1-sources/batch-015-external-evidence.json) distinguishes
natural and synthetic resin and preserves failed or irrelevant lookups.
The new material article has four direct quiz safeguards, including 脂's
separate やに resin identity. One reciprocal pair is required; no reused
article or baseline metadata is changed.

These cards are **published and verified for bounded owner testing**.
The [reconciliation](n1-reviews/batch-015-reconciliation.json) preserves both
blind model-family initial reports on the unchanged signed teaching.
Neither established an actionable defect. Five optional suggestions were
adjudicated against the exact native bodies and complete frozen families;
the original Claude session clarified that its naturalness limit meant no
corpus/native-speaker check, not a consequential text-level uncertainty.

The [review audit](n1-sources/batch-015-review-audit.json) verifies serial
reviewer process exits and complete assigned text returned. It preserves
Claude's original one internal read overlap and three overlong XML ranges,
plus one limited read overlap in the dependent follow-up. The six bounded
XML tail rechecks were individually awaited and at most 200 lines each.
The original inaccurate range-limit claim was expressly withdrawn, not
rewritten as compliant initial review. No teaching or geometry was changed,
and no full packet rereview or native certification is claimed.

The [acceptance audit](n1-sources/batch-015-acceptance-audit.json) records
353 passing Python tests, exact frozen inputs and full dictionary extractions,
baseline/reading/link/stroke/font preservation and unchanged reviewed runtime.
Fresh Android RealContentTest (3 cases) and RareHanTest (1 case) passed with
no failures, errors or skips against this dedicated content checkout.
The original execution denial and the parent's exact-command recovery are
preserved separately; unchanged successful tests were not repeated.

The [publication receipt](n1-sources/batch-015-publication.json) records
normally signed acceptance `8c79b81`, green CI and verification of every
**8,172 runtime hash** in its immutable public ZIP. All original archive
guards passed: 8,193 entries, 30,436,446 compressed bytes, 43,875,726 inflated
bytes and 43,607,443 retained bytes. Published coverage is now
**42 additions; 1,186 still to deliver**. Earlier batch descriptions below
retain their historical checkpoint scope; their publication ledgers govern
actual delivery.
Compatible Android `f9b59a2` or later is required; physical-phone/
general-release acceptance remains explicitly outstanding. Pilot native
and all-40/160-font evidence is inherited only for unchanged production,
not claimed as fresh visual or phone testing.

## Batch 014: anatomical reading review closed, publication pending

The [frozen batch 014](n1-sources/batch-014-membership.json) contains **椎**
and one necessary anatomical support article, 椎骨 (ついこつ), vertebra.
Its [batch ledger](n1-sources/batch-014-progress.json) preserves all four
source readings in order and selects only **ツイ**. スイ and う.つ remain
explicitly source-only within this bounded lesson; 椎/つち is a verified
rare spelling of the mallet noun, not a rare pronunciation claim.

The source places しい under nanori, but complete JMdict families and
[actual native plant entries](n1-sources/batch-014-external-evidence.json)
independently establish 椎/しい and 椎茸/しいたけ as non-name lexical uses.
The draft explains that distinction without adding or reclassifying raw
metadata. Its four complete dictionary packets retain 117 families, one
required reciprocal pair and one direct broad-bone quiz safeguard.
No baseline metadata or reused teaching is changed; no word level is
inferred from the kanji level.

This is **textually review-closed local work**, not delivered coverage.
The [reconciliation](n1-reviews/batch-014-reconciliation.json) preserves both
blind model-family initials and both original-session confirmations.
Claude's localized tree-spelling omission and GPT's missing source-only
character gloss were corrected: the tree word is usually written in kana
according to JMdict, and Jitsu gives うつ "strike; hit with a mallet" without
establishing an ordinary modern spelling with that exact boundary.
The optional rare-mallet-spelling wording was also clarified.
Full metadata, order, quiz selections, supporting word and geometry are unchanged.

The [review audit](n1-sources/batch-014-review-audit.json) confirms serial
reviewer process exits and complete returned assigned text, but preserves the
initial internal parallel-call violations (1/32 overlapping starts).
Both bounded dependent confirmations ran internally serially (0/0);
this does not retroactively certify strict initial process compliance.
Fresh Android/combined-main/publication gates remain pending. Published additions
remain **40; 1,188 still to deliver**. Compatible Android `f9b59a2` or later
is required; physical-phone/general-release acceptance remains explicitly
outstanding. The older batch descriptions below retain their checkpoint
scope; batch 013's actual publication is recorded in its
[accepted receipt](n1-sources/batch-013-publication.json).

## Batch 013: textual review closed, publication pending

The [frozen packet](n1-sources/batch-013-membership.json) contains **榛**,
one grade-9 character bounded by hazel/alder homographs and reading-layer
complexity. Its necessary supporting article teaches はしばみ, Asian hazel;
the old alder name はり and established 榛の木 はんのき remain distinct.
All four source readings and their order are preserved; only **はしばみ**
is selected for questions. The source's ハン on classification is explicitly
attributed, not reconstructed from the whole word's kana.

The [draft ledger](n1-sources/batch-013-progress.json) records **41 complete
JMdict families** across four packets, one reciprocal pair, four direct
broader-label safeguards and no changed reused article or baseline metadata.
The [external evidence](n1-sources/batch-013-external-evidence.json) identifies
actual native dictionary headings and preserves failed navigation limits.
An optional unbundled character in the archaic vegetation compound is omitted
from runtime text, while its exact spelling/family remains in contributor
evidence and its dictionary link. No font or archive guard changes.

This batch is **textually review-closed locally**, not published coverage.
The [reconciliation](n1-reviews/batch-013-reconciliation.json) preserves two
serial blind different-family initial reports and both original-session
confirmations. GPT established one minor navigation omission: the substantive
実 (み) introduction now links the existing fruit/nut/substance companion.
Both reviewers confirmed the exact link-only correction; all other teaching,
metadata, exclusions and geometry are unchanged. Three Claude observations
remain optional, not expansion requirements.
The [review audit](n1-sources/batch-013-review-audit.json) verifies actual model,
process and returned-text receipts, source/baseline preservation and local
budgets. Fresh Android and combined-main/CI/immutable-public-ZIP acceptance
remain pending. Published coverage stays **39/1,228; 1,189 remaining**.
Supporting-word levels are not inferred from kanji. Compatible Android
`f9b59a2` or later is required; physical-phone/general-release acceptance is
explicitly outstanding, with pilot native/font evidence inherited only for
unchanged production scope.

## Batch 012: published and verified

The [frozen packet](n1-sources/batch-012-membership.json) is **桂・梢**:
a tree name with aromatic-tree, shogi and homophone layers, contrasted with a
tree extremity and an additional source-only kun reading. Two necessary support
articles supply two reciprocal pairs; no baseline-declared pair is activated
and no reused article or baseline metadata is changed.

The [batch ledger](n1-sources/batch-012-progress.json) preserves all five
metadata readings in order and selects **かつら・こずえ**. ケイ and ショウ
have verified non-name recognition examples; 梢's くすのき remains explicit
source-only lookup information without a manufactured camphor-tree example.
Four packets retain **88 complete JMdict families**. The
[external evidence](n1-sources/batch-012-external-evidence.json) identifies
the actual native/character/compound headings and their returned limits.
Eleven direct word safeguards address broader tree/plant/branch/tip/top labels,
not a transitive synonym clique. Optional ancillary spelling and water-form
literals outside the bundled cmaps were omitted from runtime text, with full
source spellings retained in contributor evidence and no font or guard changes.

These cards are **published and verified for bounded owner testing**.
The [reconciliation](n1-reviews/batch-012-reconciliation.json) preserves two
serial blind different-family initial reports and both original-session
confirmations. Two minor issues in 桂 were corrected: ambiguous English
"In other words" and a one-stroke description of 掛's two-stroke far-right
component. All four teaching files are CLEAN in the bounded textual scope.
Actual execution receipts retain the denied Claude Git HEAD view and partial
dictionary fetches; returned text is not comprehension or native acceptance.
The [publication record](n1-sources/batch-012-publication.json) retains the
exact parent-approved discovery recovery, fresh non-skipped Android cases,
combined-main validation, green CI and every immutable public ZIP runtime
hash at terminal `0410011`. Published coverage is **39/1,228; 1,189 remaining**.
Supporting-word levels are not inferred from their kanji. Compatible Android
`f9b59a2` or later is required; physical-phone/general-release acceptance
remains explicitly outstanding. Prior pilot native/font evidence is inherited
only for unchanged production scope, not a fresh native or visual pass.

## Batch 011: published and verified

The [frozen packet](n1-sources/batch-011-membership.json) is **梓・橘**,
two remaining grade-9 plant characters with printing, botanical naming,
historical citrus and name-use risks. Two necessary plant-noun support articles
provide two reciprocal pairs; neither activates a baseline-declared pair.
No reused teaching or baseline metadata changes.

The [draft ledger](n1-sources/batch-011-progress.json) preserves all **four**
source readings in order and offers **あずさ・たちばな**. シ and キツ
have actual printing/citrus examples and are retained for recognition, not
declared source-only or inferred from names. Four frozen packets contain
**71 complete JMdict families**. The
[external evidence](n1-sources/batch-011-external-evidence.json) distinguishes
actual native/on/character headings, empty extracted sections and a truncated
encyclopedia overview. Teaching separates Japanese azusa-tree naming from the
Chinese catalpa/printing layer and modern wild tachibana from older edible
mandarin uses, without manufacturing universal species or substitution rules.
Twelve direct word safeguards cover actual broader tree/plant/fruit/flower
labels; different species and named historical perfumes are not a synonym clique.
The first glyph audit caught ancillary 巫 and 枸 outside the bundled cmaps;
the optional runtime spellings were replaced with kana and English descriptions,
while the complete dictionary spellings remain in contributor evidence.
Source readings and selected questions are unchanged; no font or guard is modified.

Both blind model-family initials reviewed all four teaching files, all 71
complete families and the assigned twelve word/eight kanji comparisons on
signed `69f0b3b`. The
[reconciliation](n1-reviews/batch-011-reconciliation.json) preserves both
original reports, actual model/process/read receipts and six optional
observations; neither reviewer established an actionable defect.
Coordinator lookup corroborates the broader ordinary-bow sense of 梓弓
without invalidating the selected spirit-bow example. Incense wording,
additional botanical aliases and historical shape analysis remain optional
expansions, not mandatory corrections. Teaching is unchanged, so no changed-
passage confirmation is claimed or needed.
Both reviewer processes exited before successive launches, with zero observed
internal tool overlaps. Claude searched the confusable inventory; GPT recovered
its complete text after truncation and obtained citrus dictionary bodies through
raw HTML. GPT's denied `.git/HEAD` view is preserved, not represented as
independent Git verification or retried through another tool.

These cards are **published and verified for bounded owner testing**.
The [review audit](n1-sources/batch-011-review-audit.json) preserves textual
closure separately from [execution 041](n1-sources/execution-041.json) and its
[acceptance audit](n1-sources/batch-011-acceptance-audit.json): fresh
RealContentTest 3/3 and RareHanTest 1/1, with zero failures, errors or skips,
against the dedicated sibling content checkout. The actual combined-main tree
passed 353 Python tests, validation, unchanged pilot-stage vocabulary consistency,
manifest freshness and exact source/baseline/reading/link/stroke/cmap audits.
The [publication record](n1-sources/batch-011-publication.json) preserves
normally signed acceptance `84bdf2a`, green CI `41561580072` and all
**8,157 runtime hashes** from the exact immutable public ZIP, within unchanged
archive, per-file and path budgets. Reviewed teaching remains unchanged.
Published coverage is **37/1,228; 1,191 still to deliver**.
Supporting-word levels are not inferred from kanji. Compatible Android
`f9b59a2` or later is required; accepted pilot native/all40/160font evidence
is inherited only for unchanged production scope, not a fresh native or visual
pass. Physical-phone/general-release acceptance remains explicitly outstanding.

## Batch 010: textual review closure checkpoint (historical)

The [frozen packet](n1-sources/batch-010-membership.json) is **笹・椋**,
two grade-9 plant characters with complementary bamboo/category and tree/bird
risks. Two necessary support articles supply two reciprocal pairs; neither
character activates a baseline-declared pair. No reused teaching or baseline
metadata is changed.

The [draft ledger](n1-sources/batch-010-progress.json) preserves all **three**
source readings and selects **ささ・むく**. 椋's リョウ is independently
attested in the character-dictionary compound 椋樹 and retained for recognition,
not declared source-only or nonexistent because JMdict lacks that compound.
Three packets preserve **73 complete JMdict families**. The
[external record](n1-sources/batch-010-external-evidence.json) distinguishes
actually returned definitions from empty headings and an initial wrong-headword
redirect. Teaching qualifies the bamboo/sheath distinction, old court-language
alcohol sense and muku tree/fruit/abbreviated-starling uses.
Sixteen direct word safeguards address those actual senses and broader labels,
not a plant/fruit/bird synonym clique.

Both blind model-family initials reviewed all four teaching files, all 73 complete
families and the assigned actual comparisons on signed `6964071`. The
[reconciliation](n1-reviews/batch-010-reconciliation.json) records a localized
reading-restriction clarification: the short むく is restricted to 椋, whereas
the longer むくのき is unrestricted across all four listed spellings, including
椋 itself. Both original sessions confirmed the exact paragraph at `cdb179f`.
The subsequent font audit found that explicitly listing ancillary 樸樹 introduced
an unbundled glyph. The full spelling stays in contributor evidence; the final
paragraph says **all** listed spellings and gives the already taught examples,
without adding that unnecessary runtime alias. Both original sessions confirm
the final teaching at signed `3e23d42`; all 32 learner-text Han remain covered
by all three unchanged bundled fonts.
Claude withdrew the initial "backwards" characterization and recalibrated the
concern to comprehensibility; no reversed source restriction was established.
All six reviewer processes exited serially. The final Claude confirmation
discloses one internal two-read overlap; it is preserved, not claimed serial.
Unchanged files inherit their initial review rather than a claimed fresh reread.

These cards are **locally textually review-closed**, not delivered additions.
Fresh applicable Android and combined-main/CI/immutable-ZIP publication gates
remain pending. Published coverage stays
**33/1,228; 1,195 still to deliver**. Supporting-word levels are not inferred
from their kanji. Compatible-client and outstanding physical-phone/general-release
qualifications remain unchanged.

## Batch 009: published and verified

The [frozen packet](n1-sources/batch-009-membership.json) is **杏・李**,
two grade-9 fruit/tree characters with different lower components.
Two necessary standalone plant-noun support articles provide two reciprocal pairs;
neither character activates a baseline-declared pair. No reused article
or baseline metadata is changed.

The [ledger](n1-sources/batch-009-progress.json) preserves all **six**
metadata readings in source order and offers **あんず・すもも**.
杏's キョウ and アン remain useful compound-recognition information,
including both readings of 杏仁豆腐, without adding a kernel or dessert
article merely to generate a question. コウ is explicitly source-only;
李's リ is demonstrated by 李下 and its proverb, not by an inferred
personal-name reading. Question selection is separate from validity.

Two frozen packets preserve **66 complete JMdict families**. The
[external evidence](n1-sources/batch-009-external-evidence.json) records
actual headings and extraction limitations. The teaching distinguishes
apricot from ume despite overlapping English labels, and qualifies
すもも's broader botanical scope rather than making one species universal.
Sixteen direct word safeguards protect actual broader fruit/tree labels
and conservative ume/garden-tree overlaps, not a botanical synonym clique.

Both stroke files are generated at the pinned revision with seven strokes.
The [draft audit](n1-sources/batch-009-draft-audit.json) checks exact
dictionary extraction, source/baseline preservation, reading/link membership,
stroke reconversion, unchanged font cmaps and local archive budgets.
Both blind initial reviews covered all four teaching files, the full source
families and assigned actual comparisons on signed `09e480a`.
The [reconciliation](n1-reviews/batch-009-reconciliation.json) records one
minor lexical-origin correction: あんず is Chinese-derived even though
KANJIDIC2 lists it as kun. New 杏 word type/tag now uses kango, with the
source-backed distinction explained in both affected pages at `8534b89`.
Both original sessions confirm the precise correction without regressions.
The [origin evidence](n1-sources/batch-009-origin-evidence.json) identifies
the actual noun/history passages, not merely the plant's foreign origin.
Full readings/order, quiz keys, identities, examples and exclusions stay.

The five reviewer processes exited before successive launches. Both initials
had serial internal tools; Claude's confirmation had one approximately
7-ms view/fetch overlap. Its original report is preserved, and its inaccurate
seriality assertion is withdrawn in a bounded original-session supplement.
This disclosed deviation is not rewritten as perfect serial execution.

These two cards are now **published and verified for bounded owner testing**.
[Execution 035](n1-sources/execution-035.json) and the
[acceptance audit](n1-sources/batch-009-acceptance-audit.json) preserve fresh
RealContentTest 3/3 and RareHanTest 1/1, with no failures, errors or skips,
against this dedicated sibling checkout. The actual combined-main tree passed
353 Python tests, validation, unchanged pilot-stage vocabulary consistency,
manifest freshness and exact source/baseline/reading/link/font/stroke audits.
The [publication record](n1-sources/batch-009-publication.json) preserves
normally signed acceptance `add0c53`, green CI `41552908004` and all
**8,145 runtime hashes** from the exact immutable public ZIP within unchanged
archive, per-file and path budgets. Reviewed teaching remains unchanged.
Published coverage is **33/1,228; 1,195 still to deliver**.
Supporting-word levels are not inferred from their kanji. Compatible Android
`f9b59a2` or later is required; accepted pilot native/font evidence is inherited
only for unchanged production scope, not a fresh device or visual pass.
Physical-phone and general-release acceptance remain explicitly outstanding.

## Batch 008: published and verified

The [frozen packet](n1-sources/batch-008-membership.json) is **楓・楠**.
Two necessary new support articles provide two reciprocal pairs; neither
character activates a baseline-declared word pair. No reused teaching or
baseline metadata changes. The [ledger](n1-sources/batch-008-progress.json)
retains all **eight** source readings and selects **かえで・くす・くすのき**.
The two camphor-tree readings share one lexical identity, not independent
transfer or mastery evidence.

Two pinned packets preserve **52 complete JMdict families**. 楓's native
maple sense is distinguished from the separately indexed sweetgum noun ふう;
楠's four on readings remain explicitly source-only rather than being
manufactured from 石楠花 or name readings. Actual broader tree, plant and
material labels motivate twelve direct new-word safeguards, with conservative
contextual guards qualified separately from unrestricted synonym claims.
The [external evidence](n1-sources/batch-008-external-evidence.json) distinguishes
the irrelevant surname/place-name 楠 page from the verified native 樟・楠
headings. The unnecessary alternate spelling containing 槭 stays in the full
dictionary family, not learner text: it would introduce a new missing-cmap
character outside the existing forty-target evidence.

Both new cards use thirteen pinned generated strokes, without manual
geometry. New native spellings retain source metadata and dictionary-verified
allocations; supporting words have no vocabulary level inferred
from their kanji.
Two serial blind different-family initial reviews and both original-session
confirmations are [reconciled](n1-reviews/batch-008-reconciliation.json).
Claude identified a minor unclear reference to a maple-tree example in the
linked 紅葉 article; the new 楓 word article now states the conditional
もみじ/こうよう distinction directly. GPT did not identify that initial
defect and independently confirmed the exact correction without regression.
Optional expansions remain nonblocking and unadopted. Four actual review
processes exited successfully with no observed internal tool overlaps;
unequal inventory/live-source read depth is disclosed, not a model ranking.
The [publication record](n1-sources/batch-008-publication.json) preserves
fresh non-skipped Android, current-main, green CI and every immutable public
ZIP runtime hash at terminal `7d0fd6f`. Published coverage is
**31/1,228; 1,197 remain to deliver**.
The [draft audit](n1-sources/batch-008-draft-audit.json) and
[execution record](n1-sources/execution-030.json) distinguish 353 passing Python
tests and exact source/baseline/link/reading/font/stroke/local-budget checks
from textual closure and the later completed bounded owner-testing
publication gates. Physical-phone/general-release acceptance is not inferred.

## Batch 007: published and verified

The [frozen packet](n1-sources/batch-007-membership.json) is **柚・椿**.
Both have useful native plant nouns alongside more specialized source readings;
this is not an alphabetical slice or a claim that grade-9 characters are only
personal names. Two necessary new support articles, **柚・椿**, provide two
reciprocal pairs. Neither character activates a baseline-declared word pair,
and no reused article or baseline metadata is changed.

The [draft ledger](n1-sources/batch-007-progress.json) retains all **seven**
full readings in order, selecting only **ゆず・つばき** as question keys.
ジク and チュン remain explicitly source-only; the other on readings have
qualified recognition examples without unnecessary new word articles.
Two frozen packets preserve **30 complete JMdict families**, including
spelling/reading/sense restrictions, archaic forms and comparison identities.
The [external evidence](n1-sources/batch-007-external-evidence.json) separates
actual dictionary headings from two failed culinary lookups and an irrelevant
successful page extraction. Yuzu is not equated with every English "citron";
椿's mountain-tea and incident uses are not imported into native つばき.
The initial ten direct new-word guards cover fitting generic tree, plant,
fruit and flower labels, not transitive synonym groups. A supplemental
complete 植木 family now supports two conservative direct garden-tree
guards, bringing the totals to **31 families and twelve direct guards**.

The [pre-freeze iteration](n1-sources/batch-007-draft-iteration.json) records
an initial glyph-audit failure: the optional spelling 海石榴 introduced 榴,
outside both the bundled cmaps and the accepted forty-target fallback
evidence. That unnecessary alias was omitted from learner text, not from
the complete source family; the unchanged audit still checks every new
runtime character. This is not a native rendering failure or new fallback
acceptance. Pinned strokes use 9/13 source strokes with no manual geometry.
The [draft audit](n1-sources/batch-007-draft-audit.json) and
[execution 026](n1-sources/execution-026.json) record 353 passing Python tests,
validator/vocabulary/manifest checks, exact source/baseline membership and
reading/link integrity, and local budgets. Both new card glyphs are in all
three unchanged bundled cmaps; existing 椒/氵 omissions are not newly accepted
fallbacks. These local checks do not replace the remaining acceptance gates.

Independent `claude-opus-5.5` and `gpt-6.1-sol` initial reviews covered the
same signed `33e9c94` snapshot: all four teaching files, thirty complete
families, eleven actual kanji and thirteen word comparisons. Both original
sessions confirmed signed correction `267bbbf`: only 植木 was appended to
each new word's exclusions. All four processes actually exited serially,
with zero observed internal tool overlaps.

The [reconciliation](n1-reviews/batch-007-reconciliation.json) preserves
the original reports, actual read/model/process receipts and all optional
dispositions. Claude's minor, medium-confidence garden-tree ambiguity signal
motivated the conservative guards. GPT accepted them without regression while
retaining its narrower judgment that a mandatory omission defect had not been
established. This is not manufactured initial agreement or unrestricted
synonymy. Initial oversized reads and GPT's failed administrative-path
verification remain disclosed; coordinator verification supplies the exact
snapshot, not a successful canonical-repository read by the reviewer.

All four files are now CLEAN across the three textual facets, with no
consequential in-scope unresolved claim. They subsequently passed the exact
parent Android recovery, current-main, CI and immutable public ZIP gates in
the [publication record](n1-sources/batch-007-publication.json).
The historical execution denial and qualified original review disagreement
remain preserved; neither is rewritten as fresh coordinator Android execution
or initial reviewer agreement. All four Android cases passed without skips
and every runtime archive hash was verified under unchanged guards.
Terminal publication at `ef4b03b` delivered **29/1,228 additions;
1,199 remain to deliver**. Batch 008's local drafts above do not increase
that count. Compatible Android `f9b59a2` or later is required;
physical-phone/general-release acceptance is explicitly outstanding.

## Batch 006: published and verified

The [frozen packet](n1-sources/batch-006-membership.json) is **栗・梨**,
chosen to bound source-only reading and lexical work rather than continue
alphabetically. Both have a useful native tree/food noun, while 栗's grade-9
classification and additional readings need separate treatment. The
[draft ledger](n1-sources/batch-006-progress.json) retains all six source
readings in order and selects only **くり・なし** as question keys.
Three 栗 readings remain explicitly source-only; 梨's リ has the verified
recognition example 梨園 without a new theatre article or question.

Two necessary new word articles, **栗・梨**, give two reciprocal pairs;
neither character activates a baseline-declared pair. No reused article
or metadata is changed. Four frozen packets contain **18 complete JMdict
families**. The [external evidence](n1-sources/batch-006-external-evidence.json)
distinguishes actual dictionary headings from unsuitable initial Weblio
extraction, tree/nut/fruit and colour senses, and 梨's nonexclusive species
scope. Sixteen direct new-word exclusions guard fitting generic tree,
plant, fruit/nut, timber and brown labels; these are not transitive cliques.

Independent `claude-opus-5.5` and `gpt-6.1-sol` initial reviews covered the same
normally signed `8602dc7` snapshot: all four teaching files, all 18 complete
families, seven actual kanji comparisons and fourteen word comparisons.
Both processes exited before the next launch. One initial Claude group of
four teaching reads overlapped, contradicting its original serial claim;
the original report is preserved unchanged. An original-session supplement
reread those four files serially and acknowledges the breach without claiming
retroactive compliance. GPT's internal calls were serial.

The [reconciliation](n1-reviews/batch-006-reconciliation.json) retains all
three complete reports, actual model/read/process receipts and three optional
dispositions. No actionable defect was established; all four files are CLEAN
across correctness, scoped coverage and textual comprehensibility. Teaching
is unchanged, not native-speaker or exhaustive quiz certification.
[Execution 023](n1-sources/execution-023.json) and the
[review-closed audit](n1-sources/batch-006-review-closed-audit.json) record the
bounded textual closure and local checks.

The preceding paragraphs describe its earlier textual checkpoint.
Batch 006 is now **published for bounded owner testing**.
[Execution 025](n1-sources/execution-025.json) and the
[publication record](n1-sources/batch-006-publication.json) preserve the exact
parent Android recovery, all four fresh named cases without skips, normal
signed acceptance `9d05d18`, green CI and every immutable public ZIP runtime
hash within unchanged budgets. Terminal receipts were published at
`7b9f503`; historical permission denial, original review overlap and incorrect
serial claim remain preserved, not rebranded as compliant.
Published additions are **27/1,228; 1,201 remain to deliver**.
These are batch 006's historical publication counts; subsequent accepted
batch 007 coverage is recorded above.
Compatible Android `f9b59a2` or later remains required;
physical-phone/general-release acceptance is explicitly outstanding.

## Batch 005: published and verified

The [next frozen packet](n1-sources/batch-005-membership.json) is
**松・桃・梅**. Six full metadata readings remain in source order, with
six approved useful question keys. Three necessary new support articles,
**桃・白桃・松竹梅**, and three component backlinks in existing
**松・梅・梅雨** form seven reciprocal pairs, including all three activated
baseline-declared pairs. Reused identities, primary readings, sourced N3
levels and all original metadata remain unchanged. 梅雨 still has primary
つゆ and explicitly teaches alternate ばいう; a link does not allocate
つゆ to 梅.

The [draft ledger](n1-sources/batch-005-progress.json) records every reading,
support and quiz disposition. Three packets retain **26 complete JMdict
families**; the [external evidence](n1-sources/batch-005-external-evidence.json)
separates exact dictionary headings, 桃's pink abbreviation, 白桃's separate
readings and an unnecessary cultivar-date disagreement. Fourteen direct
new-word exclusions protect fitting tree/plant/fruit/peach and pink labels;
they are not transitive synonym groups.

[Pinned stroke receipts](n1-sources/batch-005-stroke-audit.json) verify
8/10/10 strokes, original SVG blobs and exact reconversion. All three
glyphs are present in the unchanged bundled font cmaps. 氵 is absent but
already appears in baseline 海; this is not fresh native visual acceptance.
[Execution 018](n1-sources/execution-018.json) and the
[draft audit](n1-sources/batch-005-draft-audit.json) preserve the earlier local
draft checks. Independent `claude-opus-5.5` and `gpt-6.1-sol` initial reviews
now cover all nine teaching files, all 26 complete dictionary families and
actual comparison passages on the same signed `29b2b475` snapshot. Both
reviewer processes exited before the next launch. One initial Claude pair of
overlapping small reads is preserved as a process breach; an original-session
serial supplement confirms those two word guards without rewriting history.

The [reconciliation](n1-reviews/batch-005-reconciliation.json) retains all
three original reports, optional dispositions and source/read limitations.
No actionable defect was established and teaching remains unchanged.
All nine files are CLEAN across the three textual facets, with reused
松・梅・梅雨 limited to changed-link/new-support integration. This is not
native-speaker or exhaustive quiz certification.
[Execution 019](n1-sources/execution-019.json) and the
[review-closed audit](n1-sources/batch-005-review-closed-audit.json) record
textual closure and exact local checks, not publication by those checkpoints.

**These three cards are now published for bounded owner testing.**
[Execution 020](n1-sources/execution-020.json) preserves the historical
pre-execution Android permission denial. The
[parent recovery](n1-sources/batch-005-parent-android-recovery.json) records
the exact command's successful approval-capable run: exit 0, 41 tasks executed,
RealContentTest 3/3 and RareHanTest 1/1 with no skips, failures or errors.
[Execution 021](n1-sources/execution-021.json) inspected the complete build log
and all four named XML cases, verified source/artifact hashes and this sibling
content root, and preserved that provenance rather than claiming a coordinator
rerun or relaxing the gate. Runtime remained exactly the reviewed `29b2b475`.

The [publication record](n1-sources/batch-005-publication.json) pins normally
signed accepted `c02086e`, green CI `41532631695` and the actual immutable
GitHub ZIP: all **8,121 runtime hashes** verified within unchanged archive,
per-file and path budgets. Fresh combined-main checks passed 353 Python tests,
validator, vocabulary consistency, manifest freshness and exact source,
baseline, membership, reading and link audits. The historical denial and
original review limitations remain intact.
**Published additions are 25/1,228; 1,203 remain to deliver.**
Batch 006's later draft is recorded separately above. Compatible Android `f9b59a2` or later is required;
physical-phone/general-release acceptance remains explicitly outstanding.

## Batch 004: published and verified

The [frozen tree packet](n1-sources/batch-004-membership.json) is
**杉・桐・柳**. Its [draft ledger](n1-sources/batch-004-progress.json)
keeps all seven full metadata readings and selects four useful question keys.
Three necessary new support articles, **桐・柳・川柳**, and one component
backlink in existing **杉** form four reciprocal pairs, including one activated
baseline-declared pair. The reused 杉 article preserves its identity, primary
すぎ, sourced N2 level, title and original exclusion.

Two packets preserve **23 complete JMdict families**, including the distinct
川柳 poem/tree/tea families and reading/sense restrictions. The
[external evidence](n1-sources/batch-004-external-evidence.json) identifies exact
Japanese dictionary headings and unsuitable extractions rather than treating
successful URLs as verification. [Pinned stroke receipts](n1-sources/batch-004-stroke-audit.json)
verify 7/10/9 counts and exact reconversion. All three card glyphs and 卯 are
present in the unchanged bundled font cmaps; 彡 is absent but already appears
in baseline 形. This is not a fresh native visual check.

**These three cards are published for bounded owner testing.**
Independent `claude-opus-5.5` and `gpt-6.1-sol` initial reviews covered the same
signed `bfea505` teaching snapshot. Both read all seven teaching files and
both complete dictionary packets; an original-Claude-session supplement
completed its initially omitted required お茶 comparison. All three actual
processes and internal tool calls were serial. The complete original reports,
optional dispositions and unequal comparison/live-source limits remain in the
[reconciliation](n1-reviews/batch-004-reconciliation.json). No actionable
in-scope defect was established and teaching did not change. All seven files
are CLEAN across the three textual facets, with reused 杉 limited to its
changed-backlink integration; this is not exhaustive quiz or native-speaker
certification.

The [publication record](n1-sources/batch-004-publication.json) pins accepted
`05bb0e1`, green CI `41526080210` and the actual immutable GitHub ZIP:
all **8,112 runtime hashes** verified within unchanged archive/per-file/path
budgets. [Execution 017](n1-sources/execution-017.json) records fresh non-skipped
RealContentTest 3/3 and RareHanTest 1/1 against this isolated sibling tree,
353 Python tests, validator, vocabulary consistency, fresh manifest and exact
source/baseline/membership/reading/link audits on the combined current-main tree.
Reviewed teaching remains exactly `bfea505`; no integration correction was
needed. At that checkpoint, published additions were **22/1,228**, with
**1,206 still to deliver**.
No next batch or fresh native/phone acceptance is claimed. Compatible Android
`f9b59a2` or later remains required; physical-phone/general-release acceptance
is explicitly outstanding.

## Batch 003: published and verified

The next [frozen packet](n1-sources/batch-003-membership.json) is
**苗・畔・畝**: young plants, paddy boundaries and raised planting rows.
Fourteen full metadata readings remain in source order; seven selected
question keys have linked, dictionary-backed examples. Three unmatched
on readings of 畝 remain explicitly source-only and unselected.

Six necessary support articles, **苗・育苗・苗代・畔・湖畔・畝**, and a narrow
alternate-spelling link/allocation clarification in existing **名字** form
seven reciprocal pairs. The stable 名字 article already teaches 苗字:
it is reused without a duplicate article or any metadata, primary-reading,
easier N2-level or exclusion change.

The [batch ledger](n1-sources/batch-003-progress.json) retains all reading,
support and quiz dispositions. Two initial packets preserve **35 complete JMdict
families**, and a later two-family supplement supports reviewed label safeguards;
the [external evidence](n1-sources/batch-003-external-evidence.json)
separates exact dictionary headings from unsuccessful/misleading extractions.
The [stroke receipt](n1-sources/batch-003-stroke-audit.json) verifies the
original pinned SVG blobs, exact reconversion and 8/10/10 stroke counts.

**These three cards are published for bounded owner testing.**
Independent `claude-opus-5.5` and `gpt-6.1-sol` reviews cover the same signed
`6ce5676` teaching snapshot; both original sessions confirmed the exact
two-pair correction at signed `b99945c`. All four processes and their internal
tool calls were serial, with complete original reports and actual read/model
receipts retained in the [reconciliation](n1-reviews/batch-003-reconciliation.json).
The minor unqualified "plant" label collision is resolved on new 苗 only;
the optional-origin rice-plant guard is adopted without changing any reused
metadata. Other optional polish remains nonblocking, not manufactured defects.
All ten assigned files are CLEAN across the three textual facets; this is not
native-speaker or measured-learning certification.

The [publication record](n1-sources/batch-003-publication.json) pins accepted
`6526427` and [execution 014](n1-sources/execution-014.json) records fresh
non-skipped RealContentTest 3/3 and RareHanTest 1/1 against this isolated
content tree, 353 Python tests and combined-main acceptance. Terminal receipt
`c7b7bdc` has green CI `41521646661`; its exact immutable GitHub ZIP preserves
all 8,103 runtime hashes within the unchanged budgets. None of these three
characters is in the forty-character fallback set; no fresh native or phone
check is claimed. Published additions are **19/1,228**, with **1,209 still
to deliver**.

## Batch 002: published and verified

The next [frozen packet](n1-sources/batch-002-membership.json) is deliberately
small: **稲・穂・桑・芋**, an agriculture/plant comparison rather than an
alphabetical slice. Four new support articles, **稲穂・水稲・桑・芋**, and the
single component-link addition in existing **稲** form six reciprocal pairs.
The [draft ledger](n1-sources/batch-002-progress.json) retains all ten full
reading dispositions, six selected question keys, three wrong meaning choices
per card and four direct word-quiz exclusions. The reused 稲 article keeps its
primary いね and sourced N3 vocabulary level.

Three dictionary packets retain **19 complete applicable JMdict families**,
including spelling/reading restrictions and comparison senses.
[Pinned stroke verification](n1-sources/batch-002-stroke-audit.json) checks
each original SVG Git blob, exact reconversion and the 14/15/10/6 counts.
No stroke geometry was edited manually.

**These four cards are published for bounded owner testing.**
Original initial reviews by `claude-opus-5.5` and `gpt-6.1-sol` cover the same
frozen `9fee517` teaching; both original sessions confirmed the bounded
corrections at `0a5f2e2`. The [reconciliation](n1-reviews/batch-002-reconciliation.json)
preserves complete reports, actual read scopes, two minor findings, the adopted
optional safeguard and limitations. Reviewer processes were serial; Claude's
initial overlapping pair of small card reads was a disclosed process breach,
not rewritten as compliant execution. Both confirmations used serial reads.

The [publication record](n1-sources/batch-002-publication.json) pins accepted
`30faea0` and the [execution receipt](n1-sources/execution-011.json) records
fresh non-skipped RealContentTest 3/3 and RareHanTest 1/1 against this isolated
content tree, 353 Python tests and combined-main validation. The terminal
receipt commit `fd75a67` has green CI `41515516468`; its exact immutable GitHub
ZIP preserves all 8,091 runtime hashes within the unchanged budgets.
The published count is sixteen additions, with 1,212 still to deliver.
No new native or physical-phone acceptance is inferred from these checks.

For later bounded packets, run `python -B tools/audit_n1_batch.py --batch 002`
with that packet's ledger. It compares the whole runtime payload against the
exact batch base and permits only its listed additions and exact reused-passage
edits; it also checks source metadata, full reading dispositions, dictionary
pair restrictions, reciprocal links, curated projections and labels.
The source-completion-plan and draft-audit formats used by batches 105 and 106
are also supported for one new kanji and one new support word, including
reciprocal links from every written component that has a kanji card. The audit
pins the frozen candidate inventory to the batch base and also detects written
member characters in existing word filenames, including articles added by
earlier batches. This does not discover alternate spellings or kana-headed
candidates; independent source and reuse searches remain required. The
source-plan audit requires both a non-search-only support spelling and an
applicable, non-search-only reading row. It checks direct exclusions and
regenerates strokes from the SVG and converter identified in the frozen
source index (requires `svgpathtools==1.8.0`), with stroke-order variants
unchanged from the base. A CRLF checkout is accepted only when LF-normalized
SVG bytes reproduce the pinned source blob and evidence.
Frozen source index, snapshot, and candidate inventory text is compared after
CRLF-to-LF normalization; other changes still fail.
Baseline manifest sections, schema and language metadata must also remain
unchanged.
It does not independently re-extract dictionary packets. Unsupported or
incomplete plans, reused support words, and other baseline-edit shapes fail
explicitly rather than inventing missing ledger evidence; use a complete
supported ledger or extend the audit first.

Run the audit on the exact runtime snapshot represented by its receipt, with
the exact base commit available locally. If later reconciliation changes that
snapshot, preserve the original draft audit and write a separate complete
`batch-NNN-<name>-audit.json` receipt with `supersedesDraftAudit` naming the
original. Record its filename as `runtimeAudit` and its content version as
`runtimeAuditContentVersion` in the progress ledger. A mechanical pass does
not replace any original-review confirmation or other acceptance gate.
The earlier `audit_n1_pilot.py` intentionally remains pilot-bounded: its
runtime-addition check is not applicable to a tree containing later drafts.
Neither audit establishes linguistic correctness.

## Pilot

### Current pilot acceptance checkpoint

The same twelve-card pilot now has explicit, source-backed
[quiz subsets](n1-sources/pilot-curated-readings.json): **19 offered keys**,
with **zero source-only keys offered**, while all **47 full metadata entries**
and their order remain unchanged. The separately published
[curated-reading prerequisite](n1-reviews/curated-reading-prerequisite.json)
is delivered and CI-green; compatible Android `f9b59a2` is required because
older APKs ignore the optional fields.

Four necessary support articles, **幹・凹凸・矛・鷹揚**, bring the pilot to
**nine distinct new support articles, eight reused articles and 19 reciprocal
kanji/support pairs**. The reused 氏 article explicitly distinguishes the
うじ noun from its unchanged primary し suffix identity. No vocabulary level
is inferred from kanji membership.

Two serial independent curation/support-diff reviews used actual
`claude-opus-5.5` and `gpt-6.1-sol` at `b43173e`, preserving the original
teaching reviews below. Seven source-verified direct quiz exclusions and
two optional wording clarifications were confirmed in both original sessions
at corrected teaching snapshot `bb448a2`. The complete
[reports and reconciliation](n1-reviews/pilot-curation-reconciliation.json)
retain actual models, process exits, full returned-packet receipts and the
limited accidental exposure to unrelated N2 review snippets. All consequential
in-scope textual findings are resolved; this is not native-speaker certification.

**The pilot is published and verified for bounded owner testing** at
`bfd2526ed943c065ff25043b483782de50b7f60d`; the
[publication record](n1-sources/pilot-publication.json) pins green CI and
the exact public ZIP's 8,080 runtime hashes. Twelve additions are delivered,
**1,216 remain**; full N1 coverage is not claimed.
The [single-import native retry](n1-reviews/pilot-native-single-import-acceptance.md)
has terminal per-case status 0 for the combined N1 selection, meaning, curated
reading, drawing, article/system-Back and offline routes. Actual production
ContentSync accepted the full exact Git archive once, with 997 kanji / 4,951 words,
zero problems and the expected Room manifest metadata. Four route executions
retain two passes and two harness-readiness failures; the final pass includes
eleven exported artifacts and nine visually inspected screenshots. The offline
drawing check uses the production shape-only fallback, not handwriting-model
recognition or human drawing.

The previous all-40/four-family glyph inspection is inherited honestly.
Fresh RealContentTest 3/3 and RareHanTest 1/1 checks passed without skips against
this sibling content tree; all temporary Android inputs are cleaned.
Physical-phone/general-release acceptance remains explicitly outstanding;
approved issue #60 permits that distinction for bounded owner testing.
The [updated estimate](n1-sources/pilot-accepted-recalibration.json) records
the nine-support-word pilot and 47.100–49.312-MiB retained capacity sensitivities,
not forecasts. At the maximum later cap, the floor remains 83 batches / 166
initial assignments, plus the already necessary separate pilot curation pair
and further confirmations. The first publication's CI lacked the documented
fontTools dependency; its failure and the narrow green correction are preserved.
The next coordinator starts one bounded later batch after this delivery checkpoint.
During receipt publication, owner main `7f40d40` retired one unrelated
ぶらぶら illustration and its scene entry. The original source freeze is not
rewritten: the pilot ledger pins the exact two before/after manifest changes
and their source commit. The audit accepts only those recorded image/scene
differences, never overrides kanji or word metadata, and still rejects mismatched
hashes. The actual integrated tree passes 343 Python tests and fresh non-skipped
Android content/glyph checks. N1 teaching, full readings and stroke geometry
remain byte-identical to the accepted pilot; the native evidence is inherited
with that boundary, not claimed rerun against the unrelated scene retirement.

### Earlier pilot preparation and gate history

The following preserves the earlier five-support-word checkpoint and its
then-undelivered reading prerequisite as historical evidence, not current
blockers or current support counts.

The frozen [12-character pilot](n1-sources/pilot-membership.json) is
**幹・氏・扱・乃・凹・凸・矛・鷹・彗・漱・栞・莉**. Its assignments deliberately
mix existing-compound reuse, bound forms, primary-reading identity risks,
many/source-only readings, grade-9/name-use classification, the source's maximum
stroke count and four system-font-fallback characters. These are inspection
assignments, not findings about modern frequency or usable name readings.
Split the pilot further if its complete evidence becomes too large.

The [810 declared candidate pairs](n1-sources/baseline-word-candidates.json)
cover 757 baseline word articles and 490 missing characters. They are
**unverified candidates**, not established support mappings or required new
article counts. Inspect exact spellings, primary readings, full dictionary
families and restrictions before reuse; search kana-headed articles as well.
Activated links and reciprocal pairs must cover reused articles too.

The [font inventory](n1-sources/font-coverage.json) independently reproduces all
40 characters absent from all three bundled kanji-font cmaps at Android
`2bc0234bffcb3c4a0cbafde80367d24d2638a93a`. Its pending native dispositions
describe the immutable source freeze, not current progress. The separate
[native inspection](n1-reviews/pilot-native-acceptance.md) now records all
40 characters in all four production font-family choices on an API-35 emulator,
with seven visually inspected screenshots and 160 passing glyph/raster probes.
No missing or materially misleading glyph was established in that environment.
This is not phone acceptance or a passing navigation/drawing smoke test.

The [mutable pilot ledger](n1-sources/pilot-progress.json) now records all
**12 cards as drafted, none review-closed**. Twelve pinned stroke files were
generated without geometry edits; all counts match the frozen metadata.
Fourteen reciprocal pairs span eight reused and five new word articles,
including the kana-headed でこぼこ and うがい articles. Existing primary readings,
levels, titles and exclusions are preserved. In particular, 凹む remains
**へこむ**, and the separate くぼむ example is not linked as though it shared
that identity. New support articles are **乃至・鷹・彗星・栞・茉莉花**; no word
JLPT level is inferred from a character's N1 membership.

The [40-family lexical packet](n1-sources/pilot-jmdict.xml) preserves complete
selected JMdict entries, not only chosen glosses. Its
[selection](n1-sources/pilot-lexical-selection.json) and
[inspection record](n1-sources/pilot-external-evidence.json) document restrictions
and lookup limits. Eleven additional complete comparison families and five
broad-label families are preserved in
[comparison](n1-sources/pilot-comparisons-jmdict.xml) and
[label](n1-sources/pilot-label-jmdict.xml) packets. All **56 families** were
inspected by the author and supplied in full to both initial reviewers. The older suffix -うじ is
illustrated from an inspected Japanese dictionary and contrasted with modern
し. Kanjipedia's returned character-page headings independently establish the
written boundaries of 漱ぐ くちすすぐ and 漱ぐ すすぐ; blank word-page
extractions are explicitly not counted as inspected definitions. An attempted
radical-number inference from an image filename was removed after inspection of
the actual glyph. Historical analysis is not inferred from that image.

All **47 metadata readings** have draft dispositions and explicit table rows.
Fifteen remain qualified source-only entries, without manufactured compounds
or personal-name readings. Direct exclusions on new support articles protect
their overlapping alternative/book/bird/flower labels; baseline exclusions
remain untouched. Both initial reviewers found these text safeguards defensible;
the reading-prompt acceptance gate below remains unmet.

The ledger records the source-order offered-key projection for all twelve
characters against the actual Android reading adapter and queue implementation.
氏's うじ/-うじ entries collapse to one offered stem; uncommon/source-only
readings elsewhere are **not** filtered by article prose. Twelve source-only
keys remain within the **41 projected offered keys**, including 扱 ソウ/キュウ,
彗 エ/ケイ, 栞 カン and 莉 ライ/レイ. The ledger enumerates every one.
Both reviewers identify the same prompt-suitability gap: recognition metadata
does not itself justify asking learners these source-only readings. In 漱,
the first-three cap retains unestablished くちそそぐ while omitting supported
すすぐ. The [reconciliation](n1-reviews/pilot-reconciliation.json) therefore
requires the narrow [issue-#1 prerequisite](https://github.com/stop-cran/learning-japanese/issues/1):
preserve full dictionary metadata while transporting an explicitly approved
prompt subset through the importer, storage, adapter and actual queue.
An intentionally empty approved kind must not silently fall back to all readings.
No companion feature is implemented here, and current prompting is **not accepted**.
No metadata was silently dropped or reordered to alter the quiz.

The draft has five new support articles for twelve characters, not a forecast
of the entire expansion. With a 12-character pilot and later batches capped
at 15, the planning floor becomes **83 total batches / 166 initial reviewer
assignments**, before necessary splits or confirmations. The [recalibration](n1-sources/pilot-recalibration.json) now records actual
pilot bytes and conditional capacity sensitivities: 5, 512 or 1,228 total new
support words give approximately 47.014, 47.908 or 49.171 MiB retained at the
pilot's mean card/stroke/manifest sizes. These are not lexical forecasts or
upper bounds; future reuse corrections, larger cards and further support are
unknown. Smaller review packets increase the 83-batch/166-initial-review floor.
No defensible elapsed-time or credit promise follows from the observed process
times. Neither these measurements nor the font inspection authorize full rollout.

Two initial reviewers now cover every pilot card, all five new support articles
and changed passages in eight reused articles at the same frozen teaching
snapshot, `6855b42fa2c4e4cae6fd01a2697d10ee42011abb`.
The original [Claude Opus 5.5](n1-reviews/pilot-initial-claude.md) and
[GPT-6.1 Sol](n1-reviews/pilot-initial-gpt.md) reports assess correctness,
scoped coverage and **textual** phone comprehensibility. Actual requested models
`claude-opus-5.5` and `gpt-6.1-sol` are confirmed by execution events and usage,
not inferred from Auto. Processes did not overlap; observed tool calls were also
serial. Every supplied packet/range was returned in full after LF normalization.
This transport audit is not proof of comprehension or native-speaker review.

Neither initial review established a teaching-text correctness defect.
Claude's reverse-exclusion hypothesis was withdrawn in a bounded
[original-session confirmation](n1-reviews/pilot-confirmation-claude.md)
after inspecting supplied pinned app code and actual passing JVM tests:
one-sided exclusions already operate symmetrically. No redundant baseline
exclusions or optional teaching expansions were added. Both reports'
source-only reading concerns are one shared unresolved prerequisite, not
unique discoveries credited by differing severity or report section.

The [review/execution audit](n1-reviews/pilot-review-and-jvm-audit.json)
also retains actual XML results: **RealContentTest 3, WordsTest 22 and
RareHanTest 1**, all passing with **zero skips**. Both module-relative content
paths resolve to this dedicated content worktree. These are actual JVM
import/quiz/rare-code-point checks, not native glyph or phone acceptance.

The first attempt to capture the installed CLI's `--help` was permission-denied
before execution. That historical receipt is unchanged. The parent subsequently
supplied successful installed `copilot --help` and `copilot help config`
captures in the external control inputs. They document `--model`,
`--session-id`, `--available-tools` and named GPT/Claude models, resolving catalog
discovery; the independent reviews above subsequently executed successfully.
Claude's first review had one transient transport failure retried by the CLI;
it did not substitute another model. Original reports and observed read limits
remain preserved rather than rewritten as author consensus.

## Reproduction and next work

From this dedicated content worktree, with the approved downloads in the
external control input directory and the clean pinned sibling Android tree:

```powershell
python -X utf8 -B tools\freeze_n1_sources.py --inputs C:\Users\stop-\n1-kanji-workspace\control\inputs --android C:\Users\stop-\n1-kanji-workspace\kanji-cards-android --check
```

The authoring helper requires PyYAML and fontTools. It verifies all source
hashes, exact baseline counts, membership, reading workloads, candidate-pair
counts and font cmaps. Without `--check`, it only creates missing identical
freeze outputs and refuses to replace different evidence. It does not download,
rewrite cards, choose teaching readings or certify linguistic correctness.
Contributor evidence and tools remain excluded from downloadable runtime ZIPs.

The lexical packet is reproducible with the frozen dictionary:

```powershell
python -X utf8 -B tools\extract_n1_jmdict.py --input C:\Users\stop-\n1-kanji-workspace\control\inputs\n1-implementation-JMdict_e.gz --selection docs\n1-sources\pilot-lexical-selection.json --output docs\n1-sources\pilot-jmdict.xml --check
```

The extractor verifies the frozen compressed hash, preserves every selected
family in full with expanded entity descriptions, and refuses different existing
output. It is not a linguistic review. Repeat with
`pilot-comparison-selection.json` / `pilot-comparisons-jmdict.xml` and
`pilot-label-selection.json` / `pilot-label-jmdict.xml` for the additional packets.

The complete draft has a separate reproducible mechanical audit, now historical:

```powershell
python -X utf8 -B tools\audit_n1_pilot.py
```

That command reproduced the pilot draft snapshot only. It is pilot-bounded (see
the note before "Pilot" above) and fails on a later `main`: it rebuilds the
manifest without the published `reading/` catalog, so it reports
`Manifest is stale`, and later batches changed the baseline metadata it
compares. Do not use it as a current gate. Its recorded outputs below remain
the pilot evidence.

It compares every baseline card/word metadata record and original stroke hash,
all unrelated baseline manifest entries, exact pilot additions, every source
metadata reading/table row, actual source-order key projections, all activated
baseline candidate pairs, all selected reciprocal pairs and manifest freshness.
It does not establish semantic correctness, execute Kotlin, inspect native
fonts or approve a source-only quiz key. The
[draft audit output](n1-sources/pilot-draft-audit.json) and
[execution receipt](n1-sources/execution-003.json) preserve this checkpoint.

**Blocked at the same independently reviewed but unaccepted pilot.**
The [native gate record](n1-reviews/pilot-native-acceptance.md) preserves two
API-35 emulator-host access violations, a corrected test-helper scroll failure,
and an API-29 alternative's reported 16-MiB runtime-heap OOM before activity
launch. None is a passing selection/session/article/Back or drawing receipt;
the emulator failures are not attributed to an unproven app/content defect.
All-40 font inspection and the conditional estimate are now durable.
Resume only when the narrow issue-#1 reading compatibility prerequisite and
a stable supported native acceptance environment are available; real-phone
acceptance remains separate and outstanding. Preserve the existing review
reports and teaching snapshot. Do not start later batches or push this
unaccepted draft branch.
