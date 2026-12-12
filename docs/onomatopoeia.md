# Onomatopoeia collection

Phase 1 of [app issue #45](https://github.com/stop-cran/kanji-cards-android/issues/45) is a
content-only thematic selection of 100 word cards and four linked learner guides.
The second content batch expands the collection to **200 tagged cards** and seven guides:
97 new cards plus the enriched existing さっぱり, がっかり, and びっくり cards.
The subsequent ぶかぶか addition brought the collection to **201 tagged cards**.
Later N2 additions どっと and ぶつぶつ brought the collection to **203 tagged cards**;
the expansion inventory at `af451575` reconciles both without changing their identities or levels.
The subsequent みっちり and のびのび cards brought the collection to **205 tagged cards**, without adding Grammar exercises.
The next 100 cards bring the collection to **305 tagged cards**. Their draft practice comprises
203 exercises in 11 sets. The [source ledger](onomatopoeia-next-100-sources.json) and
[JMdict capture](onomatopoeia-next-100-jmdict.json) record the selected senses and exercises;
independent linguistic, editorial and exercise vocabulary reviews remain pending. The new
illustrations are article-only pending owner acceptance.
The later **ばっさり** addition brought the collection to **306 tagged cards**.
**ひやひや** brought the collection to **307 tagged cards**.
**ぬけぬけ** brings the live collection to **308 tagged cards**, without
adding Grammar exercises or changing the next-100 batch's pending review status.
The learner-facing entry point is [Japanese onomatopoeia](../articles/japanese-onomatopoeia.md).

The separate [Onomatopoeia in sentences](../articles/onomatopoeia-in-sentences.md) Grammar core
reuses the twelve-word pilot. Its [historical ledger](grammar-onomatopoeia-sources.json) retains
the original bounded acceptance. Owner-authorized [collection expansion #59](grammar-onomatopoeia-expansion-sources.json)
adds selected sentence operations for the remaining 191 cards through nine focused sets and guides.
That Grammar practice set remains 203 words; the later みっちり, のびのび, ばっさり, ひやひや and ぬけぬけ cards are outside its coverage.
No word identities or schedules change. The [owner-trial protocol](grammar-onomatopoeia-trial.md)
still requires actual feedback: expansion authorization is not evidence of learning effectiveness.

## Selection and identity

The set covers warmth, textures, cooking, weather, movement, voices, feelings, and several
non-repeated forms. It is a practical editorial selection, not an independently measured
top-100 frequency list, a comprehensive taxonomy, or an official JLPT list.

Existing cards are enriched in place. Their stable written-form IDs, dictionary identities,
and independently sourced JLPT labels are retained. Hiragana/katakana variants do not create
separate cards just for typography. No level is inferred for a new kana-only word.

`onomatopoeia` is the common tag. Broad `giongo`, `giseigo`, and `gitaigo` tags describe
applicable uses, not mutually exclusive parts of speech. More detailed treatments may separate
motion and feeling words into other classes. Form tags describe visible patterns, not
productive rules for inventing new meanings or attaching する to every word.

## Dictionary evidence and examples

The source records enumerate the original two cohorts' selected forms and inspected dictionary identities:

- [Sensory words](onomatopoeia-sensory-sources.json)
- [Movement, sound, and feeling words](onomatopoeia-feelings-sources.json)
- [Second 100: everyday scenes](onomatopoeia-batch2-sources.json)

Later additions cite evidence on their cards. The [named-scene record](onomatopoeia-scene-images.json)
also records their dictionary identities, snapshot hashes, inspection dates and original-image provenance.
ぶかぶか / ブカブカ shares JMdict entry 1011130; its examples and picture focus on oversized fit.
The later どっと and ぶつぶつ cards use entries 1009210 and 1011200 respectively. Their complete
families and selected Grammar uses are preserved in the expansion ledger; the unrelated
loanword ドット is not substituted for the sudden-burst identity.
Their later pictures show a crowd rushing in, muttering, and small skin bumps. These three
scenes are article-only pending owner visual review; prompts and observations are in the
named-scene record. A still cannot uniquely establish the sudden rush or the sound of muttering.

The original batch records identify the inspected local JMdict snapshot by file hashes. Its upstream release date
has not been established; it is not asserted to be the same snapshot as the earlier
[N3 vocabulary work](n3-vocabulary-snapshot.json).
Dictionary-derived information is attributed and licensed as stated in [NOTICE](../NOTICE.md).
The source records and individual cards should be read together: an entry may contain
additional senses not taught by the starter card.

For みっちり, JMdict entry **2015520** was inspected online on **2026-11-10** via
[Jisho](https://jisho.org/search/みっちり), including both senses and the optional-と adverb labels.
The entry identity is also exposed by Jisho's “Edit in JMdict” link.
Sense 1 includes intensive, earnest and strict action; sense 2 lists “tightly; compactly; closely.”
[Digital Daijisen via Weblio](https://www.weblio.jp/content/みっちり), inspected on the same date,
defines thorough action without skimping, illustrates optional と, and cross-refers to みっしり.
Its definition does not supply the second JMdict sense. The card therefore quotes that secondary
gloss rather than treating an unattested original packed-container sentence as a model for みっちり;
its container comparison uses ぎっしり. No universal incompatibility or relative frequency is claimed.
The examples in the separate Weblio usage-example section are not attributed to Daijisen;
that section warns of mechanically generated examples and was not treated as independent corpus certification.
No upstream JMdict release date, native acceptance or JLPT level is claimed for this addition.
The later owner-requested illustrations show study and guided practice, not the packing gloss.
After the owner found the first pictures' geometric exercises unnaturally simple for adults,
reference-image edits replaced them with detailed, unlabeled architectural study drawings while retaining both scenes.
Both are article-only: the visible activities do not establish exhaustive coverage or uniquely distinguish
みっちり from other effort descriptions. Prompts, output hashes and author visual observations are in the
[named-scene record](onomatopoeia-scene-images.json); owner visual acceptance and phone testing remain unrecorded.

For のびのび, [Digital Daijisen via Weblio](https://www.weblio.jp/content/のびのび) and
[Nihongo Master](https://www.nihongomaster.com/japanese/dictionary/word/34359/nobinobi-%E4%BC%B8%E3%81%B3%E4%BC%B8%E3%81%B3-%E3%81%AE%E3%81%B3%E3%81%AE%E3%81%B3)
were inspected on 2026-11-13. The card focuses on acting or feeling free and at ease, with a
separate note on repeated postponement. Its original illustration is article-only because a
still scene cannot uniquely demonstrate freedom from constraint. The prompt, reference and output
hashes, and author observations are in the named-scene record; owner visual acceptance and phone
testing remain unrecorded.

Before publication, three blind reviewers received the complete card and staged tree
`d81699e3983820f469db80de82b5fcefcda7a8e9`. The correctness review (gpt-6.1-sol) found no
actionable issue; the consistency and quiz-safety review (claude-sonnet-5.5) found no blocking
issue and checked the confusable-word inventory. The comprehensibility review (grok-4.7) found
two minor issues: the growth side use was blended into the lead, and a hedge could imply that
slowness or a day off was a meaning. Both were resolved in the revised card and confirmed by
the original reviewer against staged tree `4a1c72250b52ce337f63fa52dbed31f29c0b77da`; the
correctness reviewer also rechecked the revision without finding a regression. Each review
separately assessed its scoped coverage. The model identities were verified against local
session usage records for `ba893eb7-b340-4f3d-b702-46f43a99b18d`,
`dbaa48dc-75d6-41e9-ab5e-8b26eed61619`, and `c2d77916-1809-4fdc-a2d3-e2ffadc875c3`.
The correctness reviewer inspected the image; the comprehensibility reviewer could not view
its pixels. These reviews do not establish native-speaker certification or device behavior.

For **ばっさり**, [JMdict via Jisho](https://jisho.org/search/ばっさり), entry **2395420**,
and [Digital Daijisen via Kotobank](https://kotobank.jp/word/ばつさり-3216201) were inspected
on **2026-11-24**. Both distinguish literal cutting from bold/drastic removal and support
optional と. The katakana バッサリ is the same identity; no JLPT level is inferred.
The neighboring [すっぱり entry](https://kotobank.jp/word/すつぱり-3212751), senses 1–2,
supports an overlapping emphasis contrast rather than mutually exclusive meanings.
The older untidy/sprawling sense in the separate Seisen Nikkoku entry on the ばっさり page
is not taught. The original examples cover a substantial haircut and deletion of a manuscript's
first half. Direct quiz exclusions protect すっぱり and きっぱり; ざっくり has no card at this snapshot
and is not added as a broken reference or expanded into a separate lesson.

The single original haircut illustration uses the existing Azure `img` deployment
(`gpt-image-2.5-sunburst`, version `2026-09-08`), verified immediately before generation.
The author inspected the actual 512 px WebP: a stylist holds a long detached lock beside a
customer with a short bob; additional cut locks lie on the floor. The image is article-only,
not proof of a preceding hair length, a literal single snip or a uniquely identifiable adverb.
A second, figurative illustration was not generated because a text-free editing scene would
not clearly demonstrate deletion. The [named-scene record](onomatopoeia-scene-images.json)
preserves the exact prompt, hashes and observations; owner visual review and phone testing remain pending.

For **ひやひや**, [JMdict via Jisho](https://jisho.org/search/ひやひや), entry **1556810**,
and [Digital Daijisen via Kotobank](https://kotobank.jp/word/冷や冷や-612894) were inspected
on **2026-11-24**. Both record a physical skin-cold sense and apprehension. The card teaches
the latter first, with original accident/discovery examples and a secondary literal-cold note.
冷や冷や and the kana forms share that identity; the separate katakana “hear, hear!”
entry **2854888** is not imported into it. No JLPT level or relative-frequency claim is inferred.
The [Seisen Nikkoku はらはら entry](https://kotobank.jp/word/はらはら-605071) records
apprehension, and [Digital Daijisen はらはら sense 3](https://www.weblio.jp/content/はらはら)
illustrates watching a child's stage debut. JMdict どきどき entry **1009050** names
a pounding heartbeat. These are differences of emphasis, not mutually exclusive situations.

Direct exclusions on the new card protect はらはら and the inspected fear/worry labels,
the “on edge” titles of ぴりぴり and 尖る, and ひんやり and 冷たい for the literal side sense.
No transitive protection is assumed.
The current どきどき title explicitly names the heartbeat and is not excluded merely
because the same event may cause both feelings. Related cards, the body/feelings guide,
the learner index and the confusable-word inventory link the new comparison.
This addition does not add or rewrite any Grammar exercise.

The single original illustration shows an anxious observer beside someone holding a tilted
stack of plates. It illustrates apprehension before a possible mishap, not an accident that
has already happened. The Copilot image tool generated the original PNG; the existing
repository converter produced the inspected 512 px WebP. Its scene catalog is article-only:
the image also fits はらはら, and a still cannot establish an internal feeling. The discovery
example and skin-cold side sense remain textual rather than receiving additional images.
The [named-scene record](onomatopoeia-scene-images.json) preserves the exact prompt, hashes,
provider limits and observations. Owner visual review and phone testing remain pending.

For **ぬけぬけ**, the one-card addition is based on content commit
`02ca280a52cae591d6b2ece51e4363e682871595` (307 tagged cards before the addition).
[JMdict via Jisho](https://jisho.org/search/ぬけぬけ), entry **2153310**,
[Digital Daijisen via Weblio](https://www.weblio.jp/content/ぬけぬけ), and
[Seisen Nihon Kokugo Daijiten via Kotobank](https://kotobank.jp/word/抜抜-2071686)
were inspected on **2026-12-03**. The card selects JMdict sense 1, Daijisen's adverb
sense 1 and Seisen Nikkoku's ぬけぬけ adverb sense ②. The latter says と usually
accompanies the adverb; Daijisen illustrates feigned ignorance with ぬけぬけとしらをきる.
The separate ぬきぬき entry on the Kotobank page is not evidence for this reading.
The sumo noun and historical senses are not taught. Jisho marks the selected sense
usually kana and supplies no common flag or JLPT label; no level is inferred.
The native-word type is also consistent with the corpus's `wType: 和`.
Its broad state/manner `gitaigo` placement is editorial: these dictionary entries
do not label ぬけぬけ as onomatopoeia. Repetition alone is not the classification evidence.
The lie and broken-promise sentences are original examples, not corpus quotations.
Weblio's separate, mechanically generated usage-example section was not used as attestation.

The [NINJAL BCCWJ short-unit frequency table, Version 1.0](https://doi.org/10.15084/00003218),
inspected on the same date, records `lForm: ヌケヌケ`, `lemma: 抜け抜け`, `pos: 副詞`,
`frequency: 57`, and `pmw: 0.5448684`. In that table どきどき has 1,182 occurrences,
ひやひや 130 and ばっさり 112. These are counts from an older written corpus, not
modern spoken frequency, a rank claim, or sense-disambiguated proof of the card's examples.
Treating the word as advanced enrichment is an editorial choice, not an exam-level claim.
The downloaded `BCCWJ_frequencylist_suw_ver1_0.zip` has SHA-256
`4e082faa51bedb77b69003358b55278c6736fd32124fc38a93b1b125c64834ba`;
its `BCCWJ_frequencylist_suw_ver1_0.tsv` has SHA-256
`abdc1e9b1a4618cd4662f4d1469e62cab082167afb526267da4c7919d8d69801`.
No dictionary upstream release date is asserted for the online inspections.

Direct exclusions on ぬけぬけ protect ずうずうしい ("impudent; shameless"),
厚かましい ("brazen; shameless"), 生意気 ("cheeky; impertinent"),
のこのこ ("appearing unconcernedly"), and 大胆 ("bold; daring"). Besides the existing cards, inspected
[JMdict 生意気](https://jisho.org/search/生意気), entry **1378790**, includes
impudence/audacity, and [JMdict のこのこ](https://jisho.org/search/のこのこ), entry
**1009920**, includes shameless/brazen manner. These justify direct guards despite
different parts of speech or movement emphasis; no transitive guard is assumed.
Daijisen's [厚かましい](https://www.weblio.jp/content/厚かましい) entry also supports the
restraint/shamelessness comparison. The consistency review identified 大胆's broad
"bold; daring" label as an unsafe alternative to the selected sense's audacity.
The added direct guard does not make ぬけぬけ neutral praise for confidence.
[Daijisen 大胆](https://www.weblio.jp/content/大胆), inspected on the same date,
also records shamelessness in sense 2 with a historical illustration; that is not
evidence that every modern use has that tone. 強引's "pushy; coercive", ずけずけ's
blunt speech and ばっさり's drastic removal are not excluded merely for sharing
criticism or a situation. Their labels do not themselves mean
unembarrassed shamelessness. No image, Grammar exercises, or Android changes accompany
this addition; the older batch's pending reviews are unchanged.

The [review record](onomatopoeia-nukenuke-reviews.txt) retains the three blind
facet reports, verified response-model identities, scoped coverage verdicts and
reconciliation. The original consistency reviewer confirmed the revised exclusion
and collection-count corrections, with no remaining actionable finding in this addition.

Examples are original teaching sentences selected for ordinary usage, with English translations
and kana support. They are not quotations or claims of attestation in a particular manga,
news report, recipe, or corpus. Dictionary recognition is not proof of relative frequency.
The guides additionally consult [Tofugu's introductory treatment](https://www.tofugu.com/japanese/japanese-onomatopoeia/)
for taxonomy and pattern terminology, while explicitly qualifying broad sound-symbolic tendencies.
The second batch also inspects the teacher's entries for
[うきうき](https://mainichi-nonbiri.com/onomatopoeia/ukiuki/) and
[しんみり](https://mainichi-nonbiri.com/onomatopoeia/shinmiri/), whose broad mimetic labels
are editorial classifications rather than inferred JLPT levels.

The second selection uses 100 distinct primary dictionary entries and has no overlap with the starter's IDs.
It preserves reading-restricted senses: the additional ひよひよ movement, ぼたぼた wet-heavy/archaic,
and ぱしゃぱしゃ camera senses are not transferred to ぴよぴよ, ぽたぽた, or ばしゃばしゃ.
Same-sounding words such as ごくごく “extremely,” 続々 “one after another,” and 黙々 “silently”
are distinguished from the selected gulping, shivering, and billowing identities.
The prose and original examples do not claim native-speaker certification or measured frequency.

## Quiz and navigation

The overview links to all 308 current tagged cards, retaining the two historical 100-word groups
and listing later additions separately. Five new guides cover
[fit and disorder](../articles/onomatopoeia-fit-and-disorder.md),
[behaviour and reactions](../articles/onomatopoeia-behaviour-and-reactions.md),
[movement and progress](../articles/onomatopoeia-light-movement-and-progress.md),
[body and texture](../articles/onomatopoeia-body-and-texture.md), and
[food and water](../articles/onomatopoeia-food-and-water.md). Each mixed Grammar cohort
points to a best-fit guide, with links to the others; exercise identities are unchanged.
The earlier focused
guides compare patterns, warmth/textures, rain/movement/similar-looking words, eating/drinking,
body sensations/feelings, and motion/voices/everyday sounds.
Confusable pairs are recorded in [the inventory](confusable-words.md).
`quiz_exclusions` protects known overlapping answer labels; it is not appropriate merely
because two forms look alike. Neither a different English gloss nor a generic picture
guarantees that only one choice is semantically defensible.

## Phase boundary

The original content phase was followed by the app's Onomatopoeia stack and a 20-image pilot;
their implementation and limitations are recorded in issue #45. The stack now includes tagged words
regardless of level, including the unlevelled new cards.

The second 100 were published as a **text-only content batch** at `44216dc`.
That stage did not change app code, parser fields, binary assets or scheduling, and left the
20 existing images unchanged. Its independent two-model text review remains a separate record
in [REVIEW](../REVIEW.md).
No new JLPT labels are assigned: the reused cards retain N3/N3/N4 respectively.

## Second image batch

The subsequent image batch covers **all 100 second-batch words**, including さっぱり, がっかり
and びっくり. At that stage there were 120 illustrated words: these 100 plus the unchanged original 20.
The other 80 first-batch words were illustrated later through the named-scene expansion.

The `onomatopoeia-batch2` set in `tools/image_prompts.json` uses the pilot's unchanged text-free
editorial style. Original scenes are based on reviewed senses and examples, not copied source
illustrations. Azure OpenAI's `gpt-image-2.5-sunburst` deployment generated the pictures, which
are stored as 512 px WebP files under the existing 100 KiB content limit.
The [image record](onomatopoeia-batch2-images.json) preserves actual generation scenes, final
captions, model details, output hashes and per-picture advisory observations.

All 100 were directly inspected in contact sheets, with unclear examples enlarged. One image
was regenerated: ぺちゃんこ now shows intact bread squashed flat beneath a box, avoiding the
first can illustration's competing crumpling cue. ぱんぱん's caption was corrected from
“zipped” to “zippered” to match its open, overfilled bag; the image and original generation
prompt are preserved. Existing quiz exclusions and reviewed lexical text are unchanged.

The original pilot has owner approval. On 2026-10-19 the owner **accepted the new 100-image
batch for learning use** and authorized publication; feedback from actual study is still pending.
An illustration selects one usage, and a still picture cannot prove a sound, repeated motion,
taste or private feeling. Assistant inspection does not guarantee unique randomized quiz
choices or native-speaker approval. No app-code change is part of this image batch, and its
review does not certify physical-phone rendering or learning outcomes.

## App use and generated images (summary moved from the README)

The app has an Onomatopoeia stack with the normal word quizzes. Eligible named scenes (`scenes/` and `images/`)
support both picture-to-word and word-to-picture quizzes; article-only scenes remain visible in the article.
The stack includes tagged words independently of JLPT level; unlevelled words also remain in All rather than a
numbered JLPT stack. The earlier 201-word collection had scene catalogs with 397 illustrations. The ぷにぷに scenes pair
a duck-shaped squishy toy with a cat's soft paw pad, showing the texture in inanimate material and living tissue.

The word-scene pictures in `images/` are AI-generated with Azure OpenAI from original scenes in
`tools/image_prompts.json` and `tools/onomatopoeia_scene_plan.json`, then compressed to 512 px WebP. Each illustrates one
selected use, not every sense or a guarantee of unique quiz choices. The original 20-image pilot has owner approval.
The new 100 received an assistant visual review and were **accepted by the owner for learning use
on 2026-10-19**; feedback from actual study remains to come.
The [named-scene provenance and per-picture observations](onomatopoeia-scene-images.json) record
the actual model, output hashes, corrections and limitations. The images are text-free by design,
but generated art may still contain small inaccuracies. Earlier batch acceptance does not imply owner
approval of later additions. The original implementation is tracked in
[app issue #45](https://github.com/stop-cran/kanji-cards-android/issues/45).
