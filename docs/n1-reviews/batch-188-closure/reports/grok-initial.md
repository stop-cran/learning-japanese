Snapshot: ecfe3a020ddd8b4be6457f8d82250f97abfed49f (packet as supplied; git worktree not inspected). Base named in the packet: a26b5a1ca664a251ac3af8e13f4674388526ef18.

Scope: Learner comprehensibility and scoped coverage only, for 10 new kanji, 20 new words, and 19 changed articles in changed-1/2 and reused-1–4. Model: Grok 4.7 (grok-4.7). Correctness, quiz safety, and consistency were not reviewed. Line numbers below are article lines; packet files add a leading `FILE` label (standalone packet line = article line + 1).

Verdicts: Each line is comprehensibility / scoped coverage.

- kanji/肺.md: CLEAN / CLEAN
- kanji/胆.md: NEEDS FIX / NEEDS FIX
- kanji/胎.md: CLEAN / CLEAN
- kanji/胞.md: CLEAN / CLEAN
- kanji/胴.md: CLEAN / CLEAN
- kanji/脅.md: CLEAN / CLEAN
- kanji/脚.md: NEEDS FIX / CLEAN
- kanji/腸.md: NEEDS FIX / CLEAN
- kanji/膜.md: CLEAN / CLEAN
- kanji/舗.md: CLEAN / CLEAN
- words/大胆.md: CLEAN / CLEAN
- words/店舗.md: CLEAN / CLEAN
- words/肺.md: CLEAN / CLEAN
- words/肺炎.md: CLEAN / CLEAN
- words/胃腸.md: CLEAN / CLEAN
- words/胎児.md: CLEAN / CLEAN
- words/胎盤.md: CLEAN / CLEAN
- words/胞子.md: CLEAN / CLEAN
- words/胴.md: CLEAN / CLEAN
- words/胴体.md: CLEAN / CLEAN
- words/脅かす.md: NEEDS FIX / NEEDS FIX
- words/脅す.md: CLEAN / CLEAN
- words/脅威.md: CLEAN / CLEAN
- words/脚本.md: CLEAN / CLEAN
- words/腸.md: CLEAN / CLEAN
- words/膜.md: CLEAN / CLEAN
- words/舗装.md: CLEAN / CLEAN
- words/落胆.md: CLEAN / CLEAN
- words/行脚.md: CLEAN / CLEAN
- words/鼓膜.md: CLEAN / CLEAN
- kanji/体.md, 児.md, 大.md, 威.md, 子.md, 店.md, 本.md, 炎.md, 盤.md, 肝.md, 胃.md, 落.md, 装.md, 足.md, 鼓.md: CLEAN / CLEAN
- kanji/行.md: NEEDS FIX / NEEDS FIX
- words/おどかす.md, words/足.md: CLEAN / CLEAN
- words/肝.md: NEEDS FIX / NEEDS FIX

Findings:

1. Moderate. Comprehensibility and scoped coverage. kanji/胆.md:23,31–32,38,42 and words/肝.md:33. The title and opening say gallbladder and courage, but every practiced word is figurative (大胆, 落胆, きも as courage). The mnemonic disclaims anatomy. words/肝.md says it “maps” 胆 to “sense 2” and that Kanjipedia records a gallbladder sense, without saying that branch is also きも and is not practiced. Impact: a phone reader can treat the organ gloss as illustrated, or not know whether 胆/きも may name the organ. Remedy: state that 大胆 and 落胆 are the courage branch only; say the gallbladder (and spirit) branch of 胆/きも is recorded but not practiced here; add one pinned anatomical example or mark the organ sense unillustrated. Do not use “sense 2” or “dictionary family” without a plain gloss. Evidence: those lines; supplied observation external.txt:7–9 (胆/きも branches). Confidence: high on the missing example; medium on the live dictionary page (not re-fetched).

2. Minor. Comprehensibility and scoped coverage. words/脅かす.md:15,17–18,32. The opening teaches intimidate/frighten and endanger, but both examples are abstract endangering (安全, 命). The note says not to infer an abstract-only rule and does not show the other pattern. Impact: the example set teaches the restriction the note rejects. Remedy: add one attested person-as-object intimidate example and label which sentence shows which sense. Evidence: those lines; supplied observation external.txt:17–19 (both senses recorded). Confidence: high.

3. Minor. Comprehensibility. kanji/脚.md:33; kanji/腸.md:32–33. Readings-table cells use “pinned family,” “support-spelling priority tag,” and “support article,” which are not learner terms. Impact: the phone-scannable row hides a usable recognition note. Remedy: keep 脚気 (かっけ), usually-kana, and “not a rarity judgment,” in plain language, as the 胎/胞/舗 notes already do. Evidence: those cells. Confidence: high.

4. Minor. Comprehensibility and scoped coverage. kanji/行.md:31 vs :47. The changed アン row glosses 行脚 as pilgrimage and walking tour; the unchanged note still limits アン to “Buddhist or old words.” words/行脚.md:15,31 says the religious association does not make every use religious, and exemplifies a non-religious tour. Impact: the summary note can cancel the updated gloss. Remedy: qualify the note so アン is not only Buddhist. Evidence: those lines; supplied observation external.txt:44. Confidence: high.

Optional: Align words/脅威.md’s “threatening” gloss with the formidable-competitor note. Prefer “characters” over “Letters” for 文字 on words/胴体.md. On kanji/子.md, flag 胞子 as technical, not a child. Show both spellings when 胆 links to words/肝.md and 脚 links to words/足.md. Link 胆 from kanji/肝.md. Put 鼓膜 on the コ row of kanji/鼓.md. Spacing full-sentence kana, as in words/おどかす.md, would make the new examples easier to segment. None of these blocks the articles above marked CLEAN.

Limits: Live dictionary pages were not re-fetched (permission denied). Branch claims above use supplied external.txt observations, not a fresh entry read. Sense numbers in JMdict XML were not re-opened. Phone layout was not checked in the app. No native-speaker or device verification. Unassigned facets were not reviewed.
