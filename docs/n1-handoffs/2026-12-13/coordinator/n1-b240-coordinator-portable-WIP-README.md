# Coordinator WIP custody at the B240 stop boundary

These are preserved proposals, not accepted runtime changes. Stop after B240;
do not apply these patches or begin B241 without a new instruction.

## Published boundary

- B240 content: `793e507aa8212a36f3a60a0db933f03651f1bf93`.
- B240 delivery receipt: `d40365ae84a7ec9a5471701597e21306ff92a965`.
- B240 issue checkpoint:
  <https://github.com/stop-cran/learning-japanese/issues/60#issuecomment-7679629880>.
- Physical frozen-addition membership at the content commit is 1,203/1,228:
  1,197 N1 plus six retained N2; 25 are absent. This is not final N1 acceptance.
- Absent rows: 侃侑崚嵯彪怜悌晏晟晨槻滉燿瑚瑛甫皐禎稔絢耶舜茄諄赳.

## Historical repair chain

`n1-historical-second-example-drafts-rollup-v1-8c9644c2.json` is the custody
root. All 102 distinct files recursively named by its `{file, sha256}` objects
were present and hash-verified on 2026-12-13. They total 3,137,007 bytes and
include all 33 ordered patches, patch receipts, specifications and inventories.
The preparation base is public commit
`8c9644c276fef74938f5bfc3c056181ee19c94db`.

The frozen chain changes 411 historical articles. Five variants were later
retired by published maintenance; the other 406 were not accepted at the last
coordinator audit. This is an old snapshot, not a fresh current-tree acceptance
count. Reconcile each preimage and intervening published changes before review
or application. Never apply the entire old chain blindly.

The original author checkpoint is incomplete. Its visual counts are corrected
by `n1-historical-visual-exposure-erratum-v2.json`, whose SHA-256 is
`facd46ab9fdfa22abce1d0ce66a8373072ab2d065a52570efd8d5154a3346bda`.
Only IDs 212-224 at both widths have supported retained exposure in that
corrected immediate result: 13 article pairs / 26 images. Earlier cumulative
claims remain withdrawn. Layout records and existing screenshots do not prove
visual inspection. The old 3.7/5 scorecard did not meet its completion gate.
Source-policy, linguistic, visual and independent-review acceptance are open.

## Separate later proposals

Each patch is accompanied by its original JSON receipt:

1. `n1-later-combined-support-repairs-6c241ca3.patch`: six second translated
   examples and 15 dictionary footers across 18 articles. This supersedes its
   three constituent patches; do not apply both.
2. `n1-h001-216-seiren-context-6c241ca3.patch`: optional contextual wording for
   精錬, without an unsupported frequency/usefulness ranking. It is separate
   from the 18-article patch and does not approve the historical repair chain.
3. `n1-optional-may-satsuki-6c241ca3-minimal.patch`: preferred minimal 五月
   revision. It supersedes the unsuffixed broader patch, preserves question
   metadata and does not approve 皐 or introduce a さつき answer donor.
4. `n1-anjo-private-source500-6c241ca3-v2.patch`: unaccepted 晏/晏如 recovery
   option, not an override of the source-row deferral.

All 18 combined-patch original raw preimages, the minimal 五月 preimage and
the released 精錬 preimage still match the exact B240 content commit. That is
recoverability evidence only, not current validation or editorial approval.
Read the receipts for the original bases, input/output hashes and scope.
Preserve actual line endings and use exact-preimage guards.

## Outstanding work-item coverage

Keep the 25 missing rows, source holds and owner decisions in issue #60.
Do not silently expand the roster, transfer priority across spellings or waive
dictionary requirements. The 悌 support idea must not silently add out-of-roster
孝. Preserve the row-specific decisions for later takeover.

Keep final whole-set membership, provenance, reading dispositions, review
coverage and release reconciliation open. Reading-selector residuals are
tracked separately in content issue #70. Typing near-synonym exceptions are
tracked separately in content issue #93; the B239 owner exception is not a
blanket content-format amendment. Android/font/handset acceptance remains
separate in `stop-cran/kanji-cards-android` issue #147.

Old B219 recovery and B220 conditional overlays are historical backups:
those batches were subsequently published. Do not restart or reapply them.
The recovery writer was clean at public B228 and has no separate WIP.

## Portability limits

The preserved receipts intentionally retain original provenance, including
old absolute paths and local toolchain references. Those paths are historical
context, not instructions or portable dependencies. The patches and public
base commits permit reconstruction without this chat; replay still requires
fresh validation and the appropriate source/review inputs. This bundle does
not copy credentials, signing keys, package/tool caches or chat transcripts.
Do not infer acceptance from successful reconstruction or checksum equality.
