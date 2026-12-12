# App archive packaging and capacity (legacy source ZIP)

The Ensō Nihongo app can import this repository's runtime content in two ways: the legacy single source ZIP that GitHub
generates for a commit, and the bounded, commit-bound [content packages](content-packages.md). This page holds the
contract for the **legacy ZIP** and the capacity history that shaped it. The [README](../README.md#app-archive-packaging)
keeps a short summary and links here; its `#app-archive-packaging` anchor is stable.

## Contract

GitHub source ZIPs omit `.github/`, `docs/` and `tools/` using `.gitattributes` `export-ignore`.
These contributor instructions, source ledgers, review evidence and tools remain available in Git,
the web interface and clones; no runtime content or manifest entry is excluded.
Use a clone rather than a source ZIP when contributing or inspecting the complete audit trail.
Raw N1 review screenshots, session transcripts and archives from batches 17–110 were pruned and
remain in Git history; see the [retention note](n1-reviews/README.md).

`python tools/check_content_budget.py` checks exportable working-tree files, including untracked
runtime additions and any non-runtime files that still ship, and rejects exclusions of the manifest
or any manifested runtime file, per-file import limits and the 20 MiB listening-task media budget.
Current apps (Android `7b547e9` or later) download the commit-bound
[content packages](content-packages.md), whose limits are enforced by
`python tools/content_packages.py check`. The single-archive guards — **18,000 entries**
(Android's legacy hard limit is **20,000**, counting directories and skipped files) and **62 MiB**
retained (the legacy [importer limit is 64 MiB](https://github.com/stop-cran/kanji-cards-android/blob/7b547e97af1ed611681a2ae58f92f34ddc352f8e/core/src/main/kotlin/io/github/stopcran/kanji/core/content/SafeZip.kt))
— now only produce warnings: beyond them, older APKs and the commit-ZIP fallback (used when a
commit has no package release) keep their last accepted content. Run with `--strict-legacy` to
make them fail again.

The same manifested content can also be delivered as bounded, commit-bound **content packages** (release
assets: `index.json` plus core/images/audio archives) that clients verify against `manifest.json` at the
pinned commit. They are transport only and do not change the manifest or this ZIP; see
[content-packages.md](content-packages.md). `python tools/content_packages.py check` builds and verifies them.
How releases are published for each commit is in
[Publication workflow](content-packages.md#publication-workflow-content-releases).

### Guard values in `tools/check_content_budget.py`

| Guard | Value | Notes |
| --- | --- | --- |
| Entries (including directories and skipped files) | 18,000 | Android's legacy hard limit is 20,000 |
| Retained bytes | 62 MiB | The legacy importer limit is 64 MiB |
| Inflated bytes | 80 MiB | Legacy app limit 100 MiB |
| Compressed bytes | 42 MiB | Legacy app download limit 48 MiB |
| Combined listening-task media | 20 MiB | A hard failure, not a warning |
| Per-file import limits | 2 MiB core, 150 KiB images, 512 KiB audio | A hard failure |

Only the last two rows and the manifest/export-ignore safety checks fail the run by default; the archive-wide guards warn
unless `--strict-legacy` is given.

### Current measurement

Two measurements of commit `af174fc` (2026-12-12, content version `3511f72ed24a6dd7`) are recorded here. They differ in
provenance, so do not compare them as if they came from the same source:

- **Verified public ZIP.** The `publication-receipt-af174fcfc0b48c219022ea667b897af77ea43b75` artifact of
  [CI run 48991765845](https://github.com/stop-cran/learning-japanese/actions/runs/48991765845) records
  `tools/verify_legacy_zip.py` downloading GitHub's ZIP for that exact commit. The manifest matched (SHA-256 `1cb2e5f6…`),
  and all 11,742 runtime hashes were verified. GitHub's ZIP keeps LF text, and its root README is the one on `main`, before
  this reorganization.
- **Local draft working tree.** `python tools/check_content_budget.py` was run on a Windows worktree of the same commit with
  the reorganized root README, not yet published. That checkout has `core.autocrlf=true`, so text files are measured with
  CRLF line endings. This is not a downloaded public ZIP. The draft also merges `a9cf4c0`, which changes only export-ignored
  `.github/` and `docs/` files, so the measured exportable tree is still `af174fc` plus the new README.

| Measure | Verified public ZIP (`af174fc`, CI run 48991765845) | Local draft working tree (`af174fc` + README reorganization, CRLF) |
| --- | --- | --- |
| Files / archive entries | 11,750 / 11,766 | 11,750 / 11,766 |
| Retained bytes reported by the legacy checker/receipt (excludes `reading/`) | 61,168,253 (about 58.3 MiB) | 61,832,261 (about 59.0 MiB) |
| Inflated bytes | 61,620,437 | 62,245,411 |
| ZIP bytes | 39,864,982 (downloaded) | 39,155,202 (local compression estimate) |
| Listening-task media bytes | 5,893,167 | 5,893,167 |
| Legacy ZIP warnings | none | none |

These are observations, not budgets: re-run the tool for current figures, and use a public-ZIP receipt when the exact
delivered size matters. The retained size is about 3.7 MiB (public ZIP) or 3.0 MiB (local) below the 62 MiB
warning guard. This legacy retained metric counts `manifest.json` plus the top-level files of the checker's fixed folder
list, which currently omits `reading/`. The three reading files (159,431 bytes at `af174fc`) are manifested and ship in the
ZIP, so they count toward the inflated and ZIP figures but not the retained figure. The root `README.md` also ships but is
not in the retained set, so editing it moves only the inflated and ZIP figures. A Windows CRLF checkout over-reads the
retained size, here by 664,008 bytes: the Git (LF) blob sizes of the same retained file set at `af174fc` sum to
61,168,253 bytes, exactly the public-ZIP figure. The [writing and review guidance](../.github/copilot-instructions.md)
records the same effect at B170.

## N1 capacity history

The N2 baseline (`7535831`) had 7,964 public ZIP entries. The
[N1 kanji-only expansion](n1-authoring-notes.md) uses
[kanjiapi.dev's 1,232-kanji community set](https://kanjiapi.dev/v1/kanji/jlpt-1):
1,228 additions to the 985-card implementation baseline. Its twelve-card pilot added
nine support word articles and reused eight. Neither the pilot nor later kanji support is an N1 vocabulary-list expansion.
The [accepted-pilot recalibration](n1-sources/pilot-accepted-recalibration.json)
measured **8,101 entries / 43,393,072 retained bytes** before publication documentation.
At the pilot's mean card/stroke/manifest sizes, full kanji coverage with 9, 921 or 1,228
total new support articles would use approximately **10,533 / 11,445 / 11,752 entries**
and **47.100 / 48.755 / 49.312 MiB retained**. These are capacity sensitivities,
not support-count forecasts, targets, upper bounds or permission to spend media budgets.
The deliberately risk-heavy pilot does not establish future compressed/inflated sizes or effort.
The pilot projected a floor of **83 batches / 166 initial review assignments** at 15 kanji per batch;
that was a planning assumption, not the subsequent batch size or the number of completed reviews.
The later owner-main scene retirement (`7f40d40`) left **8,100 entries /
43,365,235 retained bytes** in the integrated tree without changing N1 teaching.
The [publication ledger](n1-sources/pilot-publication.json) distinguishes
that integration from the original pilot/native measurement basis above.

The earlier **13,847-entry / approximately 52.4-MiB** projection combined kanji with
[3,427 N1 vocabulary rows](https://github.com/stephenmk/yomitan-jlpt-vocab/blob/b062d4e38c4bdd0950ae1d4ec55f04b176182e03/original_data/n1.csv).
That vocabulary project and other N1 sections remain deferred. Check actual combined output
incrementally against the 18,000-entry / 42-MiB compressed / 80-MiB inflated /
62-MiB retained legacy-archive warnings and the package limits.

The N1 kanji expansion has since delivered most of its frozen additions; its current counts come from the newest
`docs/n1-sources/batch-N-progress.json` ledger and publication receipts, not from the pilot figures above (see the
[N1 kanji batch rules](../.github/copilot-instructions.md#n1-kanji-batches)).

## Delivery to older Android versions

Deliver an upgraded Android APK before publishing an archive above older clients' **8,000-entry**
limit. Source publication alone does not upgrade installed apps; failed sync keeps their last accepted
offline collection. The pilot also requires curated-reading-compatible Android **`f9b59a2` or later**:
older APKs ignore its approved quiz subsets. The normally owner-signed prerequisite APK is
available to the owner; phone transfer/installation and physical-phone/general-release acceptance
remain explicitly outstanding. [Native acceptance](n1-reviews/pilot-native-single-import-acceptance.md)
is bounded API35 emulator evidence for owner testing, not phone certification.
Before publication, check the exact GitHub ZIP and every manifested file/hash as well as local budgets.

The current archive (11,766 entries in the measurement above) exceeds that 8,000-entry limit, so a client that old keeps its
last accepted content; indexed content packages are the transport that current apps use.
