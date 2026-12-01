## Snapshot

`9512eb31aed1494a89c98b225f82e0ad069befb7`, base `8c66620eba69b477771927fc1e767409a4526a8e`. The ten kanji are local drafts, not delivered additions. No changes were made. **No learner-facing defect was demonstrated in the reviewed options. Generated manifest integration and one word-reading display case remain unverified.**

## Scope

Independent, blind, read-only review by GPT-6.2 Sol (`gpt-6.2-sol`). I read all 25 new articles and the actual diff and complete text of all 14 reused articles. I checked consistency, source records, navigation, counts, meaning and reading options in both forward and reverse models, and scoped coverage. General linguistic correctness and comprehensibility were not reviewed.

## Verdicts

`CLEAN` means no actionable defect was established within the reviewed scope. The article verdicts do not certify generated manifest integration or Android behavior. Entry numbers below refer to the pinned JMdict extracts.

| Article | Consistency / quiz safety | Scoped coverage | Evidence |
|---|---|---|---|
| `kanji/拐.md` | CLEAN | CLEAN | `カイ` has linked support in 誘拐; “invite” is distinct from “kidnap; take away by deception.” |
| `kanji/拒.md` | CLEAN | CLEAN | `キョ` and `こば.む` have linked support; `ゴ` stays in metadata without a practice question. The kun fallback does not reach attested `ふせぐ` in the modeled pools. |
| `kanji/拓.md` | CLEAN | CLEAN | `タク` is supported by 開拓; the `拓く ひらく` recognition row matches 2073120 s.1 and is not quizzed. |
| `kanji/拘.md` | CLEAN | CLEAN | `コウ` is supported by 拘束. The `かか.わる` row and Notes distinguish 拘る, search-only 拘わる, and こだわる (1589880 s.4; 1004480 ss.1–2). |
| `kanji/拙.md` | CLEAN | CLEAN | `セツ` is supported by 稚拙; the unselected 拙い row preserves the usually-kana qualification (1385260 ss.1–2). |
| `kanji/拠.md` | CLEAN | CLEAN | 根拠 and 証拠 support `キョ` and `コ` separately; the rare spelling 拠る is recognition-only (1168660 s.4). |
| `kanji/拳.md` | CLEAN | CLEAN | 拳銃, 拳骨 and 拳 support `ケン`, `ゲン` and `こぶし` respectively; the meaning choices do not equate fist with hand. |
| `kanji/拷.md` | CLEAN | CLEAN | 拷問 supports `ゴウ`; the outside-table `コウ` noted in the article is filtered as a voicing variant. |
| `kanji/挑.md` | CLEAN | CLEAN | Both selected readings have linked support. The attested `トウ` in Notes does not reach a wrong-answer slot in the modeled pools. |
| `kanji/据.md` | CLEAN | CLEAN | Only `す.える` is selected; the recognition rows cover 拮据 and 据わる without treating 座る as the same verb (1869190 s.1; 2868912 s.1; 2743450 s.1). |
| `words/拒む.md` | CLEAN | CLEAN | The offer and fence examples cover refusal and blocking (1232360 ss.1–2). Reachable 打ち消す “deny; negate; drown out” does not express refusing an offer or blocking entry. |
| `words/拒否.md` | CLEAN | CLEAN | Refusal/rejection, not denial of a proposition (1232410 s.1; contrast 否定, 1482990 s.1); the close comparison is excluded. |
| `words/拘束.md` | CLEAN | CLEAN | Covers detention and restriction of freedom (1279000 s.1). 制限 and 抑制 are excluded; drawable 拷問 names a different act. |
| `words/拳.md` | CLEAN | CLEAN | The fist and hand-game homographs are distinguished (1257740 s.1; 2255310 s.1). The latter’s `けん` is not a drawable wrong option. |
| `words/拳銃.md` | CLEAN | CLEAN | Handgun versus the broader firearm category (1257760 s.1; 銃 1337000 s.1); ピストル, 銃 and 鉄砲 are excluded. |
| `words/拳骨.md` | CLEAN | CLEAN | Fist/knuckles and the usually-kana qualification match 1257750 s.1; `ゲンコツ` is listed as kana-only, and 拳 is excluded in meaning practice. |
| `words/拷問.md` | CLEAN | CLEAN | Torture is distinct from pain or restraint (1285440 s.1; 苦痛 1244560 s.1). The generated `こうもん` is not an attested reading of this spelling in the supplied entry. |
| `words/挑む.md` | CLEAN | CLEAN | Opponent/task uses and the separate `戦いを挑む` construction are covered (1428230 ss.1–2; Daijisen `いど・む【挑む】` ss.1–2). Related effort labels do not mean “challenge; tackle.” |
| `words/挑戦.md` | CLEAN | CLEAN | Covers undertaking a challenge without implying success (1428240 s.1). Drawable 苦心 “painstaking effort; taking pains” describes the effort, not the attempt itself. |
| `words/据える.md` | UNVERIFIED | CLEAN | Placement and appointment are distinguished (1373480 ss.1–2; Daijisen `す・える【据える】` ss.1, 4). The open issue is distinct displayed reading choices, not the taught sense. |
| `words/根拠.md` | CLEAN | CLEAN | Grounds for a claim (1290120 s.1); 証拠, 証明 and 理由 are excluded. |
| `words/稚拙.md` | CLEAN | CLEAN | Immaturity and poor execution (1421790 s.1); 幼稚 and 下手 are excluded. Drawable 凡庸 “mediocre; unremarkable” does not assert either sense. |
| `words/証拠.md` | CLEAN | CLEAN | Evidence/proof (1351600 s.1), distinguished from establishing proof (証明, 1351680 s.1); the pair is excluded. |
| `words/誘拐.md` | CLEAN | CLEAN | Kidnapping/abduction (1541930 s.1), not simply enticing or confining someone. No direct exclusion is needed for the inspected choices. |
| `words/開拓.md` | CLEAN | CLEAN | Land development and pioneering are covered (1202830 ss.1–2). 開墾 is excluded; drawable 開放 “opening; open access” does not express either taught sense. |

**Reused edits — CLEAN / CLEAN for the changed passages only.** The added `Common words` links match the new cards: 否→拒否, 問→拷問, 戦→挑戦, 束→拘束, 根→根拠, 稚→稚拙, 証→証拠, 誘→誘拐, 銃→拳銃, 開→開拓, 骨→拳骨. The 稚 Notes addition agrees with 稚拙 (1421790 s.1). The `Synonyms and antonyms` edits in ピストル, 証明 and 銃 link existing comparisons without changing the claims or quiz metadata (`changed.txt`; 1106660, 1351680 and 1337000, each s.1). Missing reading rows in 否、開、束、問、戦 predate this diff.

## Findings

**Demonstrated defects: none.** The evidence supports these distinctions:

- **Kanji options.** I compared the actual labels and exclusions in `quiz-2.txt` and `labels-*`. The three curated meaning choices fill the modeled forward slots on each new card. None of the 11 older meaning targets with an open slot draws a new card in `reverse-meaning-1.txt`. For readings, the port filters normalized raw target readings, including unselected ones, before determining what fills open slots. In `kanji/挑.md`, `distractors: [手, 木, 北]` supplies three distinct on-reading choices in every modeled outcome; the legacy warning for `とう` lists a fallback candidate that cannot fill a slot. The `トウ` in the article’s Notes is attested in the named 字通 entry, not a bad source claim. `gate-reading_exposure-*` shows six latent collisions but none drawable in the N1, All, Starter-padded or one-holder probes. The supplied reverse-reading probes show no newly drawable attested key; 康’s name reading `こ` was already drawable.
- **Word options.** The two meaning directions share a candidate set, and ties at the cutoff are drawable. One-sided exclusions work in both directions in the model: for example, 拳銃–ピストル, 証拠–証明 and 開拓–開墾. Reading choices are separate: `かいこん` can be a wrong reading of 開拓 without making 開墾 a valid meaning distractor. I inspected the fallback and reverse labels, not just the reported 1,893 meaning and 99 reading pairs. In particular, reachable はめる “fit into; put on; entrap” and reverse 備える “equip; prepare for” are related to placement but do not express the firm placement or appointment taught in `words/据える.md` under `Meaning` and `Distinctive meaning`.
- **Navigation, provenance and counts.** All 26 required kanji↔word pairs are reciprocal in the supplied text: 15 from new kanji and 11 from reused constituent kanji. The 22 frozen reading dispositions reconcile to 15 selected and seven retained but unselected. The source extracts identify frozen KANJIDIC2 (2026-11-02), replacement JMdict (2026-12-01) and the pinned KanjiVG revision; `local-proofs.json` reports matching conversion hashes for the ten runtime strokes. The pre-publication split reconciles: **1,228 = 738 delivered** (732 N1 additions + six N2 placements) **+ 490 undelivered** (ten local drafts + 480 not started). The modeled draft pools report 1,738 kanji, 5,354 words and 4,267 reading-eligible words; those are not delivery counts. The metadata scan’s `字通` hit at `kanji/挑.md:45` is a linked dictionary name, not missing learner vocabulary. The Notes-mention warnings likewise do not establish quiz exposure.

**Consequential claims still unverified:**

- **Manifest integration — batch-wide.** `format.txt` requires the generated `manifest.json`; the packet inventory does not include that artifact or its relevant diff. Pool counts, reciprocal source links and reported stroke hashes do not establish that the generated manifest contains the 25 additions, 14 updated records and ten stroke associations with the expected quiz fields. Inspect the generated artifact before treating integration as verified.
- **Distinct reading choices — `words/据える.md`.** `gate-word_quiz-6.txt`, under the `すえる` reading quiz, lists two corpus slots and both 勧める and 進める as providers of the same visible `すすめる` key. That establishes individual reachability, not that both can occupy the same draw. Verify deduplication by displayed reading in `ReadingOptions.build` or a captured draw. The extract does not demonstrate a duplicate-option defect.

## Optional

Make the legacy reading audit report only candidates that can fill an open slot, so an attested but unreachable form such as 挑 `とう` does not appear to be a learner-facing collision.

## Limits

The review used supplied pinned XML, external-entry observations, article extracts and modeled quiz outputs. I did not independently recompute packet hashes or run the app. A fresh fetch of the cited Daijisen 拳骨 page was unavailable, so no live dictionary verification is claimed. The reverse kanji probes are scoped, the final kanji reading fill is an upper-bound model, and the printed 挑む corpus tier is abbreviated. No native-speaker, device or Android acceptance is claimed; Android #147 remains separate.
