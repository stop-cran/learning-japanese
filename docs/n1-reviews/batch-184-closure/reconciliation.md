# B184 reconciliation

Snapshot: initial `f06d8352310f72560222583d65a901f83af8e2b9`; corrected
`85448de30b4b49a757693caa64d70ce62ac7fa6c`, committed content only.

Scope: ten new kanji (硫 碑 礁 祉 祥 禅 禍 租 秩 称), seventeen new word
articles and seventeen reused articles' B184 changes. Three blind initial
facets and original-reviewer confirmations used the same identified snapshots
and shared article/source access. Verified request, dispatch and response
models agree: Claude Sonnet 5.5 correctness; GPT-6.2 Sol consistency/quiz safety;
Grok 4.7 comprehensibility. Each includes scoped coverage. Disjoint assignments
do not support a general model ranking.

Verdicts: **correctness CLEAN; consistency/quiz safety CLEAN; scoped coverage
CLEAN; comprehensibility CLEAN** for the bounded reviewed changes. The original
confirmation reports use CLEAN, PASS or accept; their text is preserved rather
than edited into this summary's vocabulary. No actionable defect or
consequential unresolved claim remains in scope. This is not exhaustive
linguistic, future-pool, native-speaker or device certification.

## Findings and dispositions

| Original observation | Disposition | Evidence and bounded outcome |
|---|---|---|
| Claude F1: imposed-tax sense of 課税 supposedly unsupported | **Withdrawn** | Actual Seisenban clause `また、割り当てた租税` and the existing 課税 article support it. The valid teaching remains, with a direct citation. The reviewer acknowledged that relying on the shorter JMdict gloss was too narrow. |
| Claude F2: unconfirmed expectation that bare 碑/いしぶみ should be labelled literary or uncommon | **Optional**, with the original partial-resolution wording retained | JMdict 1702990 establishes readings and the ひ spelling restriction. Actual page 1 of the university-hosted PDF attests `碑（いしぶみ）を読む`. The article explicitly disclaims frequency inference. No relative-frequency claim needs certification and no unsupported rarity label was added. |
| Claude F3: 禍根 translation allegedly contradicts “source of trouble” | **Resolved** as clarity polish; original defect premise **withdrawn** | The reviewer conceded that “root of the conflict” was acceptable. The revised `禍根を断つために話し合った。` removes the contested relation and translates “We talked in order to eliminate the source of trouble.” JMdict 1194410 supports the noun. |
| Claude F4, GPT optional, Grok F3: 禅 “gloss below” points the wrong way | **Resolved** | The note now points to the Readings table by name. These are shared observations, not distinct discoveries. |
| Claude F5 and Grok source-only limits | **Resolved within supplied evidence** | Twenty-one short actual source records establish the outside-table headers and historical glosses. Author-fetch timestamps and result hashes are retained. They do not become independent reviewer fetches. All three reviewers examined the revised text and source evidence. |
| GPT F1: 秩序/体系 meaning collision | **Resolved** | Direct exclusion added. Actual initial/corrected full-pool hits were 6→0 and 29→0 in the two directions; both partial cases were 100→0. JMdict 1422520 and 1409390 support the overlap under the displayed labels. |
| GPT F2: 名称/題名 and 名称/地名 meaning collisions | **Resolved** | Direct pairs suppress the ambiguous displayed name/title labels. Three tightly coupled naming pairs (氏名, 名字, 題) were also checked and excluded directly, not transitively. Every corrected full/partial hit is zero. Full-pool absence alone was not used for 題; both original partial cases reproduce. |
| GPT F3 and Grok F1: special 硫黄 used as 黄/オウ example | **Resolved** | The オウ row uses verified 黄金/おうごん, JMdict 1181860. Native こがね is a separate family, 2839304. 硫黄 remains linked only as a whole-word Common words item. No nonexistent 黄金 article/link was manufactured. |
| GPT F4: missing substantive comparison links | **Resolved** | 秩序 links 制度 and 方法; 称 links ordinary 上げる with its kana. No invented 称げる model is introduced. |
| GPT consequential limit: lexical 禅/せん versus generated wrong answer | **Resolved, bounded** | Actual Daijisen and Seisenban noun entries are headed ぜん; Seisenban includes historical succession under that headword. JMdict 1396420 and 禅譲/ぜんじょう 1802290 agree with the taught lexical use. Character セン alone does not establish a separate lexical answer. GPT explicitly accepted grading in scope while retaining the limit that these sources do not prove universal historical absence. The generated mutation is not hidden or falsely claimed undrawable. |
| Grok F2: 石文 lacks reading/restriction aid | **Resolved** | The word now gives 石文 (いしぶみ), and explicitly restricts ひ to 碑, matching complete family 1702990. This learner-aid finding is distinct from Claude's unsupported frequency expectation. |
| Grok F4 and Claude O4: 禍 “shared-spelling reuse” jargon | **Resolved** | The note explains archaic 禍/曲/まが versus musical 曲/きょく. The ledger also separates 2261020 as contrast rather than evidence for わざわい/1295080. |
| Grok F5: 租 rental branch and unglossed readings | **Resolved** | “Tax; renting” explains paid borrowing and contrasts ordinary housing rent 家賃 (やちん); みつぎ and ちんがり are glossed. Kanjipedia's `金銭をはらって借りる` is borrowing, not lending. Fresh kanji-choice checks reflect the changed title. |

## Optional items and source boundaries

Claude O1 (福祉/ふくち rarity), O3 (発祥 “beginning”) and O5 (repeated metadata
phrasing) remain **optional**, not demonstrated defects. JMdict recognizes
ふくち without establishing a frequency ranking. Claude O2's shoal concern is
**resolved** by Seisenban's actual 浅瀬 definition and “broader dictionary
usage”; it is not misattributed to Daijisen.

Grok's 発祥 “asks” mismatch and kana for 坐礁, 坐禅 and 賞賛 are **resolved**.
The extra オウ comparison sentence, 発祥する lesson, 祥 death-anniversary sense
and paragraph-density rewrite remain **optional**. They are unnecessary for the
selected senses and practical scope. Source-only character glosses remain
distinct from modern lexical spellings and selected quiz keys.

## Process and execution evidence

All reviewer **processes** ran serially. Initial reports contain 70/162/83
responses (Claude/GPT/Grok). Every initial reviewer received all 27 new articles
fully. **The initial Claude run violated tool seriality:** three simultaneous
web requests were denied. Its original trace remains failed/noncompliant;
neither the closure nor the receipt calls that run tool-serial.

The original Claude session then performed a **complete serial correctness
re-check**, not merely a diff confirmation. All 27 new and 17 reused articles,
the complete 225-family evidence, eleven comparison articles, exact diff and
short source evidence were returned. That replay and GPT/Grok confirmations
were each verified at one request per response and at most one active call.
They used the original sessions with view only, not expanded permissions.

Confirmation responses were **23/107/116**, with **0/0/17** unsuccessful calls.
Grok's failures requested ranges beyond EOF; no supplied local file was
inaccessible. Full content or joined exact returned ranges independently
establish complete required delivery: **22 common payloads** for each reviewer
and **all 95 confirmation payloads** for GPT. Raw logs remain in the session;
public traces retain model identities, timings, report hashes, ranges and
failures without private runtime instructions or complete proprietary pages.
Exact return coverage is not proof of comprehension.

## Corrected tree and bounded checks

The correction commit has fifteen learner changes and five derived/source
changes, all twenty staged paths verified byte-for-byte. Exactly three selector
headers changed: 租's title and 名称/秩序 exclusions. Therefore earlier selector
equality was **not** claimed.

Fresh corrected checks cover:

- 32 direct word pairs, 12,800 full-pool and 6,400 partial-pool draws.
- Six new pairs against the actual initial candidate, 2,400 full-pool and 2,400
  partial draws; all corrected forbidden hits zero.
- 29 kanji pairs, 87 partial checks/17,400 before-after draws, and 33 full-pool
  targets/3,300 draws.
- Ten reverse meaning prompts and forty reading cases; no newly exposed
  non-name or name-only collision.
- Seventeen word-reading targets/1,700 draws and one unchanged reverse check,
  bound to the committed manifest and all 5,523 word files.
- All 47 meaning targets, including every new word and direct-pair counterpart,
  4,700 additional draws and 2,601 unfiltered labels with complete target
  membership. GPT inspected actual labels, including promoted fallback choices.

The earlier two-state sulfur probe (14 cases/1,400 draws) is retained, not
relabelled as freshly executed. Current reading-exposure and reading-option
diagnostics pass in their named pools. Two latent nondrawable inventory readings
remain explicit. These are source-bound Python ports, not native execution or
guarantees for arbitrary future pools.

Structure and exact-base batch audit pass. New-article lint is clean;
**nine inherited errors and 72 warnings** remain, and the raw exit-1 report is
retained. Manifest `5fd984f40c9ba46b` has 10,650 verified runtime hashes.
Four deterministic local packages have 10,651 paths including the manifest.
Immutable GitHub ZIP and public-release checks remain separate publication
gates. Legacy ZIP aggregates warn only; package, per-file, task-media and
export-safety limits remain hard.

The batch retains 26 frozen reading rows, eleven selected card-scoped keys,
35 reciprocal support mappings, stable identities and sourced levels. No new
word receives a guessed JLPT level. No checked RareHan codepoint occurs in the
27 new articles. User-directed Android font additions remain ordered after all
N1 authoring and final reconciliation; no phone/native-speaker/whole-set Android
acceptance is claimed here.

At acceptance, **858/1228 additions remain delivered on main and 370 absent**.
These ten accepted local candidates are not counted as delivered until exact
publication and its durable receipt are verified.
