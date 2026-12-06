Read-only boundary review of the historical 411 rebind and integration plan. Candidate: 54817cc22635f95480476021db782e8e55a66f08. Base: 3398a58a79234a051469db7815b20ff11969074c. Verdict: no must-fix findings. This review does not accept the 411 cards, either visually or linguistically. Model: Auto mode; the underlying model was not exposed.

MUST-FIX
None found.

OPTIONAL IMPROVEMENTS
1. The 38 readability flags are inherited, not introduced. The plan and matrix describe the 38 flags as observations on the frozen drafts and give them priority as readabilityFlagged (37, plus 啓発 among the successors). All 38 articles fail in the same way at baseline, which is the originals and current main, and newFailureArticles is 0. Saying so would keep reviewers from treating the flags as defects introduced by the drafts.
2. The 通信網 post-chain candidate is not hash-bound. The plan correctly says the optional 通信網 patch is outside the chain and needs its own review and acceptance. However, the public record has no hash for it. The private artifacts exist in the historical files root:
   - n1-tsuushinmou-post-chain-v1-receipt-32498175.json: SHA-256 9660ed1d04b9e8c0d12ea9582c7a1aa5a3766b18df4dffc8940b0ca0702ae260, 7250 bytes, status "Separate private post-chain content candidate; unreviewed, unrendered, unintegrated and unpublished"
   - n1-tsuushinmou-post-chain-v1/words/通信網.md: SHA-256 05af36963b8433860c8f33013960833110d9c37f1839133553973551b9ff345c, 2179 bytes
   Either bind these hashes or state that the next writer must rebind them.
3. The bucket name outsideChainSuccessor can mislead. 通信網 (id 337) is in the frozen chain as attribution_or_placement in pack-018. Only its extra post-chain draft is outside the chain. A note or a clearer name would help.
4. In five-successors.json, the phrase "same frozen citation intents" is true, but the Daijisen link host changed from weblio to kotobank, and the JMdict URL form also changed. Saying so explicitly would be clearer.
5. Erratum V2 (facd46ab…) is in the 08539ac5 files root, not in the coordinator root. Its hash is verified. The erratum itself contains private paths, but the public plan does not.

WHAT I VERIFIED (read-only in-memory Python and git; no generator or rebind scripts run)
- Diff: the worktree HEAD is the candidate, with a clean status. The commit's only parent is the base. It adds exactly five files under docs/n1-reviews/historical-411-rebind/: .gitattributes, current-main-matrix.json, five-successors.json, integration-plan.json and review-queue.json. No other paths changed, and the manifest.json blob is identical at base and candidate, so manifest and runtime paths are unchanged. All five blob SHA-256 hashes match review-snapshot.json.
- Line endings: integration-plan.json and .gitattributes are CRLF; the other three files are LF. With `* -text`, this matches the post-b203-composition-closure convention.
- Signatures: Git reports `G` for the candidate, signed by stop-cran with key 9D94B9D311BD26A7, and for the chain 549483ef, 39765d9 and 3398a58.
- I read integration-plan.json and five-successors.json completely. I parsed current-main-matrix.json and review-queue.json fully but did not dump them.
- 411 bindings, all passing:
  - IDs 001–411 are sequential.
  - Raw before and after preview texts hash to originalSha256 and frozenCandidateSha256.
  - Originals equal the Git blobs at 8c9644c2.
  - currentMainSha256 equals the blobs at both base and candidate.
  - 406 articles are current main equal to the original; 5 are accepted successors.
  - Front matter is unchanged from original to frozen and from original to current. I checked both raw text and validate.py semantics: BOM stripped, CRLF converted to LF, and the header between `---` lines.
  - publicationCredit is false everywhere.
  - Rollup d2295f15… and its finalCandidateArticles, including stage order, agree. The input index agrees, with 114 second examples.
- Visual metadata only (no images opened):
  - Only IDs 212–224 are bothViewportsReportedExposed.
  - The 26 supportedHistoricalCaptures (13 pairs at widths 1280 and 390) equal current-exposed-views-212-227.json, and their page and candidate hashes match render-index.
  - Erratum V2 agrees and omits 225–227.
- 89 stage bindings: 33 receipts, 33 patches and 23 specs, in rollup order. All on-disk SHA-256 hashes and byte counts match. Each receipt contains its patch hash and spec hash. The stages are 23 citation_or_semantic, 9 second_examples and 1 primary_senses.
- Queue: it covers 406 unique articles, which is the 411 minus the 5 successors. Buckets are H001 5, H002 6, semantic 2, 通信網 1, readabilityFlagged 37, newSecondExample 112 and citationOrPrimarySense 243. Hashes and dispositions match the matrix, the priority derivation reproduces, and otherQueue totals 395.
- Authority hashes: input-index, render-index, layout-results, readability-baseline, scorecard, exposed-views, erratum and pack-009 receipt all match. The private matrix is 90cb1942…, 634235 bytes. The scorecard shows completionGatePassed false. contentVersion is e07236a3d68896a4.
- Source rows: source-index.json is a top-level list of 1232 rows, 1228 pending and 4 baseline-preserved. At base:
  - 1037 rows are pending with an N1 article.
  - 6 rows are pending with an N2 article.
  - 185 rows are pending with no article.
  - 4 rows are baseline-preserved N1.
  This matches the plan's "1043 of 1228", "185 remaining" and "four pre-existing", and the post-b203-composition-progress.json values (deliveredAdditions 1043, newSourceRows 0, sourceRowCredit 0). "2122 link pairs" appears only under notIncluded, and I did not re-audit it.
- Five successors: in the frozen chain, these five articles differed from the originals only in the Dictionary citation line. In current main, their Meaning, Synonyms, title and reading, and front matter are byte-equal to the frozen versions. Their sense numbers and Daijisen attribution are retained.
  - Current-main hashes equal the blobs at 549483ef and at 39765d9.
  - 549483ef changed only manifest.json and these five words; 39765d9 changed only docs.
  - The post-b203 acceptance is accepted for snapshot 549483ef with no unresolved findings and explicitly does not accept the 411 cards. Reconciliation has no findings.
  - I did not re-review their Japanese.
- Plan boundaries confirmed as written:
  - one sequential writer
  - an immutable 33-patch chain that is never applied wholesale
  - protected identities and metadata
  - no credit for source rows or publication
  - proportional blind review
  - real rubric and render evidence
  - no new image attempts or viewers
  - signed fast-forward delivery by stop-cran, with CI, ZIP and runtime hash checks
- Privacy: none of the five committed files contains local paths, user names, session IDs, raw transcripts, dictionary pages or images. "kotobank" appears only in artifact filenames, and the .png entries are capture filenames only.

LIMITS
- This was a full machine scan, not a linguistic or teaching reading of the 411 drafts.
- I did not open, copy or view any images.
- I did not verify GitHub-side signature state, CI or remote branch state.
- I cannot prove that any permission dialog was exercised; I had no access denials.
- Python and Git checks write nothing to the repository. I deleted my one session-local temp file.