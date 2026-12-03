# B192 review reconciliation

Reviewed content: `034b703d8c0d513cde00fb8c570ce0dc90f0d1ab`, `contentVersion` `b7496b976c04ba6b`; parent `d7d791421c229d36afeb7a09ccf8d4ae2c38cae6`; source base `f2aa86a007068a2a0a3c130c812955711726df15`. Initial reviews used `7f7be7b49fd1bedfcded94a8eab2bf07402a1dd4`; the three post-fix confirmations used `d7d7914`. For the last change at `034b703`, the original correctness reviewer checked the links in `kanji/諮.md` and both destination articles. [Report](reports/claude-final-links.md) · [execution receipt](reports/claude-final-links-receipt.json). Closure records do not change learner content.

Scope: ten new kanji cards, fifteen new word articles and the changed passages of thirteen reused articles. The changed-passage verdicts do not certify unrelated baseline prose. Initial reviews shared the same identified candidate and source packet, were blind to other reviewers' findings, and used three distinct verified model families. Post-fix confirmations are bounded to the actual corrections and do not constitute a new whole-batch review.

## Reviewer identity and scope

| Facet | Initial reviewer and model | Initial scope and verdict | Post-fix confirmation |
|---|---|---|---|
| Correctness and scoped coverage | Claude Sonnet 5.5, verified by the saved call receipts and runtime usage | Full 25-card sample and B192 changed passages. Initial partial report was nonserial; the serial addendum closed its listed source gaps and accepted the 謁見 exception. No actionable correctness defect remained in its final bounded scope. | The original Claude chat reviewed the eight-file delta and found no introduced defect. It reported one tool call per response, but no per-call receipt is available; serial execution for that confirmation is therefore not independently auditable. |
| Consistency and quiz safety | GPT-6.2-Sol, verified in runtime agent metadata | Full B192 article sample and cross-file evidence. Verdict: **NEEDS FIX** for five direct quiz pairs and navigation gaps in three cited locations; scoped coverage **CLEAN**. | A same-facet custom reviewer confirmed the direct exclusions, ledger agreement, and the links it inspected on `d7d7914`. Its serving model was not exposed, so it is not represented as a verified reuse of the initial model. It did not explicitly review the later `kanji/諮.md` link-only correction. |
| Comprehensibility and scoped coverage | Gemini 4 Neon, verified in runtime agent metadata | All 25 new articles and changed passages of 13 reused articles; one minor comprehensibility finding in `words/許諾.md`. | A same-facet custom reviewer confirmed the inline reading resolves that finding and found no changed-passage regression. Its serving model was not exposed, so it is not represented as a verified reuse of the initial model. |

The initial correctness, consistency and comprehensibility reports are preserved under `reports/`. The correctness initial and addendum receipts are copied byte-for-byte. The initial reviewer model families are verified; the two post-fix custom-agent confirmations do not expose their serving families. The Claude post-fix confirmation has no receipt. These provenance limits are retained rather than inferred or reconstructed.

## Article verdicts

**CLEAN** is bounded to the reviewed claims and means no actionable defect was established there; it is not exhaustive linguistic certification.

| Reviewed articles | Correctness | Scoped coverage | Comprehensibility |
|---|---|---|---|
| New kanji: 該, 誉, 誠, 諭, 諮, 諾, 謀, 謁, 謄, 謹 | CLEAN | CLEAN | CLEAN |
| New words: 該当, 名誉, 誉れ, 誠実, 誠に, 教諭, 諭す, 諮問, 諮る, 許諾, 陰謀, 謀反, 謁見, 謄本, 謹厳 | CLEAN | CLEAN | CLEAN |
| Reused article changes: kanji/厳, 反, 名, 問, 実, 当, 慎, 教, 本, 見, 許, 陰; words/ほめる | CLEAN for changed claims | CLEAN for changed passages | CLEAN for changed passages |

The quiz-safety verdict is **CLEAN for the five original direct-pair findings and their changed scope only**. This does not certify every possible quiz pool or full-corpus reachability.

## Findings and reconciliation

| Severity / facet | Finding and evidence | Remedy and disposition |
|---|---|---|
| Moderate · quiz safety · `words/誉れ.md`, `words/名.md` | The displayed “honor; renown” and “name; renown” labels can overlap because the `名` article teaches its renown sense. Existing exclusions through 評判 do not guard this pair. The initial reviewer recorded committed-corpus and focused-pool witnesses. | **Resolved.** `words/誉れ.md` now directly excludes `名`; the source audit ledger mirrors the exact list. The content contract makes a one-sided direct declaration symmetric. |
| Moderate · quiz safety · `words/誠に.md`, `words/なんとも.md` | The positive “really; very; extremely” sense of なんとも overlaps the “truly; very (formal)” label. Its separate negative sense does not make the entire label a safe distractor. | **Resolved.** `words/誠に.md` now directly excludes `なんとも`; the ledger mirrors the frontmatter. |
| Minor · quiz safety · `words/許諾.md`, `words/免許.md` | “Permission; consent” and “license; official permission” can overlap in a bare English prompt; both cards' prior 許可 edge did not protect this pair. | **Resolved.** `words/許諾.md` now directly excludes `免許`; the ledger mirrors the frontmatter. |
| Moderate · kanji quiz safety · `kanji/誠.md`, `kanji/衷.md`, `kanji/懇.md` | 衷 (“inner feelings; sincerity”) and 懇 (“cordial; sincere”) separately overlap 誠 (“sincerity; truth”) in the tested uncurated choices. The initial report recorded both directions and six tested input orders per target; these are bounded fixtures, not a whole-pool frequency result. | **Resolved.** `kanji/誠.md` directly excludes `衷` and `懇` as two distinct pairs; the ledger mirrors both. No transitive clique is asserted. |
| Minor · navigation consistency · `kanji/該.md`, `kanji/諮.md`, `words/諮る.md` | The 亥 phonetic reference and the repeated 計る/謀る spelling comparisons in the kanji and word articles left useful existing destinations unlinked. | **Resolved.** `kanji/該.md` links 亥. Both comparison passages link the measurement word 計る and the plotting reading on the 謀 kanji card. The follow-up verified `kanji/諮.md:46`, `words/計る.md:1–34` and `kanji/謀.md:1–52`. Both destinations resolve and teach the intended contrast; no further quiz or manifest review is attributed to that reviewer. |
| Minor · comprehensibility · `words/許諾.md:15` | The first collocation used unfamiliar 得る without kana; the later past form えた did not disambiguate dictionary-form える versus うる. | **Resolved.** The line now reads `許諾を得る (きょだくをえる)`, with kana at first occurrence. The comprehensibility confirmation found the reading natural and no scoped regression. |

The correctness review's initial documentation-citation observation was withdrawn after its addendum located the applicable untagged-word review route. Its 謁見 exception was accepted on the supplied pinned family evidence; no separate owner ruling was required. The narrow 謀 reading-header hold was closed in the final confirmation. No content edit was made for these points.

## Optional suggestions retained

These were not established defects and were not applied:

- `kanji/謀.md`: optionally mention the separately attested deceive/trick sense under 謀る (はかる).
- `words/教諭.md`: optionally qualify that a separate dictionary sense is marked as a suru noun, while the article correctly rejects forming the teacher-job verb from the occupation title.
- `words/謄本.md`: optionally distinguish 本 as the original/book sense.
- `kanji/慎.md`: optionally replace time-relative “now explains” wording.
- `words/諮る.md` and `words/諮問.md`: optional example/translation precision suggestions.
- `kanji/謄.md`, `words/諮問.md`, and `kanji/誠.md`: optional consistency or phrasing polish from the comprehensibility report.
- `words/諮る.md`'s 謀る link lands on a kanji reading card rather than a word card; the target has no 謀る word article, and the correctness confirmation accepted the link as appropriate.

## Mechanical evidence

- `python tools/validate.py`: **0 errors**.
- `python tools/build_manifest.py`: `166e63903015e277` at `d7d7914`; `b7496b976c04ba6b` after the final links at `034b703`.
- `python tools/audit_n1_batch.py --batch 192`: passed; 10 kanji, 15 new words, 13 changed reused articles, 27 required reciprocal pairs, 20 reading dispositions, 16 curated offered keys and 229 recorded dictionary families.
- `python -m unittest discover -s tools -p "test_*.py"`: **488 tests passed** (`Ran 488 tests in 72.719s`, `OK`). Output included a fixture duplicate-name `zipfile` warning and HTTP 429 retry messages; exit status was 0.
- `python tools/check_content_budget.py`: retained bytes `59,613,002`; no legacy archive warnings.
- `python tools/content_packages.py check --commit 034b703d8c0d513cde00fb8c570ce0dc90f0d1ab`: deterministic package check passed; 10,953 files including the manifest, 38,628,353 compressed bytes.
- The prior B192 legacy linter report on the initial candidate recorded **31 errors and 63 warnings**. The final candidate was not rechecked with that legacy linter; those diagnostics are not called green.
- No fresh render was made for the correction snapshot. The initial visual evidence is bound to the previous snapshot and is not relabeled as a current render.

## Limits

The quiz evidence is from focused or modeled pools, not exhaustive random reachability or native Android execution. No physical-phone or touch-discoverability acceptance is claimed. The comprehensibility initial report directly inspected ten bound images; the remaining captures were hash/geometry checked, and all captures are from the prior snapshot. Correctness source evidence and the unread portions of the 229-family packet retain the specific boundaries recorded in the complete reports. Source-only readings, latent/name-only cases, and the legacy linter findings remain disclosed. Exact post-fix model provenance is unavailable for the GPT/Gemini confirmation runs, and the Claude confirmation receipt is absent.

The [first publication run](https://github.com/stop-cran/learning-japanese/actions/runs/47153780598) passed validation but failed anonymous package verification; its release returned to draft. GitHub separately reported `bad_email` for `034b703`. That failed attempt is not delivery. The recovery preserves published history and uses a newly signed head with the same runtime files. Only that head's own GitHub signature, exact-commit CI, immutable ZIP and public package evidence can establish delivery.
