**B222 checkpoint v2 consistency review: CLEAN.** C1, C2 and both optional suggestions are resolved. No new actionable finding or regression in the changed sentences. Actual model: **GPT-6.1 Sol (`gpt-6.1-sol`)**.

Reviewed draft SHA-256: `e385eab67f22ce1b6ec90ef2a74d0c45d4c0e7aa1fce60f88c803fc97e8113c4`. Evidence baseline remains public receipt `5bbe65301a7598f6c8b836e6e99df7167c000cb7`, content `78209eaa2ba59bfdc2cb9e80a8de2b7c5aa26516`, reviewed article candidate `a123edea489cca5eab052c24509e7952289e4a9b`.

### Dispositions and changed-claim checks

| Item | Disposition | Evidence and consequence |
|---|---|---|
| C1, formerly P3: recognition-only versus dictionary-only | **Resolved** | L7 now distinguishes recognition from practice without claiming the readings occur only in kanji dictionaries. The frozen source-index metadata at `5bbe6530` lists all six enumerated recognition readings: 皓 しろ.い/ひか.る; 眸 ム/ひとみ; 碧 ヒャク; 碩 おお.きい. Fresh live Kanjipedia reads confirm the five claimed readings and no ヒャク on 碧. Pinned JMdict 1453900 still supports the retained rare-spelling explanation for 眸/ひとみ. High confidence. |
| C2, formerly P3: alternatives-aware client requirement | **Resolved** | L9 explicitly warns that support is required and older clients ignore the declarations and retain cross-answer rejection. This agrees with published `docs/content-format.md:179`, the original collision and the compatible-core Type results inspected in v1. No unsupported release/version number was introduced. High confidence. |
| Optional 1: complete spelling for さつきばれ’s tag | **Resolved** | L7 now names **五月晴れ**, contrasting **皐月晴れ**. At `5bbe6530`, JMdict 1268220 has reading **さつきばれ**, the exact English gloss **“fine weather during the rainy season”**, `news2`/`nf44` on the 五月晴れ spelling and the reading, and no priority tag on 皐月晴れ. It correctly distinguishes the word family from the ineligible spelling. High confidence. |
| Optional 2: finite-trial qualification | **Resolved** | L13 now says “A limited number of quiz trials … In them …”, bounding the observation rather than promising every deck/seed. This is consistent with the finite native selector records and the unchanged explicit no-phone/importer/handset/font limits. The plain wording is sufficient; no installed-selector jargon is required. High confidence. |

The Kanjipedia attribution is scoped by the colon to the enumerated readings; it does not claim that the list is exhaustive. Thus Kanjipedia’s additional きよい on 皓 and its later-mentioned あお/みどり on 碧 do not contradict the revised sentence. Likewise, the さつきばれ sentence does not transfer `news2` to the 皐 spelling: its second clause expressly prevents that inference.

### Per-paragraph verdicts

Paragraph numbers exclude the heading. I freshly compared all of v2 with v1; only L7, L9 and L13 changed. Unchanged claims carry forward my v1 checks rather than implying repeated publication/network verification.

| Paragraph / line | Verdict | Basis |
|---|---|---|
| Heading / L1 | **CLEAN** | Unchanged; member identities carried forward. |
| P1 accounting / L3 | **CLEAN** | Unchanged; carries forward independent 1,228-addition / 1,131-delivered / 97-grade-9-absent count and 1,125 N1 + six N2 header count. Reread accounting file is byte-identical. |
| P2 articles / L5 | **CLEAN** | Unchanged; carries forward readings, meanings/register, two examples each, stroke data and ten reciprocal-pair checks. |
| P3 readings/deferrals / L7 | **CLEAN** | C1 and optional 1 resolved. Fresh pinned-source and live Kanjipedia checks support all revised attributions, the gloss and exact tag placement. Remaining selected readings, sound-change placement and deferrals retain the v1 verdict. |
| P4 Type / L9 | **CLEAN** | C2 resolved; compatible-core trial and meaning-exclusion account unchanged. The new warning prevents reading the fix as effective on clients that ignore the field. |
| P5 delivery / L11 | **CLEAN** | Unchanged; carries forward fresh v1 public commit/signature/CI/release-asset checks and receipt-consistency findings. No new download claim added. |
| P6 review/validation / L13 | **CLEAN** | Optional 2 resolved. Counts, review history, lint/test/native records, inherited 九+句 residual and explicit acceptance limits unchanged; v1 evidence checks carry forward. |
| P7 open project / L15 | **CLEAN** | Unchanged; carries forward open-issue state and incomplete-addition accounting, not a fresh issue-state query. |

### New findings and optional suggestions

**No new findings. No additional optional suggestions.** No severity/remedy is outstanding for this draft within the assigned consistency facet.

### Sources and verification actually performed for v2

- Fresh serial `view` reads in full: inventory, draft, delivery, accounting, scope in exactly **1–200 / 201–400 / 401–600 / 601–800 / 801–932**, and the complete writer diff.
- Independently checked **all four inventory-listed files’ bytes, line counts and SHA-256**. All match. Direct byte comparisons confirm only draft changed; files 02/03/04 are identical to v1.
- Independently generated the entire v1→v2 unified diff and required exact equality with the supplied diff, whose SHA-256 is **`055d7e55beb681a86b86943fcf062d56479ec3c815d159821e5508d77dfe332e`**. Only draft lines **7, 9, 13** differ; no hidden change elsewhere.
- Fresh immutable `git show` reads at **5bbe6530**: ledger recognition dispositions; frozen source-index reading metadata for all four kanji; pinned JMdict entries **1268220** and **1453900**; format contract **175–181 and 250–258**.
- Fresh live `web_fetch` of Kanjipedia’s four full returned pages: 皓 `https://www.kanjipedia.jp/kanji/0002277700`, 眸 `https://www.kanjipedia.jp/kanji/0006442900`, 碧 `https://www.kanjipedia.jp/kanji/0006230900`, 碩 `https://www.kanjipedia.jp/kanji/0003973700`.

### Limits

This is a read-only checkpoint follow-up, not a new linguistic, native-app or delivery certification. Unchanged publication, counting and runtime claims retain the exact v1 evidence limits: I have not repeated archive/package downloads, tests, native harnesses or GitHub CI/signature queries in v2. No importer, handset, font, scheduler, Room, keyboard, arbitrary-deck or exhaustive semantic guarantee is made. The freshly fetched Kanjipedia pages verify the revised attribution, not corpus frequency or completeness of the learner cards. No files were edited and no issue comment, commit, push, publication or subagent action occurred; no permission denial occurred.