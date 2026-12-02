**Snapshot:** 99e6afab4651cd1398513557e6a81125a1a9c158. Read-only review, no uncommitted changes involved.

**Scope:**
- **Facet:** correctness and scoped coverage only. I reviewed as a single reviewer (claude-sonnet-5.5), with no other reviewers.
- **Files:** all 30 shared articles, plus changed-1/2 and reused-1…4.
- **Evidence read:** primary-1, families-1…8, sources-1/2, external-1, external-exception-1, untagged-contract, rubric and format.
- **Not read (unassigned):** quiz, labels, comparison, gate and manifest files. Consistency, quiz safety and comprehensibility are not reviewed.

**Verdicts** (correctness / scoped coverage):
- **CLEAN / CLEAN:**
  - Kanji: 漏, 漸, 潟, 潤, 潮, 炉, 烈, 煩, 爵.
  - Words: 伯爵, 利潤, 干潟, 強烈, 暖炉, 漏れる, 漏出, 漸次, 潟, 潤す, 潤む, 潮, 潮流, 煩悩, 煩雑.
- **濫 (kanji):** CLEAN / NEEDS FIX (F2).
- **濫用:** CLEAN / NEEDS FIX (F2).
- **漏る:** UNVERIFIED (F3) / UNVERIFIED (F3).
- **漏らす:** NEEDS FIX (F4, minor) / CLEAN.
- **潤う:** NEEDS FIX (F5, minor) / CLEAN.
- **煩う:** UNVERIFIED (F1) / NEEDS FIX (F1).
- **Changed and reused articles:**
  - 伯, 出, 利, 干, 強, 悩, 暖, 次, 流, 用, 雑, うるさい, やや, ようやく, 激しい: link and added-line changes only. CLEAN / CLEAN on the added lines.
  - 坊 and 納: distractor edits. Quiz safety is unassigned.
- **Card metadata:** strokes, radical, grade and readings of all 10 kanji match the frozen records in sources-1. Word readings and senses match primary/families JMdict, apart from the findings below.

**Findings**

**F1 — Moderate, unresolved. words/煩う.md, Meaning and Dictionary line**
- **Claim and impact:**
  - "煩う means worrying or being concerned" is taught as sense 1. Both examples are compounds, 思い煩っています and 言い煩いました, and the article itself says "These use compounds".
  - No standalone 煩う example is given, so learners may produce an unattested standalone use.
  - The Dictionary line cites 2861485 senses 1 and 2 plus related entries, but omits 思い煩う (1852700). That is the entry that actually supports example 1.
  - JMdict has no 言い煩う headword. Its attestation rests only on the author's note of Daijisen sense 4.
  - The 言い煩いました example uses a rare literary compound in polite form, with no register qualification.
- **Remedy:**
  - Cite 1852700.
  - State that 言い煩う is attested via Daijisen rather than JMdict.
  - Say the worry sense mostly occurs in 思い煩う.
  - Either supply an attested standalone example or qualify the sense.
- **Evidence:** primary-1 entry 2861485 (ichi1, no usage-restriction tags); external-exception-1 ("思い煩う 1852700… 言い煩う has no separate headword"); rubric "Natural examples". I could not fetch Daijisen.
- **Confidence:** medium. The sense is dictionary-valid; the doubt is about modern standalone naturalness.

**F2 — Minor. words/濫用.md Meaning ("It is also written 乱用.") and kanji/濫.md Notes ("an attested spelling also written 乱用")**
- **Claim and impact:** JMdict 1549120 lists 乱用 first, with ichi1/news1/nf11 on both spelling and reading. 濫用 is a second, untagged spelling. The articles never say which spelling is the common one. The second example, 専門用語を濫用, may read more naturally as 乱用 (my judgment, unverified).
- **Remedy:** add one sentence saying 乱用 is the priority-tagged, more common spelling and 濫用 the less common variant. Keep the "no absolute split" caution.
- **Evidence:** primary-1 entry 1549120; untagged-contract. The exception's factual premises hold in the packet: 濫用 is untagged and 乱用 is tagged.
- **Confidence:** high on the tags, medium on the example's naturalness.

**F3 — Minor, UNVERIFIED. words/漏る.md example 2, バケツの底から水が漏りました**
- **Claim and impact:**
  - The author's Daijisen observation supports only the rain-through-roof use. A bucket is a constructed collocation; 漏れる is the unmarked modern verb here.
  - The article gives no usage or register note, and the 漏れる comparison covers only conjugation.
  - The classical-verb statement relies on the author's note, which I could not check.
- **Remedy:** use a roof or rain example, or qualify the bucket one. Add a line that 漏れる is the everyday verb.
- **Evidence:** external-1 (漏る entry); primary-1 entry 1560840 ("to leak; to run out"); rubric "Natural examples".
- **Confidence:** low to medium.

**F4 — Minor. words/漏らす.md Distinctive meaning and Dictionary line**
- **Claim and impact:** "failing to do something completely" is a loose paraphrase of the suffix sense. JMdict sense 6 says "to fail to do; to miss; to omit (by mistake); to forget to do". 書き漏らす means leaving something unwritten by oversight, not doing it incompletely. The Dictionary line lists senses 1, 2, 3, 5, 6 but the body also discusses sense 4 (wet one's pants).
- **Remedy:** say "overlook or fail to do by oversight", and add sense 4 to the citation.
- **Evidence:** primary-1 entry 1605320.
- **Confidence:** high.

**F5 — Minor. words/潤う.md example 1**
- **Claim and impact:** 雨で土が潤いました is translated "The rain moistened the soil", a transitive English clause. The article then says the verb is intransitive, and 潤す.md contrasts "the soil becomes moist". The translation muddies the transitivity lesson.
- **Remedy:** use "The soil became moist from the rain."
- **Evidence:** primary-1 entry 1341790 (vi).
- **Confidence:** high.

**Optional**
- **潟:** The standalone examples are constructed, not attested. 地図で潟の位置 has no named lagoon. Consider a place-name or attested usage.
- **漏出:** 漏洩 (ろうえい, entry 1560870, information leaks) is not mentioned. It is the common ロウ word for information leaks.
- **Kanji cards:** Kanjipedia attests structures: 烈 = 火 + phonetic 列; 潤 = phonetic 閏; 濫 = phonetic 監; 煩 = 火 + 頁; 爵 = pictograph. The cards use "structure-unclassified" plus labelled mnemonics. That is safe, and sourced origins could be added.
- **濫:** 氾濫, the commonest 濫 word, goes unmentioned; a recognition note would help.
- **潮:** Senses 2 and 3 have no example; 潮時 would illustrate sense 3.
- **干潟:** "not かんせき" contrasts with a non-existent reading.
- **伯爵 example 2:** stray space in the reading.
- **Filler negations:** 漏れる, 干潟 and 濫用 carry negations that add little ("nor does it mean every omission was deliberate").

**Limits**
- **Web access:** my fetches of Daijisen and jisho were denied for lack of an interactive approval. All Daijisen, Kanjipedia and KANJIDIC2 statements rest on the packet's author observations. I checked JMdict only against the supplied pinned entries.
- **Reused articles:** only the changed lines were reviewed; unchanged historical claims were not.
- **Alternative 濫 words:** I could not independently search for qualifying 濫 words beyond the packet's families (e.g. 濫造).
- **No native or device verification.** Naturalness judgments (F1, F2, F3) are unverified reviewer judgment.
