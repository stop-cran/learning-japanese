B199 first blind linguistic review — Japanese/content correctness + scoped coverage

## Snapshot
Signed local snapshot a889f372d60b56792c7d8e768c6448e7d799aaf5; base 8be6fc0e22dc1a0eea45ad2467f9b73316adb79b; contentVersion 976b93ede9c97c83. Read-only; nothing edited, committed, pushed or filed; no subagents.

## Scope
Packet files actually read, serially, one tool call each: snapshot.txt, the directory listing, rubric-01, common-01..04 (all 25 new articles complete), primary-01, families-01..07 (all 133 pinned JMdict families), external-01, changed-01..02, reused-01..03 (all 13 retained articles complete), and quiz-readingDispositions-01. I also ran one grep over the packet's kanji-*.md/words-*.md files, only to get line numbers for cited claims.
Not read: comparison-*, frozen-01, source-record-01..03, content-contract-*, format-01, pin/stroke/article-bindings and the mechanical supplement.
Source access: supplied evidence only. No fresh retrieval of Kanjipedia, kotobank or JMdict. External-01 is the author's bounded paraphrase and observation of Kanjipedia/Daijisen. I did not see raw pages, so claims that rest only on it are "supported by the supplied extraction", not independently verified.
Model identity: self-identified as Claude Opus 5.5 (claude-opus-5.5) from my system information only. Not otherwise verifiable by me.

## Verdicts (correctness / scoped coverage)
New kanji:
- 陣: CLEAN / CLEAN
- 陪: CLEAN / CLEAN
- 陳: CLEAN / CLEAN. 陳ねる matches JMdict 2248250 exactly: v1, vi, uk, stale/precocious/(col.) perverse. The contrast with godan vt 捻る is correct.
- 陵: CLEAN / CLEAN. みささぎ vs りょう sense split matches 1554710.
- 陶: CLEAN / CLEAN. すえ matches 2830856.
- 隆: CLEAN / CLEAN
- 隷: CLEAN / CLEAN. しもべ irregular 隷 matches 1521390. "No 隷う" matches 1335210.
- 雅: CLEAN / CLEAN. 雅/雅び みやび matches 2056470.
- 雌: CLEAN / CLEAN. めん lacks the connector sense, matching the 1312880 restriction.
- 霊: CLEAN / CLEAN. See Optional O1.

New words:
- 陣地, 陪審, 陳列, 丘陵, 陵, 隆盛, 奴隷, 優雅, 雌, 雌花, 雌雄, 幽霊, 悪霊, 御霊: correctness CLEAN, coverage CLEAN.
- 陶器: correctness NEEDS FIX (Low; F1), coverage CLEAN.
- Notes on the CLEAN calls:
  - Examples checked as whole constructions; all natural and correctly translated: 商品を棚に陳列する, その産業は隆盛を極めた, 白鳥が優雅に泳いでいる, ひなの雌雄を見分ける, 天皇の陵を訪れた, 亡くなった人の御霊を慰める, この猫は雌です, 雌花が咲いている, 町の西に丘陵が広がっている.
  - 隆盛 is a noun / な-adjective with no する, matching 1552940 (n, adj-na, adj-no; no vs).
  - 雌雄を争う is explained correctly.
  - 雌雄 reading note "し+ゆう, not しゅう" is good.
  - 御霊: the Holy Spirit sense is correctly restricted to 御霊 (excludes 御魂), and the ごりょう entry (2860283) is correctly kept separate.
  - Three claims beyond pinned JMdict are supported only by the supplied external-01 Daijisen extraction (I accepted them on that basis, not fresh-verified): 陪審 "juror in context" (words/陪審.md:16), 陵 "emperor or empress" (words/陵.md:16; kanji/陵.md:47) and 御霊 "spirit of a deity" (words/御霊.md:16,26).

Retained kanji (changed portions plus relevant context):
- 丘, 優, 列, 地, 奴, 幽, 悪, 盛, 花, 雄: CLEAN / CLEAN. All added rows' readings and glosses match the pinned entries.
- 審: CLEAN / NEEDS FIX (Low; F2)
- 器: CLEAN / NEEDS FIX (Low; F3)
- 御: CLEAN / NEEDS FIX (Low; F4)

Not certified: quiz mechanics, manifest integration, visual/comprehensibility, native/device.

## Findings
F1. Low, correctness. words/陶器.md:30.
- Claim: "The separate historical word 陶器 (すえき), also written 須恵器, names Sue ware".
- Problem: pinned JMdict 1983990 lists 須恵器 first and 陶器 second. The phrasing presents 陶器 as the base spelling of すえき, so a learner may take 陶器 as the normal way to write Sue ware.
- Remedy: "…the separate historical word すえき, usually written 須恵器 and also 陶器, names Sue ware…".
- Evidence: families-06 1983990. Confidence: medium-high.

F2. Low, coverage (stale context). kanji/審.md:54.
- Claim: Notes still say "The other kanji in the common word is [判] … in 審判."
- Problem: Common words now has two entries, and 陪 (in 陪審, line 50) is not mentioned. The singular statement is now inaccurate.
- Remedy: pluralize and add [陪](陪.md) for 陪審.
- Evidence: changed-01 審 hunk; reused-02. Confidence: high.

F3. Low, coverage (stale context). kanji/器.md:54.
- Claim: "The other kanji in the common words are …" lists 容, 食, 楽, 武, 具, 受, 話, 用 and 漆.
- Problem: it omits 陶, from the newly added 陶器 (line 50).
- Remedy: add [陶](陶.md), "pottery".
- Evidence: changed-01 器 hunk; reused-01. Confidence: high.

F4. Low, coverage. kanji/御.md, readings paragraph about line 35 (exact line not captured): "Metadata also preserves ギョ and み-. Prefix readings are learned with their words".
- Problem: the card now lists 御霊 みたま (line 42), where 御 supplies み-, but neither the readings table nor the prose says which reading 御 contributes in 御霊. The 霊 card (kanji/霊.md:36) does explain it.
- Remedy: add a み- row or sentence citing 御霊 みたま. A recognition-only label is fine if み- is not selected for quizzing on 御.
- Evidence: reused-02; quiz-readingDispositions (霊 たま via 御霊). Confidence: high.

## Optional
- O1. kanji/霊.md:49 reads "すだま, み and archaic りょう or ろう". JMdict marks み (2736430) archaic as well, and すだま (1893380) means "mountain demon". Consider "archaic み" and a gloss for すだま. Also consider making clear that standalone りょう (2844111) is distinct from the live on-reading リョウ in 悪霊.
- O2. kanji/奴.md: the ド row still shows 奴隷 unlinked, while Common words links it. Consider linking.
- O3. kanji/花.md: the はな row could mention 雌花 めばな (rendaku ばな).
- O4. kanji/陳.md:10,21 headers list "Phonetic: 申", which is not visible in 陳. Line 27 explains it, so this is acceptable. A "(historical)" tag in the header would aid learners.

## Limits
- Etymology/formation claims (陣, 陪, 陳, 陵, 陶, 隆, 隷, 雅, 雌, 霊), plus Daijisen-only sense claims (陪審 juror, 陵 empress, 御霊 deity, 雌花 botany, 優雅 leisurely, 陶器 porcelain inclusion), were checked only against external-01's paraphrased observations, not raw Kanjipedia or kotobank pages. If independent verification is required they remain UNVERIFIED pending fresh retrieval.
- frozen-01 and source-record-* were not read. I did not separately confirm frozen readings or levels beyond what the articles and dispositions state.
- comparison-* baselines were not read. Word-use judgments rest on the articles and JMdict, not baseline counterparts.
- No native-speaker, device or rendering evidence.
- Declined: fresh web retrieval (outside the supplied-evidence contract) and reading writer scorecards or other facets' findings.
- CLEAN means no actionable defect was established in this bounded scope.