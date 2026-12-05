B199 CONFIRMATION — same-reviewer correctness/scoped-coverage follow-up (not a fresh blind review)

SNAPSHOT
Corrected f5fc27a3df6fbe6d2e01dc3f61560ee24e47c8b7; initial a889f372d60b56792c7d8e768c6448e7d799aaf5; base 8be6fc0e22dc1a0eea45ad2467f9b73316adb79b; contentVersion 863bba5d5ea68add. Local, unpublished.

SCOPE / ACTUAL READS (serial, one tool request per response, one source file per read)
Confirm packet: overview.txt, inventory.json, learner.diff (full), articles-01.txt (full, plus a range re-view of 160–180), articles-02.txt, selector-binding.json, evidence-summary.txt, correction-hypotheses.txt, original-correctness.txt, original-correctness-erratum.txt, families-01.txt (only shard), counterparts-01.txt (only shard: 展覧会), frozen-01.txt, private-source-access.json.
Bound source caches (b199-evidence), all used instead of fresh retrieval:
- usage inspections: 陶器, 陪審, 陵, 御霊, 雌花, 優雅. Read in full, as actual headed entries.
- Kanjipedia HTML for all ten kanji, 陣 陪 陳 陵 陶 隆 隷 雅 雌 霊. 陣 was read whole. The other nine were read by targeted grep of the reading, 意味 and なりたち lines; 陪 needed two greps to reach なりたち.
- Formation images origin-2134 (夌), origin-3290 (降) and origin-3735 (阝+夂 abbreviation), each viewed.
- To compare formations, I used targeted greps of the original packet's common-01/common-02 formation/header lines. The unchanged teaching bodies are identical per selector-binding.
Not read: 陳列/隆盛/雌雄 usage inspections, source-record-*, comparison-* (other than counterparts-01), and other facets' reports. No fresh web fetches.
Model observable to me: claude-opus-5.5 (self-identification only).
Seriality: this confirmation was executed one request per response. The original review's overlap at 03:55:19.749Z remains as acknowledged in the erratum. This confirmation does not relabel the original review as compliant.

CHANGED PASSAGES (7): regression check
- 器 Notes [陶] "pottery; nurture": matches Kanjipedia 陶 ① and ②. CLEAN.
- 審 Notes [陪] "accompany; assist" in 陪審: matches Kanjipedia 陪 ①, which cites 陪審. CLEAN.
- 御: the new み- kun prefix row, 御霊 みたま (御→み, 霊→たま), plus "Metadata also preserves ギョ". Seisenban marks み in み‐たま as a prefix. CLEAN.
- 雅: the みや.び row now gives noun / な-adjective, matching JMdict 2056470 (n, adj-na). The old contrary Notes sentence was removed. CLEAN, and an improvement.
- 霊: Notes give すだま "mountain demon" (1893380), archaic み (2736430), archaic standalone りょう/ろう (2844111), and say リョウ remains in 悪霊. All of these match families-01. Kanjipedia lists リョウ (marked 高) and たま. CLEAN.
- 陳列: excludes 展覧会 and adds related 1440660. Both entries carry the gloss "exhibition", so the exclusion is justified and is the only metadata change. CLEAN.
- 陶器: "The separate historical word すえき, written 須恵器 or 陶器, names Sue ware". Neutral and source-consistent. CLEAN.
No regressions found.

DISPOSITIONS
F1 (陶器/すえき spelling): WITHDRAWN as a defect. The Seisenban heading is すえ‐き【陶器・須恵器】. Heibonsha's 世界大百科 notes that Nara–Heian writings used 陶器, while archaeology writes 須恵器 to avoid confusion with glazed ware. JMdict order is not frequency evidence. The original "陶器 (すえき), also written 須恵器" therefore did not make a false claim, and my defect classification was overreach. The neutral rewrite is fine. Optional only: if wanted, attribute the modern archaeological convention of writing 須恵器 to Heibonsha. Do not add an unsourced "usually".
F2 (審 Notes omitted 陪): RESOLVED.
F3 (器 Notes omitted 陶): RESOLVED.
F4 (御 み- row for 御霊): RESOLVED, as above.
O1 (霊 secondary readings clarity): RESOLVED by the clarified Notes.
O2 (奴 ド row link), O3 (花 はな row 雌花), O4 (陳 header phonetic): UNCHANGED, and they remain optional suggestions, not defects. For O4, Kanjipedia's actual なりたち says 音符申, with the 東-like shape being a changed form. So the header "Phonetic: 申" is source-correct, and the article prose already explains the shape change.

ORIGINAL SOURCE-EVIDENCE LIMITS: now closed with actual entries
Daijisen-only senses, each verified against the actual headed entries:
- 陪審 = juror: Daijisen gives "陪審員のこと" as an additional sense.
- 陵 = tomb of emperor/empresses: Daijisen says 天皇および三后; Kanjipedia ② says 天皇や皇后の墓.
- 御霊 みたま = deity's spirit: Daijisen ① and Seisenban ① 神の霊. Both also give ごりょう as a separate entry.
- 雌花 botany: Daijisen/Seisenban give the unisexual flower bearing pistils; しか is also given.
- 優雅 leisurely: Daijisen sense 2, ゆとりのある (優雅な生活).
- 陶器 broad "ceramics" inclusion: Daijisen sense 2, 陶磁器類の総称.
Etymology / Kanjipedia (角川新字源 なりたち), each matching the article prose:
- 陣: 阜 plus a sound element, with 車 abbreviated, military formation. The referenced image 3712 is not among the bound images, so I verified that variant by text only.
- 陪: 阜 + 咅, heaping earth / increase.
- 陳: 阜 + 申, shape changed to 東, old state name, borrowed for arranging.
- 陵: 会意形声 阜 + 夌 (image 2134), surpassing, large hill.
- 陶: 阜 + 匋, overlapping hills, then pottery.
- 隆: older form 生 + 降 (images 3290/3735), shortened, plus an alternative 阜+㚅 account. The article correctly notes that an alternative exists.
- 隷: 隶 + 柰, altered form, capture into servitude. The image 3536 for the altered form is unbound; I verified it by text.
- 雅: 隹 + 牙, a bird name, borrowed for elegance. みやび.やか and つね are recorded.
- 雌: 隹 + 此. The かよわい sense ② supports the article's figurative-weakness note.
- 霊: old 巫 + 霝, a rain-praying shaman, shortened. たましい and よ.い are recorded.

VERDICTS (correctness / scoped coverage)
- 7 changed articles (器 審 御 雅 霊 陳列 陶器): CLEAN / CLEAN.
- 10 new kanji (陣 陪 陳 陵 陶 隆 隷 雅 雌 霊): formation and Kanjipedia-sense claims are now source-verified, CLEAN / CLEAN. 雅 and 霊 are covered by the changed-passage checks above.
- New words 陪審, 陵, 御霊, 雌花, 優雅, 陶器: the previously UNVERIFIED Daijisen sense claims are now verified, CLEAN / CLEAN.
- Remaining original articles: original verdicts stand (CLEAN). Their teaching bodies are unchanged per selector-binding, and I did not re-read them in full in this confirmation.
Unassigned facets (quiz mechanics, manifest integration, visual/comprehensibility, raw lint/reading_options gates) are not certified.

FINDINGS
None new. No actionable defect is established in the bounded scope.

LIMITS
- No native-speaker, device or browser evidence.
- Proprietary entries are cited only in short form.
- Two Kanjipedia formation images (3712 for 陣, 3536 for 隷) are not in the bound set; I relied on the accompanying text for those.
- The 陳列, 隆盛 and 雌雄 usage inspections were not read. My original uncertainties did not depend on them.
- source-record-* and most comparison-* files were not read, either originally or now.
- The original-review overlap stands as recorded.