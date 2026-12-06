I sent the B204 blind correctness review to the N1 kanji completion session. Correctness needs a fix; scoped coverage is clean, though some areas are unverified.

**Main finding (medium, high confidence):** `kanji/匡.md` line 50 tells learners to compare the 王-like interior of 匡 with 工 in 匠. That is wrong: 匠 is 匚 + 斤 and has no 工 inside. It's a false shape cue for a quiz distractor. The fix is to say 斤.

**Minor, optional:** the 偲ぶ article says JMdict notes the guessing sense of the passive is usually written in kana, but its own example writes 偲ばれる in kanji.

**The four untagged support words are all accepted:**
- **天佑 and 匡正:** accepted without qualification.
- **射倖心 and 叡知:** accepted with qualification. The common-word tags belong only to 射幸心 and 英知, and neither carries over.

I confirmed four claims by fetching the sources myself:
- The University of the Ryukyus tagline does use 叡知.
- 字通 classifies 匡 as a phonetic formation.
- Kanjipedia gives 叡 as 目 plus a depth element and lists かしこい.
- The 匡正 example isn't copied from the dictionary.

**Not checked:**
- The mechanical supplement (its hash wasn't verified), the quiz and stroke-evidence files, and most of the comparison articles.
- Dictionary character images: none were viewed.