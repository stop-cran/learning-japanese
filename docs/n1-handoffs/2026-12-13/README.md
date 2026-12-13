# N1 kanji takeover handoff after B240 (2026-12-13)

N1 authoring stopped after B240 at the owner's request: B240 was to be finished and published in full, no later batch
started, and everything needed to continue from another PC saved in the repository, its releases and its issues. This
folder is that record. It is not a publication, a review approval or a waiver of any step of the batch pipeline.

Nothing under `coordinator/` and nothing in the bundle or zips of the
[`n1-handoff-inputs-20261213` release](https://github.com/stop-cran/learning-japanese/releases/tag/n1-handoff-inputs-20261213)
is accepted content. Successful extraction, a matching hash or an applying patch does not make any of it accepted.
Where this README and an older note disagree, the newest `batch-N-progress.json` and its publication receipts win,
then this README, then the [2026-11-25 handoff](../2026-11-25/README.md).

## State at writing

| Item | Value |
| --- | --- |
| Main | `3b14e83e8dd4070e13c9cfccaa85434edc33ba15`, the archived B240 issue checkpoint, [CI 49159130746](https://github.com/stop-cran/learning-japanese/actions/runs/49159130746) succeeded. The commit that adds this folder touches only `docs/` and `.github/`. **Fetch main and diff it against `3b14e83e` before planning.** |
| Last batch | B240 (勺 and 只, taught through 一勺 and 只今 as recognition-only cards). Content `793e507aa8212a36f3a60a0db933f03651f1bf93`, [CI 49152386127](https://github.com/stop-cran/learning-japanese/actions/runs/49152386127), contentVersion `695d362adbef3ffd`. Receipt `d40365ae84a7ec9a5471701597e21306ff92a965`, [CI 49153186797](https://github.com/stop-cran/learning-japanese/actions/runs/49153186797). Checkpoint [#60 comment 7679629880](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7679629880), archived in `docs/n1-reviews/batch-240-publication/checkpoint-review/`. All three commits are signed by `stop-cran` and verified by GitHub. |
| Delivered | 1,203 of the 1,228 frozen additions have cards: 1,197 N1 and the six N2 placements 保 案 派 第 策 結. This session took over at B170's 728 and published B171 to B240 (70 batches, 475 additions). `batch-240-progress.json` keeps `overallN1TaskComplete: false`. |
| Remaining | 25 rows, all KANJIDIC2 grade 9 (name use); no Jōyō row remains. Every one is held, deferred or set aside by a ledger record: see "Held rows" and [`held-rows.json`](held-rows.json). |
| Card totals at `3b14e83e` | 2,193 files under `kanji/`; 1,202 with `jlpt: 1`. The [frozen-scope](../../n1-authoring-notes.md#frozen-scope) expectation of 2,213 / 1,233 predates the six N2 placements and other intervening changes; reconcile it explicitly at the end (see "Open items"). |
| In progress | Nothing. No B241 draft, research packet, membership file or stroke file exists. |
| Running | Nothing. The writer session, its review children and the coordinator are idle, with no scheduled automation. |
| Pinned dictionary | `docs/n1-sources/continuation-20261201-inputs.json`: JMdict sha256 `b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417`, 10,626,434 bytes. The only known copy is now a release asset (see "Non-Git inputs"). |

## Held rows

The 25 rows below have no card and no open draft. For each row, [`held-rows.json`](held-rows.json) quotes the latest
ledger record that gives its specific reason (file and JSON pointer given there). Later ledgers sometimes restate a hold
without new reasoning, for example B206 for 侃 and 侑 and B211's list of earlier deferrals. The grouping is a reading aid
written for this handoff, not a ledger decision.

| Primary blocker | Rows (source row / record with the reason) |
| --- | --- |
| No written form containing the kanji in the pinned JMdict | 崚 289 / B207, 彪 335 / B208, 晟 501 / B212, 舜 915 / B229, 赳 1054 / B234 |
| Every usable spelling needs a constituent outside the frozen roster | 侃 42 / B204 (諤), 侑 44 / B204 (觴), 嵯 293 / B207 (峨), 怜 355 / B209 (悧), 滉 640 / B218 (瀁), 瑚 708 / B220 (珊), 絢 839 / B226 (爛), 茄 929 / B229 (蕃) |
| Only archaic, rare-kanji, untagged, search-only or specialist support | 晏 500 / B212, 燿 678 / B219, 瑛 709 / B221, 甫 717 / B221, 皐 732 / B222, 禎 775 / B223, 稔 783 / B224, 諄 1021 / B233 |
| A quiz reading collision or ambiguity | 悌 364 / B209, 晨 502 / B212, 槻 574 / B215, 耶 880 / B239 |

The grouping is approximate: 槻 also needs 欅 for 槻欅, 侃 also has the rare 侃直, and 耶 also lacks usable support.
No waiver, out-of-roster constituent, rare-form exception or scope removal has been granted for any row. The owner
decides how each row can move, in [#94](https://github.com/stop-cran/learning-japanese/issues/94). The routes that
earlier batches discussed (none approved for these rows) are:

- grant a named out-of-roster constituent, which then needs its own card and review (for 悌, adding 孝 for 孝悌 is such
  a grant and must not happen silently);
- accept a qualified archaic, rare or untagged support word by a new, dated owner policy decision. The closest precedent,
  [#60 comment 7112026459](https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7112026459), only made
  the `news2` and `spec2` tags qualify; it does not cover archaic, rare-form or untagged support;
- a recognition-only card (no reading questions), as B239 and B240 used for 綜 綸 耀 聡 勺 只. It avoids reading
  collisions but still needs a support word, so it does not help the first group;
- a newer JMdict pin with a new pin record, if a later release adds a usable form (never substitute a file silently);
- remove the row from the mission scope, which also changes the final expected counts.

The 2026-11-25 handoff listed eleven rows as blocked; all eleven are still in the table. 悌 is the "source
exception" row: its B209 record preserves a genuine reading rather than labelling it wrong, and it moves only with a
supported mechanism for reverse word-reading ambiguity or an approved constituent decision.

## Open items

Status labels come from fresh checks at `3b14e83e` unless marked otherwise.

| Item | Status | Where |
| --- | --- | --- |
| Final whole-set reconciliation: membership, source and stroke provenance, reading dispositions, reciprocal links, quiz findings, review coverage, documentation and releases at the final SHA | Open; not run at `3b14e83e` | [#95](https://github.com/stop-cran/learning-japanese/issues/95), under [#60](https://github.com/stop-cran/learning-japanese/issues/60). The coordinator's `historical-bindings/reconcile_n1_support.py` (in `coordinator/n1-b240-coordinator-audit-sources.zip`) covered the full 2,200-pair navigation union on an earlier snapshot; legacy limits (53 ledger schemas needing reference tracing, 35 strict rationale formats) were recorded, not resolved. |
| Android rare-glyph fonts: 13 code points on 22 earlier cards missing from the bundled fonts and `RareHanTest` | Open, owner decision; not claimed complete | [stop-cran/kanji-cards-android#147](https://github.com/stop-cran/kanji-cards-android/issues/147). `docs/n1-sources/font-coverage.json` also keeps `nativeInspection: pending` for targets 侑 崚 晏 晟 晨, which are held rows. |
| Words → Reading offers documented alternate readings as wrong answers (including the B204 比叡山 / ひえいさん case that led to teaching 叡 through 叡知) | Open | [#70](https://github.com/stop-cran/learning-japanese/issues/70) |
| Typing near-synonyms without a word card (栄耀, 翠玉, 緋色) | Open | [#93](https://github.com/stop-cran/learning-japanese/issues/93); the B239 owner exception is not a content-format amendment |
| `words/鎮める.md` cites only JMdict on its `Dictionary:` line | Open (rechecked: no Digital Daijisen citation) | Identified at `301651e1`; not yet corrected; [#96](https://github.com/stop-cran/learning-japanese/issues/96) |
| B177 なぐる / 殴る Type prompt mismatch (row 433); a one-line cue candidate was exercised on the B206 base | Open per the coordinator inventory; not rechecked here | Later reviewed maintenance decision; [#96](https://github.com/stop-cran/learning-japanese/issues/96) |
| Composition explanations missing on 合唱 啓発 喚起 喪失 嗣子 | Resolved at `549483ef` (2026-12-06, "Explain composition in five N1 support word cards") | Do not redo |
| Historical second-example and citation repair chain: 33 ordered patches over 411 articles, of which 406 variants are unaccepted; only IDs 212 to 224 have supported two-width visual exposure (13 pairs, 26 images) | Open, unaccepted. The first proposed review tranches, H001 (five articles) and H002 (six), are text and source review proposals that need rebinding to current main; the plan restricts new visual-evidence attempts until a route is authorized | `coordinator/n1-b240-coordinator-unaccepted-wip.zip`; root `n1-historical-second-example-drafts-rollup-v1-8c9644c2.json`, corrected by `n1-historical-visual-exposure-erratum-v2.json` (sha256 `facd46ab…`); tranches and restrictions in [`historical-411-rebind/integration-plan.json`](../../n1-reviews/historical-411-rebind/integration-plan.json); [#96](https://github.com/stop-cran/learning-japanese/issues/96) |
| Later proposals: combined support repairs (18 articles, six second examples, 15 dictionary footers), 精錬 context, minimal 五月 / さつき revision, 晏如 source-row 500 option | Open, unaccepted. Their raw preimages matched the B240 content commit when the coordinator checked; that shows recoverability, not acceptance | Same zip, each patch with its JSON receipt; see `coordinator/n1-b240-coordinator-portable-WIP-README.md`; [#96](https://github.com/stop-cran/learning-japanese/issues/96) |
| 通信網 news-gathering sense and Daijisen citation (post-chain candidate) | Open, unaccepted, unreviewed | `coordinator/tsuushinmou/` (receipt `9660ed1d…`, patch `850ba995…`); [#96](https://github.com/stop-cran/learning-japanese/issues/96) |

## Preservation map

### This folder

| Path | Contents |
| --- | --- |
| `README.md` | This file |
| `held-rows.json` | The 25 held rows with code point, grade, blocker group, the ledger record giving each reason, and that reason quoted |
| `local-refs.json` | Every local-only ref the writer kept (358): commit, subject, and whether the commit is in the release bundle (268) or already on main (90, recreate the name if it matters) |
| `inventory.json` | Path, bytes and SHA-256 of every file here and of each release asset |
| `android-harness/toolchain.json` | The JRE and Kotlin 2.0.21 jar hashes that the Android replay scripts assert; its absolute paths are this PC's |
| `coordinator/n1-b240-coordinator-unaccepted-wip.zip` | 762,984 bytes, sha256 `8d7f33ac69504d963b74e7b37e0cb98733d47c6a156c4d88b70c97a50ccf9a60`: the historical repair chain (102 hash-verified files), the corrected V2 erratum, the original incomplete checkpoint and the four later patches with receipts, plus an embedded manifest |
| `coordinator/n1-b240-coordinator-audit-sources.zip` | 502,079 bytes, sha256 `87ce4d429ec9f4eab9725fe94aa6973d7d9d79b33c7a607b422cda2b608b3222`: the coordinator's audit and recovery programs (Python and Kotlin) and its `n1-pending-*.json` research receipts. Historical custody, not a runnable environment; many "pending" subjects were published since |
| `coordinator/*-README.md` | The coordinator's own scope and limits notes for the two zips |
| `coordinator/tsuushinmou/` | The 通信網 candidate patch, receipt and source notes |

### Release `n1-handoff-inputs-20261213`

A prerelease on `3b14e83e`, not marked latest and not a `content-<sha>` release, so the app ignores it.
Unauthenticated downloads were checked against these hashes.

| Asset | Bytes | SHA-256 | Contents |
| --- | --- | --- | --- |
| `JMdict_e.gz` | 10,626,434 | `b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417` | The pinned dictionary, unchanged |
| `n1-writer-tools-20261213.zip` | 22,024,244 | `ee9b7e16a26018f397e97d91de20fd2d09fb8535351d2839a2eaa676a389624b` | 3,839 files: the writer's top-level `*.py`, `*.ps1` and `*.kt` scripts, `n1-inputs/` (B171 recovery files and JMdict headers, not the JMdict itself), `n1-cache/` (derived JMdict and KANJIDIC2 caches) and `b238-kanjidic-grade/kanjidic2-head.gz`, with `MANIFEST.json` |
| `n1-writer-state-20261213.zip` | 43,693,623 | `3045bdae93b2e7071cefdce94b6188d5bb3bdf6b98c8fd4abaa45fbca6df77ed` | 5,126 top-level receipts, packets, logs, drafts and small bundles from the writer's session folder, with `MANIFEST.json`. Two files of scraped dictionary pages (`b237-sources-dump*.txt`) were left out under the quoting rule |
| `n1-writer-local-history-20261213.bundle` | 6,382,122 | `48e34321696a0b742109956b923afac3d9b6715b015ff777b620845173740348` | 268 refs of signed local-only commits: private pre-resign copies of published batches, reviewed snapshots cited by closure ledgers, public-candidate and recovery refs, the B180 stash. Its 47 prerequisites are all ancestors of `3b14e83e` |
| `kanji-cards-android-core-fb79ecd8.jar` | 1,498,848 | `bd178c1a06a38d54da3d7babbefe17e67269a2fa5178e9f12c088c91480ce7a0` | The Android `core` jar built from kanji-cards-android `fb79ecd86659cbb8f6e458aee1acbe6e85cc4f20`, which the B229 to B240 replay scripts assert |

### Not preserved

- The rest of the writer's session folder (about 27.7 GB in 2,763 subfolders: render captures, per-run replay output,
  review packets, decompressed dictionaries). What each batch needed for its decision is archived under
  `docs/n1-reviews/batch-N-*`; the per-run folders are reproducible from the scripts or are superseded drafts.
- Review-session transcripts. Review receipts cite the Copilot App child sessions on this PC by id; the reports
  themselves are archived in the batch folders.
- Scraped Digital Daijisen, Weblio and Kanjipedia pages. Re-fetch a page when authoring and quote only a short clause.
- The JDK, Kotlin compiler jars and Gradle caches: install Temurin 17.0.21.1+2 and fetch Kotlin 2.0.21 from Maven Central.
- The older 2026-11-17 JMdict pin (`42bd8fbc…`, `docs/n1-sources/continuation-inputs.json`): it was not on this PC
  either. Batches since B171 use the 2026-12-01 pin.
- Credentials and signing keys.

## Taking over on another PC

1. **Clone with a short root** (`C:\lj` or similar; the deepest tracked path is long, see "Local working trees and
   publishing" in `.github/copilot-instructions.md`) and fetch `main`. Create any batch branch with `--no-track`.
2. **Get the inputs.** `gh release download n1-handoff-inputs-20261213 -R stop-cran/learning-japanese -D <dir>`, then
   compare every SHA-256 with the table above.
3. **Recreate the writer folder.** Extract both writer zips into one folder `F`; put `JMdict_e.gz` at `F\n1-inputs\`.
   The scripts read inputs relative to their own folder (for example `F / "n1-inputs" / "JMdict_e.gz"`) and the
   repository from the working directory, so run them from the worktree with
   `PYTHONPATH=F`, `N1_REPO=<worktree>`, `PYTHONIOENCODING=utf-8`, `PYTHONDONTWRITEBYTECODE=1` and
   `python -X utf8 -B`. Several also hard-code `Path.home()` locations from this PC (for example
   `scratch\realcontent-b205\kanji-cards-android` and other session ids); adapt a copy, never rerun one unchanged.
4. **Restore local history if you need it.** In the clone:
   `git fetch <dir>\n1-writer-local-history-20261213.bundle "+refs/*:refs/n1-restored/*"`. `local-refs.json` maps
   each name to its commit. Nothing restored this way is accepted for publication.
5. **Android replay.** Check out kanji-cards-android at `fb79ecd8` and either use the release jar or build
   `core/build/libs/core.jar`; the scripts assert the jar hash above, so a rebuilt jar with other bytes needs a
   disclosed re-binding.
6. **Lean checks** live in the repository at `docs/n1-handoffs/2026-11-25/code/lean/`
   (`N1_REPO=<worktree> python -X utf8 -B docs/n1-handoffs/2026-11-25/code/lean/n1_batch_tool.py lint --base <sha> --no-jmdict …`).
   Its structure-tag errors on published cards are a known disposition (B231 onward), not content defects.

### Batch pipeline as run for B229 to B240

Each script name below is the B240 version; each one imports or copies the previous batch's script, so read the chain
(`b240_check.py` → `b226_check.py` → `b214_check.py` …) before adapting it.

1. **Start and select** (`b240_start.py`, `b240_word_probe.py`, `b240_preflight.py`, `b240_pools.py`): verify the previous
   checkpoint, pick a bounded window from the held and remaining rows, and replay candidate support words through the
   native Android selectors before drafting.
2. **Author and bind evidence** (`b240_evidence.py`, `b240_lookup.py`, `b240_records.py`, `b240_ids.py`): pinned JMdict
   families, short publisher bindings, Kanjipedia ids, stroke conversion from the pinned KanjiVG inputs, membership,
   reciprocal pairs and safety decisions. Keep drafts off `main`.
3. **Gates and replays** (`b240_check.py local r<N> <sha>`, the `b240-<sha12>-*.py` replays for kanji, words, Type,
   reverse readings, previews and captures; `b240_installed.py`, `b240_editorial.py`, `b240_quote_scan.py`,
   `b240_meta_context.py`, `b240_lint_disposition.py`), plus `python tools/validate.py` and `python tools/build_manifest.py`.
4. **Blind review** (`b240_packet.py`, `b240_dispatch.py`): three serial reviewers from different model families for
   correctness, consistency and quiz safety, and comprehensibility, each a visible read-only Desktop App child; record
   the actual model, and compactions (`b240_compactions.py`).
5. **Reconcile** (`b240_writer_findings.py`, `b240_adjudicate.py`, `b240_revision.py`, `b240_selector_delta.py`,
   `b240_delta_evidence.py`, `b240_closure.py`) and repeat review rounds until no actionable finding remains.
6. **Publish** (`b240_delivery_stage.py sign|push content|receipt|checkpoint`): signed fast-forward pushes to `main` as
   `stop-cran`, then `b240_check.py verify r<N> <sha>` for the exact-SHA CI run, GitHub signature verification, the
   `content-<sha>` package release and the immutable zipball.
7. **Checkpoint** (`b240_issue_checkpoint.py`, `b240_quiz_limits.py`, `b240_article_evidence.py`,
   `b240_remaining_grade.py`, `b240_checkpoint_v*.py`, `b240_adjudicate_checkpoint.py`): the #60 comment is drafted,
      reviewed (for B240, by a consistency and a comprehensibility reviewer), posted, archived under
      `batch-N-publication/checkpoint-review/` and pushed as the batch's last commit.

## Attribution and account

JMdict and KANJIDIC2 are © James William Breen and the Electronic Dictionary Research and Development Group, used and
redistributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) following the
[EDRDG terms](https://www.edrdg.org/edrdg/licence.html); `JMdict_e.gz` is the unchanged file and the caches in the
tools zip are derived from it and KANJIDIC2. Stroke data derive from [KanjiVG](https://kanjivg.tagaini.net)
(© Ulrich Apel and contributors, CC BY-SA 3.0). Apart from the CC-licensed JMdict and KANJIDIC2 data, this folder and
the release hold no full dictionary entries: no scraped Digital Daijisen, Weblio or Kanjipedia pages.

For GitHub writes use the owner's account: set `GH_TOKEN` from `gh auth token --user stop-cran` for each command,
never store it, sign commits with the owner key whose identity matches the committer email, push fast-forward only and
never rewrite pushed history.
