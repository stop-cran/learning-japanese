B202 original-reviewer confirmation (correctness + scoped coverage), commit 02e92033219e8703616b1aa7d8e0fde3e32565da, contentVersion d120cecf5f4d0fdc. Read-only, serial calls, no peer/author decision reports read.

SNAPSHOT/SCOPE
- Confirm packet b202-confirm-02e92033219e: inventory.json SHA256 = F3938EA1…B7B090D (matches). Read overview.txt, learner.diff, revised-01.txt (all 5 revised articles in full), source-followup-01.txt, type-contract.txt, reader-type.txt. Not read: bindings-01, example-shape-01, reader-retrieval-01, layout/scroll/native-*/render-locations (not needed for this facet).
- Original packet, newly read for coverage: frozen-01 (all five records), pin-01, source-record-01, support-policy-01, stroke-evidence-01, primary-01 (2013910/2245240/2850822 re-inspected); the complete headed comparison kanji cards needed for the body contrasts: 乃 是 乏 久 旦 宣 垣 他 池 地 有 在 居 赤 交 変 又 且 享 京 亭 了 (headings/readings and readings rows), plus 右 左 内 for 布.
- Carried forward, not re-read: all 23 focal articles and all 41 full JMdict families from the initial review. The other 18 focal articles and the five family XML files are stated byte-unchanged, so I relied on that statement and did not re-hash them.

FINDING DISPOSITIONS
- F1 (type: kango). 一之宮: WITHDRAWN. content-format.md:174 explicitly assigns kango to on-first mixed compounds; いち(on)+の+みや fits. Proverb: downgraded to OPTIONAL (schema gap, not a content error). The schema has no type for a whole sentence, the body states it is mixed and not an all-on compound, and reader-type.txt shows the study screen displaying the raw tag via the localizedWordPromptTag fallback (no "Sino-Japanese compound" gloss), while the En→Jp prompt filters origin tags. The residual is a bare "kango" label under a proverb plus a type-equality +1 in Words.kt scoring; the scoring is a quiz-facet matter and I do not certify it. Remedy if desired: a future schema type or tag for proverbs/expressions. Not blocking.
- F2 (也 "fractional amount"): RESOLVED. words/也.md now says the stated sum is complete with no further amount following, which matches Daijisen なり (fresh-fetched in the initial review) and Nikkoku 「以下の端数のないことを示す」. kanji/也 adds きんさんまんえんなり and "参 is a formal way to write 三"; correct, since 参 is the formal numeral (大字) for 三.
- F3 (すれば "conditional form of する"): RESOLVED. The row now reads "すれば expresses a general condition here". FRESH fetch of kobun.weblio.jp/content/ば (学研全訳古語辞典): (二)③ 已然形+ば 〔順接の恒常条件〕「…と決まって。…ときはいつも」, plus a history note that 已然形+ば later carried the hypothetical, leading to modern 仮定形+ば. The citation matches the claim exactly. Gakken す was not fetched; the 已然形 すれ is standard.
- O1 (にわたって "without breaks"): RESOLVED. The claim is now scoped to the separate-occasions use; it no longer conflicts with Daijisen 渡る sense 7.
- O2 (一之宮 examples): RESOLVED. Both examples now use 一之宮 as a shrine title, and the note acknowledges place names and that a bare sign needs context, matching Daijisen 一の宮 sense 2 「地名として残る」 (fresh in the initial review). The new 神宮 quiz_exclusion is quiz facet, not reviewed. The Kashima Jingu observation is supplied evidence only.
- O3 (也 "not the ordinary noun money" vs JMdict noun POS): unchanged, remains OPTIONAL. The wording is defensible because it contrasts with 金 as a noun, not with JMdict's POS label.

REGRESSION CHECK of the 5 changed passages: no new correctness issue. The revised Japanese examples (この一之宮に参拝しました。/ 案内板には「この神社は一之宮です」と書いてあります。) are natural, their readings and translations are correct, and register is fine.

COVERAGE COMPLETED (formerly L4)
- frozen-01: KANJIDIC2 strokes, radical, grade, on/kun and meanings for 之 也 亘 亦 亨 match card front matter. stroke-evidence: KanjiVG path counts 3/3/6/6/7 equal the dictionary counts.
- pin-01: JMdict continuation 2026-12-01 (sha b73d8e46…) and KANJIDIC2 frozen 2026-11-02 match the card Metadata lines.
- source-record-01: Kanjipedia reading lists (supplied, hashes recorded) agree with each card's source-only rows (之 ゆ.く/こ.の; 也 ヤ/や; 亘 セン; 亦 エキ; 亨 キョウ/ホウ/とお.る/に.る). 亘 カン and 亦 ヤク are correctly attributed to KANJIDIC (ヤク via a Nikkoku-recorded 如露亦如電) rather than to Kanjipedia. Modern-shape mnemonics are labelled non-etymological, consistent with the "unclassified formation" record.
- support-policy-01 (issue #60 comment): every practice spelling is unflagged in its own pinned entry: に亘って (2013910, untagged, justified; kana-headed article because the entry is uk), 一之宮 (2245240), the 亦 proverb form (2850822), 亨通, 也. Each reading uses a KANJIDIC2 reading. 亦's rK status applies only in the separate また family, and the card states this accurately.
- Comparison contrasts verified: 乏 = 之 + extra top slant; 乃 の (search-only historical) and 是 これ match those cards; 他/池/地 = 亻/氵/土 + 也 with matching glosses; 有/在/居 glosses match, and classical なり's location (存在) use is accurate; 旦 lacks 亘's top line, 宣 = 宀 + 亘, 垣 = 土 + 亘; 赤 has a 土-shaped top versus 亦's 亠, and 交/変 glosses match; 又/且 "also" matches; 亨 has a 了 bottom versus 享 子, 京 小, 亭 丁.

VERDICTS (correctness / scoped coverage)
- kanji 之 也 亘 亦 亨: CLEAN / CLEAN.
- words 一之宮, 也, にわたって, 亨通: CLEAN / CLEAN.
- 心頭を滅却すれば火も亦涼し: CLEAN / CLEAN (F1 residual is optional).
- 12 retained articles other than 布: CLEAN / CLEAN (carried forward).
- 布: correctness CLEAN. Scoped coverage CLEAN for linguistic content: the 右/左/内 contrast note is accurate and is all the stated learner task needs. Whether 市/師/希 → 右/左/内 is the right selector scope is quiz facet, left unreviewed.

EVIDENCE
- Fresh: Kotobank なり-590074 (Daijisen + Nikkoku), Kotobank 渡る-665358, Weblio 一の宮 (all initial review); kobun.weblio ば (this pass).
- Supplied only: all Kanjipedia claims, 字通 亨通, Bunpro, the Daijisen proverb entry, Daijisen 涼しい and 亨, Gakken す, the Kashima Jingu title, and the Nikkoku 如露亦如電 record.

LIMITS: no images, Android, native, font or quiz/selector certification. The inherited 火/day note remains outside scope, as stated in the follow-up. No unresolved actionable correctness or scoped-coverage defect remains.