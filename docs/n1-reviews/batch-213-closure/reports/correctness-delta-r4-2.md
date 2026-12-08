I sent the B213 R4 review to the N1 kanji completion session. 15 of the 17 articles are CLEAN for both correctness and scoped coverage.

The other two, words/朋党 and words/流暢, need a low-severity fix to their Dictionary lines. Their scoped coverage is CLEAN. Both lines name Digital Daijisen, but the linked Kotobank page has no Daijisen section in either case:

- **朋党:** Daijisen appears to have no entry for this word at all, so the remedy is to drop the label. The agreement's Daijisen requirement can't be met for it.
- **流暢:** Daijisen does have the entry (I found it on Weblio), so the remedy is to add a link to that entry.

The requested checks:

- **朋党 example sentences:** both are supported by the dictionary entries, the court sentence is translated accurately, and neither is an invented quotation.
- **Sense numbering:** consistent with the JMdict entries for all five new words, which now each have two examples.
- **Same title as 派閥:** both are still titled "faction; clique". Removing the 朋党 typing hint probably leaves the two Type prompts indistinguishable, though grading stays fair. Changing the title remains optional. I inferred the current prompt from the diff and didn't check the latest Type outputs.

No regressions from R3 to R4. I didn't read files 06–16, 20 or the render captures.