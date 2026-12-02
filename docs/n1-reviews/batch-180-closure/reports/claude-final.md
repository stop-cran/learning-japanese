## Snapshot
Revision `f51aa8bbd974b57bf340c0d082b84eca7ca695d8`, compared with `22c364d02b20ad1476d2ae94d267be1e5bd772d6`. I read all eight supplied files in full.

## Scope
Correctness and scoped coverage only. Comprehensibility, consistency and quiz safety were not reviewed. The only runtime change is `words/漏る.md`. `words/煩う.md` and `words/漏らす.md` are unchanged and were supplied with the evidence.

## Verdicts
| Article | Correctness | Scoped coverage |
|---|---|---|
| 漏る | CLEAN | CLEAN |
| 煩う | CLEAN on supplied author evidence | CLEAN |
| 漏らす | CLEAN | CLEAN |

My other earlier verdicts stand. The diff touches nothing else.

## Findings
- **N1 (から scope): resolved.** The text now reads "The liquid takes が. In the first example, から marks where it passes through." Example 1 (古い屋根から雨が…) has から. Example 2 has only 雨が, so the note is now accurate. The diff changes only this note and the ので translation.
- **ので translation: resolved.** "Since we repaired the roof, rain stopped leaking through" fits 屋根を直したので… and I see no regression.
- **F3 (漏る): resolved.** The bucket example was already gone. The hedged "start with 漏れる; rain and roof is a learning focus, not a rule" line remains, and JMdict entry 1560840 sense 1 is unchanged.
- **N2 (quotation and attribution): resolved on supplied author evidence.**
  - The source-evidence JSON records the Daijisen clause 両方の何れだろうかと―・って待っていた and the printed attribution 〈漱石・それから〉.
  - It explains that the "―" placeholder expands to 煩, and that the sentence-final 。 was added.
  - The article reads 両方の何れだろうかと煩って待っていた。 and cites "Soseki's *Sorekara*", so it matches that record.
  - The 煩って form agrees with the godan conjugation. The "recognition" label, the 言い煩う framing and the footer "senses 1 and 4" are consistent with the evidence.
- **漏らす: unchanged and consistent.** The ledger row (entry 1605320, senses 1–6, tags ichi1/news2) matches the article footer "senses 1, 2, 3, 4, 5, 6".

## Optional
- **Withdrawn:**
  - Choosing a strongest spelling from reading priority tags. I should not have said 濫用 was the strongest candidate.
  - Mirrored 憂慮/着々 word exclusions.
  - Neither appears in the learner text.
- All other round-1 optional polish stays optional and is not reopened.
- No new optional items.

## Limits
- My own Daijisen fetches were denied and stay recorded as denied. The 煩う quotation and attribution rest only on the author's successful fetch. I have not seen the source page myself, and the evidence file says "original-reviewer confirmation remains pending".
- The 漏る example 雨が漏らなくなりました is constructed. Its naturalness is my own judgment, not a corpus check.
- I did not review the manifest, package or word-reading proofs (quiz safety) beyond noting they are present. I make no native or device claim.
