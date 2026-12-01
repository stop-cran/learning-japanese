**Snapshot:** `c3afa2adf7c44b6e73caa31276a04f6c40fd7db5`, against base `c4cba7fc1d7e9208e87584b6f3bca571831a1051`. No uncommitted material included. The modeled quizzes expose three meaning-choice conflicts; the reading evidence does not establish an ordinary-reading collision.

**Scope:** Independent read-only review by GPT-6.2 Sol. I read all 21 new articles and all 11 reused articles, checked the exact diff, and reviewed consistency, meaning and reading quiz safety, navigation, sources, counts, manifest integration, and scoped coverage. General linguistic correctness and comprehensibility were not reviewed.

**Verdicts:** Each cell gives **consistency and quiz safety / scoped coverage**. CLEAN is limited to the evidence reviewed.

| Kanji article | Verdict | Word article | Verdict |
|---|---|---|---|
| 撲 | CLEAN / CLEAN | 打撲 | CLEAN / CLEAN |
| 擁 | **NEEDS FIX** / CLEAN | 擁護 | **NEEDS FIX** / CLEAN |
| 擬 | CLEAN / CLEAN | 模擬 | CLEAN / CLEAN |
| 敏 | CLEAN / CLEAN | 敏感 | CLEAN / CLEAN |
| 敢 | CLEAN / CLEAN | 勇敢 | CLEAN / CLEAN |
| — | — | 敢えて | CLEAN / CLEAN |
| 斗 | **NEEDS FIX** / CLEAN | 斗 | CLEAN / CLEAN |
| 斤 | CLEAN / CLEAN | 斤 | **NEEDS FIX** / CLEAN |
| 斥 | CLEAN / CLEAN | 排斥 | CLEAN / CLEAN |
| 旺 | CLEAN / CLEAN | 旺盛 | **NEEDS FIX** / CLEAN |
| 昆 | CLEAN / CLEAN | 昆虫 | CLEAN / CLEAN |

**Reused changes:** CLEAN / CLEAN for the changed passages in `kanji/{勇,感,打,排,模,盛,虫,護}.md` and `words/{勇ましい,相撲,虫}.md`. The reciprocal links preserve the taught readings, including セイ as recognition-only on 盛 and すもう as a whole-word reading, not 撲 = もう (**JMdict 1401360, senses 1–2**).

**Findings — demonstrated**

1. **Moderate · Kanji meaning quiz · `kanji/擁.md`, `distractors: [雇, 離, 準]`.** 雇 supplies the curated label **“employ; hire”** (`quiz-2.txt`), but **JMdict 1545740, 擁する／ようする, sense 3** explicitly includes “to employ” alongside “to command” and “to lead.” That makes an actual wrong option defensible; different titles and protection-related exclusions do not prevent it. Replace 雇 with a meaning-disjoint distractor and recheck the reading slots. **High confidence.**
2. **Moderate · Word meaning quiz · `words/旺盛.md`, `title` and `quiz_exclusions`.** 健康’s actual label **“health; healthy”** can appear for 旺盛 at the score-5 cutoff, and 旺盛 can appear for 健康 (`gate-word_quiz-10.txt`, `-19.txt`). **JMdict 1180550, sense 1** explicitly glosses 旺盛 as “healthy.” The article correctly distinguishes a hearty appetite from overall health, but the bare quiz labels do not supply that context. Exclude the pair. **High confidence.**
3. **Minor · Word meaning quiz · `words/擁護.md`, `title: defence; safeguarding` and `quiz_exclusions`.** 警備, **“guarding; security,”** is reachable at score 7 for 擁護 and vice versa (`gate-word_quiz-4.txt`, `-13.txt`). In particular, “safeguarding” is a defensible answer to a bare 警備 prompt. **JMdict 1605850, 擁護／ようご, sense 1** supports the intended protection and defence meaning; the defect is the broad quiz label, not a claim that the words are interchangeable. Exclude the pair or narrow the displayed labels. **Medium confidence on ambiguity; high on reachability.**
4. **Minor · Navigation · `kanji/斗.md`, “ten 升 (しょう),” and `words/斤.md`, “一枚 … ‘one slice’ … uses a different counter.”** Both substantive comparisons omit links to existing cards identified in `labels-1.txt`. Link `kanji/升.md` from the first passage and `words/枚.md` from the second. The distinctions are supported by **JMdict 1444530 and 2248100, sense 1 of each** (the two volume units), and **1241380, sense 3** (the loaf counter). **High confidence.**

**Quiz, source, and integration evidence:** The ten kanji meaning prompts each fill three curated slots; none of the new kanji reaches the 11 older meaning prompts with open slots in `reverse-meaning-1.txt`. The word fallback and reverse lists distinguish exclusions from actual choices: for example, 排斥 and 排除 are kept apart in meaning, but はいじょ can still appear as a wrong *reading* for 排斥 (**JMdict 1472400 and 1472370, sense 1 of each**).

The 19 frozen reading dispositions and 11 selected keys reconcile with the cards. The open full-stack kanji reading slots are real: 擬 skips 疑’s identical ギ and can draw ぎょ or ぎん; 斗 can draw とく, とつ, or とん; 旺 reaches the score-3 tier. The reported `敏 → び` and reverse `雄 → よう` one-holder cases are name-only, outside the on/kun scope. For words, I inspected the extracted Android `Words.kt:256–267`: one `used` set covers the target, generated options, and corpus options. Thus 斗’s generated `とう` cannot consume another slot via 党 or 塔. `とう` is a character reading, not an attested lexical reading of the unit (**JMdict 1444530, sense 1**); the other attested 斗 keys, `ます` and `とます`, were not drawable (**1346290, sense 1; 2248090, sense 1**). Neither 勇敢’s historical `ようかん` nor 擁護’s Buddhist `おうご` (**2843701, sense 1**) was drawable.

The 20 required kanji–word pairs are reciprocal. The pinned evidence supports 斤’s row-specific untagged choice (**1241380, senses 1 and 3**, not obsolete sense 2). The manifest extracts reconcile **31 additions** (10 kanji, 11 words, 10 strokes), **11 modifications**, and **zero removals** at content version `f917caf630308133`; the supplied archive receipt reports 10,309 matching runtime hashes. Publication accounting remains **758/1,228 delivered** (752 N1 + 6 N2), with **470 undelivered** (10 local drafts + 460 not started).

**Optional:** Add **JMdict 1165120, sense 1** for 一斗 and **1161940, senses 1–2** for 一斤 to the respective kanji metadata lines. These are real per-card citation omissions flagged by `gate-meta_scan-1.txt`, but the entries are already retained in the batch evidence and cited in the linked word articles.

**Limits:** I inspected pinned entries and selected comparison families, not the full dictionary corpus. Fresh public fetches for 斗 and 擁 were denied, so external observations beyond the pinned entries are packet evidence, not fresh verification. The reachability results are bounded static models; the Kotlin excerpt verifies source behavior, not execution or prompt rendering. No native-speaker, Android/device, publication ZIP, or #147 verification is claimed.
