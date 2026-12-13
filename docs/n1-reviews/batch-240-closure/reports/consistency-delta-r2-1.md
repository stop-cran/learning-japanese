Snapshot: 3854bd0e0c965b4deebee32a37d5f38088763315
Model: GPT-6.1 Sol (`gpt-6.1-sol`).

## Result

**E1: RESOLVED for the supplied finite Type-harness evidence. No new actionable consistency/quiz-safety or scoped-coverage findings.** The five revised article scopes are CLEAN on both facets; the ten unchanged scopes carry forward CLEAN/CLEAN. This is a read-only delta review, not final project or device acceptance.

The report, snapshot and ablation bind to r2, tree 6945edc10d52b8ea955a509f273fa306c70a9bb4, manifest SHA-256 d1549d09172a01bcb6e5a164ca60dc0d00f506e9fd86b19f958070919e4aa30d and contentVersion 0197a290c5b05d58. The base remains bd649f2008fc9d48be8883d065ffb434cf2656df. I inspected the supplied files; I did not execute any commands, tests, validation, hashing, scripts or Git, edit anything, consult other reviewers, or publish externally.

## E1 reconciliation and KanaOnly behavior

The new retained ablation fixes precisely the defect I identified. `b240_type_ablation.py`, read together with the full r2 `type-v2.py` it rewrites, changes the control from the two new targets to the exact eight retained cards and removes only `typing_alternatives: [只今]` from each. The new word cards and every other field remain present. The wrapper asserts one matching declaration per ablated card, adds the seven previously missing ただいま probes, and asserts equality for all cases outside the sixteen expected grade changes. The underlying wrapper binds normalized word inputs to manifest hashes and records stage inputs/results. This is a legitimate declaration ablation rather than a historical-base comparison; it need not remove the two new words to answer E1.

I read the full r2 ablation report and both complete 71-case stdout files. They show exactly:

| Input on each of 今, 現在, さっき, 先程, すぐに, 早速, まもなく and 直 | Without retained declarations | Installed |
|---|---|---|
| `只今` | Wrong | Alternative, matched 只今 |
| `ただいま` | Wrong, no match | KanaOnly, matched 只今 |

All other 55 cases are unchanged, including target exact/kana cases, sampled reverse rejections, the three deliberate non-exceptions 直ちに/もうすぐ/今に, and the four prior controls. The original 64-case target-control stdout files remain identical across their two stages; that still is not an ablation of the retained change, but it no longer has to serve that purpose because the new retained ablation does.

**KanaOnly for ただいま is acceptable here.** The authored alternative is the written word 只今; recognizing its reading is partial recall of that accepted alternative, not full recall of the original target spelling. This is consistent with the supplied rule that typing only an alternative's reading remains partial recall rather than a correct answer. It is not `Exact` or `Alternative`, does not create reciprocal/transitive declarations, and is correctly matched to 只今 rather than pretending ただいま is the reading of 現在, 早速 or the other targets. The kana-primary nature of さっき/すぐに/まもなく does not turn the different input ただいま into their exact answer. I am judging the recorded grade semantics; UI wording and scheduling consequences of KanaOnly were not tested by me and remain outside this clearance.

Confidence in E1 disposition: high for the inspected wrapper logic and supplied observed outputs. The original r1 evidence defect is resolved by supplemental evidence, not withdrawn as an invalid finding. I did not read or rely on the optional r1 rerun or interrupted attempt.

## Per-path verdicts

CLEAN means no actionable defect found in the assigned article/passages and direct interactions, not exhaustive linguistic or application certification. Coverage includes justified recognition/source-only dispositions, not a requirement to ask every reading.

| Path | Consistency / quiz-safety | Scoped coverage | Delta basis |
|---|---|---|---|
| `kanji/勺.md` | CLEAN | CLEAN | Revised formation and outdated-spelling statements checked against the supplied source text/family. |
| `kanji/只.md` | CLEAN | CLEAN | Revised gloss, シ examples and slang wording agree with the families, publisher extracts and ledger. |
| `words/一勺.md` | CLEAN | CLEAN | Revised contraction explanation, sense ordering, title readings, 一杓 reading and citations are mutually consistent. |
| `words/只今.md` | CLEAN | CLEAN | Reformatted Type explanation retains all eight accepting and three non-accepting directions, with correct readings/links. |
| `words/ただ.md` | CLEAN | CLEAN | Expanded spellings and sense-local preferences agree with JMdict 1538900 and 只's collision explanation. |
| `kanji/一.md` | CLEAN | CLEAN | Carry forward r1; bound byte-identical scope, supplied full text reread. |
| `kanji/今.md` | CLEAN | CLEAN | Carry forward r1; bound byte-identical scope, supplied full text reread. |
| `words/さっき.md` | CLEAN | CLEAN | Carry forward r1; unchanged declaration and explanation, now supported by the corrected ablation. |
| `words/すぐに.md` | CLEAN | CLEAN | Carry forward r1; same basis. |
| `words/まもなく.md` | CLEAN | CLEAN | Carry forward r1; same basis. |
| `words/今.md` | CLEAN | CLEAN | Carry forward r1; same basis. |
| `words/先程.md` | CLEAN | CLEAN | Carry forward r1; same basis. |
| `words/早速.md` | CLEAN | CLEAN | Carry forward r1; same basis. |
| `words/現在.md` | CLEAN | CLEAN | Carry forward r1; same basis. |
| `words/直.md` | CLEAN | CLEAN | Carry forward r1; same basis. |

## Changed-passage checks

**勺:** “a ladle with something scooped into it” matches the now-complete Shinjigen paragraph, 物をすくい入れたひしゃくの形. It remains an attributed formation account rather than an invented stroke mnemonic. The added warning about 夕 is supported by JMdict 1324100's outdated-kanji flag. That family's せき reading is restricted to 勺; the article does not extend it to 夕. Existing navigation to 夕, 汲む, 席 and 一勺 is unchanged. No reading/meaning quiz field changes result.

**只:** The 只管 gloss now explicitly says ひたすら, rare spelling, read as a whole word. Complete JMdict 1010530 supports that treatment. Replacing it as a シ example with archaic 只今 しこん removes a misleading association in the r1 row that my earlier CLEAN verdict did not flag. The revised row distinguishes source-only シ from the actual 只今 card's ただいま, so it does not claim that the new word card supplies シ practice. JMdict 1880250 supplies the separate archaic entry, and the 字通 extract 【只今】しこん supplies the current-time/Li Bai context. JMdict 2135780 supplies しかんたざ for the other source-only example. The ledger now cites exactly 2135780 and 1880250 for シ; its explanation and revised rejected-candidate reasons place 1010530 in Meaning and origin instead. Metadata contains all three IDs, and the article already cites the corresponding 只今 publisher source. “Colloquially” matches 俗に more closely than “jokingly”; the modern-shape wordplay remains explicitly separate from etymology.

The introductory phrase “its checked words have no word card here” is immediately qualified by “the 只今 word card teaches the reading ただいま instead.” Read as the stated source-only reading disposition, it does not assert that the 只今 written identity is absent. I do not consider this an actionable navigation/allocation contradiction.

**一勺:** “lists another sense ... first” describes observed dictionary ordering without inferring an unsupported age ranking. The supplied 一勺 extract gives いっせき, the historical title/date examples and 一杓(イッシャク), supporting the separation between the scoop sense and the active volume title. The added title evidence explicitly supplies 空華集くうげしゅう and the novel 雁 read がん with its 1911–1913 date. The two new Dictionary links target these title entries, not an alleged new 一勺 entry in Digital Daijisen. The negative-heading claim stays bounded to the named sites and check date.

The k/s/t/p statement is qualified by “often,” names the contraction environment instead of implying every next sound triggers it, and contrasts 一合 いちごう. It agrees with the directly interacting retained 一 note and the word's いっしゃく reading. The 一斗 example and both component links are retained correctly. None of these prose additions changes the active title, readings, tags, exclusions or Type behavior.

**只今:** The four bullets preserve the same sense grouping and correct relative word links: 今/現在, さっき/先程, すぐに/早速, まもなく/直. Added readings いま, げんざい, さきほど, さっそく, じき, ただちに and いまに agree with the supplied article identities or screen. Directionality, the greeting-based reverse rejection, and the non-interchangeability caution survive the split. The three non-exceptions still depend on the complete shown clue, not origin tags. No title/tag/declaration changed. My r1 assessment that all eleven meaning exclusions can be conservative overlap safeguards without making all eleven Type alternatives still holds.

**ただ:** Complete family 1538900 lists 只, 唯, 徒 and 但 as rare spellings; sense 2 says esp. 只 when written with kanji and sense 5 says esp. 但. The revised sentence preserves “not an absolute spelling boundary.” Its Dictionary reference already includes senses 1–2 and 4–5, and the 只 link still reaches the intended kanji article. This strengthens consistency with the existing 只 note about rare 但/徒 spellings of ただ; it does not add either spelling as a typed correct answer or reading donor.

## Runtime, scope and gate reconciliation

The exact r1→r2 article diff contains only the five scopes above, and all their front-matter quiz fields are unchanged. The ten carried-forward scopes are identified as byte-identical in `09-revision-bindings.json`; their displayed text and prior hashes agree with my r1 record. The four reciprocal pairs remain 勺–一勺, 一–一勺, 只–只今 and 今–只今. No prose correction activates シ, シャク or ただ as a new kanji reading question. The corrected シ source IDs are source allocation, not an additional active word reading. Thus the delta introduces no newly shown quiz prompt, option or accepted spelling beyond the already-reviewed r1 declarations.

The supplied r2 lint disposition repeats the schema-versus-dated-checker conflict, with the same eleven structure-tag errors and current-validator zero-error result. The revised complete formation paragraphs continue to support pictograph for 勺 and compound for 只. I retain the non-content-defect disposition, while preserving the actual fact that lean lint exits 1; I do not call all gates green. The claimed r2 link, budget, selector/reverse/pair/rare output equivalence was supplied in the assignment; I did not inspect those separate r2 outputs anew or execute them. The added title URLs' support was checked in the local title-evidence extract, not by treating HTTP 200 as linguistic proof.

Recognition-only allocation, eleven/two word exclusions, inherited 竜/錯 controls, rejected candidates and bounded screen limits remain as reviewed in r1. The updated publisher evidence still explicitly discloses that the narrower preselection screen does not reproduce the historical 但/徒 rows. No unavailable or zero-selected reading case is newly counted as a pass. No unrelated retained-card or checker repair is required by this delta.

## New actionable findings and optional suggestions

New actionable findings: **none**. E1 is resolved as above; no remaining article remedy is requested by this facet.

Optional suggestions: none needed for this delta. Do not broaden the batch solely to revise inherited reading-collision controls or the dated lean checker.

## Exact material read in this delta recheck

All paths below are relative to F = `<writer-files>`.

Read in the required order, in full (line 1 through EOF unless ranges are stated):

- `b240-3854bd0e0c96-blind\shared-read-list.json`.
- In that blind folder: `01-snapshot.json`; `02-articles-01.txt`, `02-articles-02.txt`, `02-articles-03.txt`, `02-articles-04.txt`, `02-articles-05.txt`; `03-retained.diff`; `04-declarations.json`; `05-relevant-families-01.xml`; `05-relevant-families-02.xml`; `06-publisher-evidence.json` at 1–300, 301–600, 601–900 and 901–EOF (last request 901–1220); `08-article-delta.diff`; `09-revision-bindings.json`.
- `b240-3854bd0e0c96-type-retained-ablation-r2\report.json`; `installed-stdout.tsv`; `without-retained-declarations-stdout.tsv`, each full. Each stdout has 71 cases plus its summary, all reviewed rather than sampled.
- `b240-3854bd0e0c96-type-r2\installed-stdout.tsv` and `without-target-declarations-stdout.tsv`, each full: 64 cases plus summary each.
- `b240-l1-lint-disposition-r2.json`, full.

Then supplementary full reads: `b240_type_ablation.py`, `b240-r2-title-evidence.json`, and `b240-3854bd0e0c96-type-v2.py`. I read these scripts as evidence only and did not run them.

The r1 report's already-disclosed reads and limitations remain the basis for unchanged behavior; I did not reread other reviewers' reports. No r2 Type installed/control JSON hash maps, binary jars, underlying Kotlin harness/source, raw remote source responses, native selector outputs, gate logs, local-link outputs, package outputs, device rendering or full source-ledger files outside the blind projections were newly inspected. I did not recompute the supplied diff/blob/manifest hashes. The wrapper and output review support the finite ablation finding, not independent execution authenticity, exhaustive prompt uniqueness or arbitrary semantic substitutability. Android UI feedback, importer/database/scheduler behavior, stroke animation and fonts remain UNVERIFIED. No new blocker was found within the requested consistency/quiz-safety and scoped-coverage delta.