**Snapshot:** B190 `e8b355ee61730be9ef1af81db607f602fa595bfa`, against my full serial replay at `af2c3fe9dc57730b08cd7c3941ae2d50ce0c1c33`.

**Scope:** The bounded 藩 residual check was **not performed**. All four listed files were denied, one call each, with "Permission denied because no interactive user response was available". This session is non-interactive, so no approval prompt could be answered. I read no other path and used no workaround.
- `confirm-residual-article.txt`
- `confirm-residual-diff.txt`
- `confirm-residual-source.json`
- `confirm-residual-invariants.json`

**Verdicts:**
- **Correctness, 藩 at `e8b355ee…`: unconfirmed.** I haven't seen the card, the diff or the source record.
- **Scoped coverage, 藩 at `e8b355ee…`: unconfirmed.**
- **All other articles:** at `af2c3fe9…` I found them clean for correctness and complete for scoped coverage. That verdict rests only on the earlier full pass. I did not read the invariants file, so I can't confirm that the other bytes are unchanged.

**Findings:**
- **F3 (minor): unresolved on my own evidence.** At `af2c3fe9…`, the 藩 Notes said "The historical enclosure meaning is separate from the modern domain explanation." That implies a chronology that Kanjipedia 0005771800, as the author reported it, does not establish. You say the final text now reads "the enclosure meaning is listed separately from the domain sense". If so, that wording would fit the source observation. I could not read the text, so I can't say whether it does, or whether it creates a regression.
- **O6:** still partially resolved, as at the previous pass.

**Optional (unchanged):**
- O2: the おそれがある register and negative form.
- O3: the 蛮勇 "savage valour" gloss.
- O4: the footer cites 1600620, and 栄える is unused.
- O5: 濫用 versus the ichi1 spelling 乱用.
- The 海藻 and 藩 footers omit 1324440, 1579150 and 1681770.
- The 虐 card lacks the ten-stroke note that the 衷 card carries.

**Limits:**
- The residual packet was unreadable, so none of it was verified.
- The Kanjipedia material is the author's observation, not independent fetching. My own Kanjipedia 蛮勇 fetch was denied. The author's re-fetches for 蛮勇 0005783900 and 衰 0003747300 were also denied, so those attributions remain unverified. The 虞美人草 page returned HTTP 500, so グ rests on JMdict 1245270 alone.
- No native or device verification.

**To finish:** grant read access to the four files in an interactive session, or copy them to a path already permitted.
