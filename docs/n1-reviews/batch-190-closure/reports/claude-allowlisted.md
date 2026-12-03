**Snapshot:** B190 `e8b355ee61730be9ef1af81db607f602fa595bfa`, checked against my full serial replay at `af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33`.

**Scope:** This is a bounded residual check, not a repeat of the full pass. I read these four files completely, one view call each:
- `confirm-residual-article.txt` (complete 藩 card)
- `confirm-residual-diff.txt`
- `confirm-residual-source.json`
- `confirm-residual-invariants.json`

For all other articles I rely on my previous full pass plus the invariants file's claim that their bytes and selector inputs are unchanged. I did not re-read those articles or check hashes.

**Verdicts:**
- **Correctness, 藩 (kanji): CLEAN.** Reconciliation:
  - **F3: resolved.** The diff changes one sentence, replacing "The historical enclosure meaning is separate from the modern domain explanation." with "The enclosure meaning is listed separately from the domain sense." The chronology and the "modern" label are gone.
  - **O6: resolved.** The Meaning section states the formation as 艸 plus sound element 潘, and says an enclosure or fence meaning is listed separately. It also says this is not a history of the domain system. All of that matches the `freshObservation` record, which says the fence meaning is listed separately and that the source does not establish it as the original chronological stage.
  - Nothing else on the card changed (front matter, ハン, 18 strokes, 艸 140, まがき as outside-table only, footer entries). I found no regression.
- **Scoped coverage, 藩: complete.** ハン is the only on reading and `kunyomi` stays empty. まがき is disclosed as outside-table and not added to the frozen list. This matches `confirm-residual-source.json`.
- **All other articles:** unchanged from my last full pass, which found correctness clean and scoped coverage complete. That verdict rests on that earlier pass and the invariants file, not on a new read.

**Findings:** None. No consequential unresolved claim and no demonstrated defect remain in my facet.

**Optional (retained, unchanged):**
- O2: おそれがある register and negative form.
- O3: the 蛮勇 "savage valour" gloss.
- O4: the footer cites 1600620, and 栄える is unused.
- O5: 濫用 versus the ichi1 spelling 乱用.
- The 海藻 and 藩 word articles mention わかめ/昆布 and 藩士, but their footers omit 1324440, 1579150 and 1681770. The kanji 藩 card footer already includes 1681770.
- The 虐 card lacks the ten-stroke note that the 衷 card carries.
- New and minor: the 藩 Notes bullet leaves "The enclosure meaning" without an explicit Kanjipedia attribution, although the Meaning section above it gives one. This is clarity polish, not correctness.

**Limits:**
- The Kanjipedia 0005771800 evidence is the author's earlier inspection, not an independent reviewer fetch. I made no web requests.
- The invariants file attests exact byte and JSON preservation only. It does not attest linguistic acceptance.
- The denied Kanjipedia calls for 蛮勇 (0005783900) and 衰 (0003747300) were review fetches. They are not successful independent verification, and they are not new author re-fetches. I wrongly called them author re-fetches in earlier reports. The 蛮勇 and 衰 attributions remain unverified by me.
- The 虞美人草 Kanjipedia page returned HTTP 500, so グ rests on JMdict 1245270 alone.
- No native or device verification.
