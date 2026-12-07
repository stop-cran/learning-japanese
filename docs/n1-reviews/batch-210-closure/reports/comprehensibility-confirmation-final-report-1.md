## Snapshot
- Final candidate snapshot: `6069b8c188750c489b7bec8af4f23fe496ca6add` (unpublished)
- Expanded reviewed snapshot: `8e681945b0c762b3504be9428eb998f1834bc587`
- Integrated base: `1fe8f3b5f6728febec851b7ea5b4ea8ce3ddd359`
- Selection base: `5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873`
- Content version: `2e8745c882b1be2a`
- Exact manifest SHA-256: `507545ebb377cde13a890dd99df193b99f58a937d00ece669915794ca9b11880` (verified in `b210-final-confirmation-6069b8c18875\snapshot.txt` and `current-gates.json`)

## Scope
- **Assigned facets:** Comprehensibility + separate Scoped coverage verdict (read-only, strictly serial). Correctness and Consistency remain UNASSIGNED.
- **Exposed response model:** `gemini-4-neon` (Gemini 4 Neon, exposed in runtime `<model_information>`).
- **Fresh reads (`6069b8c18875` / `2e8745c882b1be2a`):**
  - Packet files (`b210-final-confirmation-6069b8c18875`): directory listing, `snapshot.txt`, `revision-from-expanded.diff`, `word-article.txt` (complete `words/押印.md`), `render-locations.json`, `current-gates.json`.
  - Fresh pixels (`b210-author-final-render`): **2/2** individual PNGs for the sole changed article — `desktop-14.png` (1280px) and `mobile-14.png` (390px) for `words/押印.md`. Both bind `2e8745c882b1be2a`, display the updated sentence cleanly, and show crisp Japanese glyphs, proper wrapping, and zero clipping/overflow.
- **Carried unchanged basis (20 unchanged articles; no fresh re-reads or final re-renders claimed):**
  - **9 articles carried from `8e681945b0c7` / `8a2225bdb5d1b89f`:** `kanji/印.md`, `kanji/押.md`, `kanji/捺.md`, `kanji/敦.md`, `kanji/義.md`, `words/押す.md`, `words/押捺.md`, `words/捺印.md`, `words/速い.md` (text + 23 individual PNGs in `b210-author-v3-render`).
  - **11 articles carried from `bb68643ca658` / `ae1dc7be3dcf87fb`:** `kanji/名.md`, `kanji/捷.md`, `kanji/敏.md`, `kanji/斐.md`, `kanji/於.md`, `kanji/正.md`, `kanji/然.md`, `words/惇厚.md`, `words/敏捷.md`, `words/斐然.md`, `words/正義の名において.md` (text + 29 individual PNGs in `b210-author-v2-render`).

## Reconciliation of Remaining Finding (`8e681945b0c7` → `6069b8c18875`)
- **Earlier MINOR Comprehensibility finding (`words/押印.md:35`, author-instruction voice `"so do not teach that 押印 excludes a handwritten signature"`): RESOLVED.**
  - Verified in `revision-from-expanded.diff`, `word-article.txt`, and both fresh rendered captures (`desktop-14.png`, `mobile-14.png`): line 35 now reads `The dictionary example includes signing, so do not assume that 押印 excludes a handwritten signature.`
  - Learner-facing voice is restored; front matter, links, kana, examples, Typing quiz note, and all other 20 scoped article bodies are untouched; no regression introduced.

## Verdicts (21 Article Scopes)

| # | Article | Basis | Comprehensibility | Scoped coverage |
|---|---|---|---|---|
| 14 | `words/押印.md` | Fresh `6069b8c18875` (`2e8745c882b1be2a`) | CLEAN | CLEAN |
| 00, 02, 04, 06, 11, 13, 15, 16, 20 | `kanji/印`, `押`, `捺`, `敦`, `義`; `words/押す`, `押捺`, `捺印`, `速い` (9) | Carried `8e681945b0c7` (`8a2225bdb5d1b89f`) | CLEAN | CLEAN |
| 01, 03, 05, 07, 08, 09, 10, 12, 17, 18, 19 | `kanji/名`, `捷`, `敏`, `斐`, `於`, `正`, `然`; `words/惇厚`, `敏捷`, `斐然`, `正義の名において` (11) | Carried `bb68643ca658` (`ae1dc7be3dcf87fb`) | CLEAN | CLEAN |

*(All 21/21 article scopes: Comprehensibility = **CLEAN**, Scoped coverage = **CLEAN**. Correctness and Consistency: **UNASSIGNED**.)*

## Findings
- None.

## Optional
- None.

## Limits
- **Renderer scope:** The two fresh captures (`desktop-14.png`, `mobile-14.png`) render GFM + local CSS in headless Edge at 1280×900 and 390×844; this provides browser layout/wrapping/glyph evidence only, not native Android WebView/Compose or physical-device font verification.
- **Carried unchanged scope:** The other 20 article bodies and their qualified text/pixel checks are carried from `8e681945b0c7` (9 articles) and `bb68643ca658` (11 articles); no fresh reads or final re-renders of those 20 unchanged scopes are claimed.
- **Carried mechanical/native evidence:** Per `current-gates.json`, the 526-test suite, real-core Kanji/Type witnesses, and extracted Word witnesses remain bound to `8e681945b0c7` rather than newly executed at `6069b8c18875`; local canonical/archive/package/readability gates passed on the final candidate, while legacy lint and inherited `simply` readability warnings in `kanji/押.md` and `words/押す.md` remain unchanged.
- **Publication & certification boundary:** Candidate remains local/unpublished with no public CI or served-download receipt; `CLEAN` means no actionable Comprehensibility or Scoped coverage defect was established within the reviewed scope, not exhaustive certification.