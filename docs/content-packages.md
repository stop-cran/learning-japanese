# Content packages (index version 1)

Content packages are an alternative transport for the same runtime content that `manifest.json` lists and the
legacy monolithic ZIP delivers ([App archive packaging](app-archive-packaging.md)). They split that
content into a few bounded ZIP archives plus an `index.json`, published as GitHub Release assets. Packages are
**transport only**: they have no learner-facing meaning, no section or availability semantics, and a client may
activate content only when it has the complete package set for one commit.

`manifest.json`, its hash rules and the legacy ZIP are unchanged. Publishing releases and any budget-guard
change belong to [#69](https://github.com/stop-cran/learning-japanese/issues/69); this document is the format
contract from [#68](https://github.com/stop-cran/learning-japanese/issues/68).

The builder, verifier and reference consumer are in [`tools/content_packages.py`](../tools/content_packages.py);
tests are in [`tools/test_content_packages.py`](../tools/test_content_packages.py).

## Trust model

An index cannot be committed into the commit it describes: committing it would change the commit SHA it names.
Release assets and tags are also mutable. Version 1 therefore anchors trust in data that is immutable at the commit:

1. The client resolves the content commit `C` (a full 40-hex SHA) exactly as it does today for the legacy ZIP.
2. It fetches `manifest.json` **pinned to `C`**, for example
   `https://raw.githubusercontent.com/stop-cran/learning-japanese/<C>/manifest.json`. This is the trust anchor.
   (The plain contents API refuses files over 1 MB; `manifest.json` is already close, so use raw content.)
3. It downloads `index.json` and the archives from the release for `C`. They are **untrusted**: the index is
   bounded metadata used to find and size downloads, and the archive hashes in it are transport checks.
4. It accepts the set only if all checks in [Acceptance](#acceptance) pass. The decisive checks compare every
   extracted file with the `manifest.json` hash at `C` and require the packages to cover that manifest exactly.

A replaced or tampered release asset can therefore only cause rejection, never different accepted content. The
index does not need to be committed and is not regenerated in contributors' trees, so there is no second
stale-file gate besides `manifest.json`.

Discovery is outside this format: the index carries archive **file names**, not URLs. #69 publishes the set for
`C` as release `content-C` (full lowercase SHA), so the assets are at
`https://github.com/stop-cran/learning-japanese/releases/download/content-C/<name>`. The release holds `index.json`
plus exactly the archives it names. A 404 for `index.json` means the set is not published yet. See
[Publication workflow](#publication-workflow-content-releases). The client must still check `source.commit == C`.

## Two kinds of hash

| Hash | Over | Used for |
|---|---|---|
| `packages[].sha256` | exact archive bytes | transport check of a downloaded asset |
| `packages[].files[].sha256` | exact file bytes as packaged (the git blob at `C`) | transport/inventory check |
| `source.manifestSha256` | exact `manifest.json` bytes at `C` | binding the index to the trusted manifest |
| `manifest.json` entries | **manifest rule**: text sections hash bytes with CRLF replaced by LF; binary sections hash raw bytes ([tools/build_manifest.py](../tools/build_manifest.py)) | **trust**: accepting each extracted file |

Packages contain the exact committed blobs, so a text file committed with CRLF stays CRLF in its package; its
index hash covers those bytes and its manifest hash covers the LF form. Consumers recompute both from the actual
extracted bytes; they never trust a hash value copied from the index.

## Package kinds

Each manifest section maps to one kind. `manifest.json` itself is always in a `core` package.

| Kind | Manifest sections (folders) | Manifest hash rule | ZIP compression |
|---|---|---|---|
| `core` | `files` (kanji, words, articles, strokes, counters, grammar), `scenes`, `listening`, `curriculum`, `listeningTasks` (listening-tasks), `reading`, plus `manifest.json` | LF | deflate, level 9 |
| `images` | `images`, `listeningTaskImages` (task-images), `readingImages` (reading-images) | raw | stored |
| `audio` | `audio`, `listeningTaskAudio` (task-audio) | raw | stored |

References between files (a card's `image:`, a scene's image, a listening file's audio) resolve against the union
of all packages, exactly as against the legacy ZIP; packaging adds no new reference rules. The builder refuses a
manifest section it does not know: a new section needs a generator update that classifies it. A consumer that
meets an unknown section accepts its files in any kind but requires a raw (exact-byte) hash match.

A kind is split into numbered shards (`core-01`, `core-02`, ...) when it would exceed a per-package limit. Shard
boundaries are only a size artefact and may move between commits.

## Index schema

`index.json` is UTF-8 JSON with these exact fields. Unknown or missing fields, duplicate object keys and non-finite
numbers are rejected. The builder writes it with sorted keys and one-space indentation, ending in a newline.

```text
{
  "format": "learning-japanese-content-packages",
  "indexVersion": 1,
  "generator": {"name": "tools/content_packages.py", "version": 1, "zlib": "1.3.1"},   # informational
  "source": {
    "repository": "stop-cran/learning-japanese",          # OWNER/NAME
    "commit": "<40 lowercase hex>",                       # must equal the commit C the client resolved
    "contentVersion": "<manifest.json contentVersion>",
    "manifestSha256": "<sha256 of the exact manifest.json bytes at C>",
    "manifestBytes": <length of those bytes>
  },
  "packages": [                                           # 1 to 64 packages, all required
    {
      "id": "core-01",                                    # <kind>-NN, NN from 01 to 99, unique
      "kind": "core",                                     # core | images | audio
      "archive": "core-01-<sha256[:16]>.zip",             # asset file name, exactly <id>-<first 16 hex of sha256>.zip
      "sha256": "<sha256 of the exact archive bytes>",
      "compressedBytes": <archive length>,
      "inflatedBytes": <sum of files[].bytes>,
      "entryCount": <len(files)>,
      "files": [{"path": "kanji/日.md", "sha256": "<exact bytes>", "bytes": <length>}, ...]
    }
  ]
}
```

`generator` must have a string `name` and integer `version`; its other fields are informational. A consumer rejects
any other `format` or `indexVersion`; a later incompatible format gets a new `indexVersion`.

## Limits

These are hard limits for index version 1. The builder never produces anything beyond them and consumers reject it.
Declared sizes in the index are hints for planning downloads; consumers enforce the limits on actual bytes.

| Scope | Limit |
|---|---|
| `index.json` | 24 MiB |
| `manifest.json` | 16 MiB (its own per-file limit, although it ships in a core package) |
| Packages per set / per kind | 64 / 99 |
| Per package | 8,000 entries, 40 MiB inflated, 40 MiB compressed |
| Per set | 100,000 entries, 512 MiB inflated, 512 MiB compressed |
| Per file | core 2 MiB (except `manifest.json`, above), images 150 KiB, audio 512 KiB |
| Path | 255 UTF-8 bytes |

A file over its per-file limit fails the build; it must be shrunk or the contract revised.

The `index.json` and `manifest.json` limits leave room for 100,000 entries at up to about 250 and 167 bytes per entry.
In December 2026 the averages were about 150 and 93 bytes (1,533,290 and 951,445 bytes for 10,173 entries). Unusually
long paths could hit these limits before the entry limit; the builder then fails rather than writing a set its own
verifier rejects.

Only individual packages and the whole snapshot are bounded. The set totals (512 MiB compressed, 512 MiB inflated,
100,000 entries) deliberately exceed the legacy single-archive ceilings (64 MiB retained, 48 MiB compressed,
20,000 entries in the Android importer), so content can grow past them by adding shards. The legacy ZIP's guard
(`tools/check_content_budget.py`) only warns when content outgrows it: APKs older than Android `7b547e9` and the
commit-ZIP fallback then keep their last accepted content. These package limits are the hard gate.

## Paths

Every archive entry and inventory path is either `manifest.json` or exactly `folder/name`, where:

- `folder` matches `[a-z][a-z0-9-]*`;
- `name` is not empty, `.` or `..`, does not end in `.`, has no leading or trailing whitespace, and contains no
  control character or any of `\ : * ? " < > |`;
- the whole path is NFC-normalized and at most 255 UTF-8 bytes.

Paths must be unique across the whole set, also after case folding and NFC normalization. ZIP files have no
directory entries.

## Archives

Archives are ordinary ZIP files: entries sorted by path, timestamp 1980-01-01 00:00:00, Unix mode 0644, no extra
fields, no encryption. `core` is deflated at level 9; `images` and `audio` are stored because the media is already
compressed. Consumers accept only stored or deflated entries.

The builder reads git blobs at the requested commit (`git ls-tree` and `git cat-file`), not the working tree, so
the checkout's line-ending settings do not matter. It also refuses a stale `manifest.json` (a committed blob that
does not match its manifest hash), symlinks and missing files. Building the same commit twice produces identical
bytes. Stored media archives are identical on every platform; deflated `core` bytes depend on the zlib build, which
the index records in `generator.zlib`. Consumers never rely on reproducing archive bytes, and the inventory (paths,
file hashes, sizes) is platform-independent.

## Acceptance

A consumer accepts a package set for commit `C` only when all of the following hold. The reference implementation is
`verify_package_set` in `tools/content_packages.py`.

1. `index.json` is at most 24 MiB, strict JSON and structurally valid as above, including all limits, unique ids,
   unique archive names derived from the archive hash, `entryCount == len(files)`, `inflatedBytes` equal to the sum of
   file sizes, valid and unique paths.
2. `source.repository` and `source.commit` equal the repository and `C`; `manifestBytes` and `manifestSha256` match the
   trusted `manifest.json`; `contentVersion` equals the manifest's `contentVersion`.
3. The union of all inventories equals the manifest's paths plus `manifest.json`: nothing missing, nothing extra, no
   path twice. Each path is in the kind its manifest section maps to.
4. For every archive: its actual length equals `compressedBytes` and is within the limit, and its sha256 matches. Its
   entries equal its inventory exactly; each entry's ZIP header size equals the listed size, and the consumer reads at
   most the listed size plus one byte, so a forged header cannot inflate past the limits. Each entry's size and exact
   sha256 match the inventory.
5. The packaged `manifest.json` is byte-identical to the trusted one, and every other file's manifest-rule hash
   matches its `manifest.json` entry.

There is no partial activation. If any check fails, the consumer keeps its last accepted collection and may fall back to
the legacy ZIP for `C`. A consumer that does not support `indexVersion` 1 (or a later one) should use the legacy ZIP.

## Publication workflow (content releases)

Indexed clients use the commit-bound packages; the source ZIP remains available to older
clients within their import limits. After the `validate` job passes on a push to `main`, the `publish-packages`
job of [`validate.yml`](../.github/workflows/validate.yml) does the following for that exact commit `C`:

1. Downloads GitHub's zipball of `C` and checks it with `tools/verify_legacy_zip.py`, the maintained copy of the
   batch-112 verifier. Unsafe paths, per-file or media limit violations, and name or hash mismatches stop publication. Aggregate legacy ZIP limits produce warnings.
2. Builds the [#68](https://github.com/stop-cran/learning-japanese/issues/68) package index and archives
   from the Git blobs of `C` (`tools/content_packages.py build`).
3. Runs `tools/publish_content_release.py`. It uploads the assets to a **draft** release tagged `content-C`,
   downloads them back through the API and verifies them, publishes the release, checks that the tag resolves to `C`,
   then downloads the public assets anonymously and verifies them again. If that last check fails it returns the
   release to draft and fails the run. Clients therefore never see a release with missing or unverified assets.
4. Uploads `publication-receipt.json`, which holds the legacy ZIP receipt keys plus a `packages` record (tag, release,
   index digest and every asset's name, SHA-256, size and ID), as the workflow artifact
   `publication-receipt-C`. `tools/n1_record_publication.py` accepts it and still accepts legacy ZIP-only receipts.

Release assets are untrusted transport and the index is not committed. The trust anchor is `manifest.json` at `C`,
fetched commit-pinned. The index must name `C`, that manifest's SHA-256 and its content version, and each archive must
match the index and every extracted file must match the manifest. A changed or replaced asset can therefore only be
rejected. A rerun for a commit whose release is already published downloads and verifies the existing assets and never
modifies them. A rebuild with different bytes is reported (`bytesEqualLocalBuild: false`) but not uploaded, and an
invalid published release fails the run for manual repair. A leftover draft from a failed run is deleted and rebuilt.

Only the publishing job has `contents: write`. Its checkout does not keep the token, and pull requests run only the
read-only `tools/content_packages.py check` (two identical rebuilds, then verification). Every push to `main`, including
documentation-only commits, gets its own `content-C` release, so a client resolving `main` to `C` always finds
`releases/download/content-C/index.json`. That release appears only after CI finishes (minutes after the push) and
not at all if publication fails, so a client must treat a missing release as "not yet available" and keep its current
content or use the legacy ZIP. Releases are created by `github-actions[bot]` from the owner-signed commit on `main`; nobody
creates `content-*` tags or releases by hand. Repository settings can additionally enable GitHub's immutable releases.
Keep reporting the legacy ZIP measurements for clients that still depend on that transport
(see [App archive packaging](app-archive-packaging.md)).

## Tools

```text
python tools/content_packages.py build  [--commit REV] [--repository OWNER/NAME] --out DIR   # DIR must be empty
python tools/content_packages.py verify --dir DIR [--commit REV] [--repository OWNER/NAME]
python tools/content_packages.py check  [--commit REV]   # build twice, compare bytes, verify, print sizes
```

`--commit` defaults to `HEAD` and `--repository` to `stop-cran/learning-japanese`. `build` writes only `index.json` and
the archives into `DIR`. `verify` checks a directory of downloaded assets against `manifest.json` at the commit. CI runs
`check` on every change.

Python API: `build_from_git(root, rev, repository)` returns `(index, {archive name: bytes})`; `write_output(out, index,
archives)` writes them; `parse_index(index_bytes)` validates an index structurally; `verify_archive(package, data)` checks
one archive against its index entry; `verify_package_set(index_bytes, commit=, manifest_bytes=, read_archive=,
repository=)` performs the full acceptance check and returns `{path: bytes}`. All failures raise `PackageError`.

## Consumer fixture

[`content-packages/fixture-v1/`](content-packages/fixture-v1/) is a small valid set built from a temporary repository:
`index.json`, three archives, the trusted `manifest.json` and `source.json` (the repository and commit to verify against).
It includes a CRLF text file and cross-package references. Tests verify that it still passes acceptance and matches a
fresh build. To regenerate it after a format change, run `python tools/test_content_packages.py --write-fixture`. Its
files are marked `-text` in `.gitattributes`, so checkouts keep the exact bytes.

## Current size

At commit `74cecafa` (`contentVersion` `f48bb363357e2a64`), `check` produced four packages with 10,174 files and
37,592,781 compressed bytes in total: `core-01` (8,000 files), `core-02` (1,493 files), `images-01` (517 files,
14.4 MB) and `audio-01` (164 files, 9.7 MB). These numbers are an observation, not a budget.
