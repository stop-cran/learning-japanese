Addendum to my issue #72 review (the original report stands; this only corrects two points):

1. **Rendering correction:** I wrote that "each new line or bullet renders as a single unbroken line". That is wrong. The new prose has no hard line breaks in the middle of a sentence, but it does wrap normally in the browser:
   - Desktop (1280 px): the 冠 sentence about 学, 安 and 先, and the 鹿 bullet about 店, 北 and 京, each wrap onto 2 lines. The 刈 bullet about 分 and 父 also wraps onto 2 lines.
   - Mobile (390 px): the same prose wraps across several lines in each card: 冠 about 4 lines, 刈 3, 慕 2, 鹿 4.
   - Nothing is clipped. The document width equals the viewport (390). The only horizontal scroll is the unchanged Readings tables (scrollWidth 609, maxScroll 251).

2. **N2 limitation clarification:** "the N2-stack meaning pool was not sampled" means I did not sample an explicit fixture of the N2 stack plus each N1 target. The ordinary N2 stack does not contain these five N1 targets, so it produces no questions for them by itself.