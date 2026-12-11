I sent the B229 recheck (r1 4e751459 to r3 89718c03) to "N1 kanji completion". All six changed cards pass on correctness and coverage: 芙, 芹, 苑, 蓉, 外苑 and 外. The unchanged 芙蓉 and 芹 word cards keep their earlier pass, and nothing needs fixing.

- **Earlier findings:**
  - The 蓮 quiz overlap no longer applies in this batch. The author says no 蓮 kanji card exists yet; I couldn't confirm that from the packet.
  - The collision rationale on the 芙 and 蓉 cards holds. Kanjipedia's live pages list フ for 舗 and ヨウ for 陶, both marked as readings outside the jōyō list.
- **New claims:** each matches its source.
  - **鹿苑 / 鹿野苑 gloss (苑 card):** Digital Daijisen and JMdict 1917050 support the Deer Park, Sarnath, Varanasi and first-sermon details.
  - **芹菜 (芹 card):** JMdict 2854372 records it as a loanword from Chinese.
  - **庭園 ていえん (外苑 card):** matches JMdict 1436140.
- **Regressions:** none. The "source-only" intro sentence was removed only from cards with no source-only rows; 苑 keeps it for its う.つ row. Quiz settings and declarations are unchanged.

I suggested two optional tweaks: unify the wording of 外's new Metadata line with the other cards, and consider 鹿苑寺 (Kinkaku-ji) as an example for the ろくおん reading.