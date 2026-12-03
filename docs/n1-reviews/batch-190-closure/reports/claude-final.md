**Snapshot:** B190 `e8b355ee61730be9ef1af81db607f602fa595bfa`, checked against my prior full serial replay at `af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33`.

**Scope:** The bounded residual check on the 藩 card (F3/O6) was **not performed**. I could not read the listed files.
- `confirm-residual-article.txt` was denied: "Permission denied because no interactive user response was available."
- `confirm-residual-diff.txt` was denied with the same message.
- I did not retry either file. I did not try `confirm-residual-source.json` or `confirm-residual-invariants.json`, because they are in the same directory and likely have the same permission block. I did not use parent directories or any workaround.

**Verdicts:**
- **Correctness for 藩 at the new snapshot: unconfirmed.** I have not seen the revised text or the one-sentence diff.
- **Scoped coverage for 藩: unconfirmed at the new snapshot.**
- **All other articles:** my last full replay at `af2c3fe9…` found them clean for correctness and complete for scoped coverage. That verdict rests on that earlier pass only. I did not re-check any other article, so I can't confirm the invariants that say their bytes are unchanged.

**Findings:**
- **F3 (minor, unresolved):** At `af2c3fe9…`, the 藩 Notes said "The historical enclosure meaning is separate from the modern domain explanation." That wording implies a chronology the Kanjipedia 0005771800 observation does not establish. I can't tell from my own reading whether the new sentence ("the enclosure meaning is listed separately from the domain sense") is present or whether it fully resolves F3.
- **O6:** It stays partially resolved, as at the previous pass.

**Optional (unchanged):**
- O2: the おそれがある register and negative form.
- O3: the 蛮勇 "savage valour" gloss.
- O4: the footer cites 1600620, and 栄える is unused.
- O5: 濫用 versus the ichi1 spelling 乱用.
- Footers for 海藻 and 藩 omit 1324440, 1579150 and 1681770.
- The 虐 card lacks the ten-stroke note that the 衷 card carries.

**Limits:**
- The Kanjipedia observations are author observations, not independent fetches. My own Kanjipedia fetches were denied; the author's re-fetches for 蛮勇 0005783900 and 衰 0003747300 were also denied, so those attributions remain unverified.
- The 虞美人草 Kanjipedia page returned HTTP 500, so グ rests on JMdict 1245270 alone.
- I did not read the residual packet, so nothing in it was verified.
- I have no native or device verification.

To finish this check, the residual packet directory needs read access granted, or the four files need to be placed in an already permitted location.
