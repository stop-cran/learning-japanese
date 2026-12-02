"""Off-runtime B184 draft; independent review and delivery gates remain required."""
BASE = "abd7c9422127f3d1b53e0df03548816948849403"
MEMBERS = list("硫碑礁祉祥禅禍租秩称")
WEBLIO_WORDS = {"福祉", "発祥", "禍根"}
ADDITIONAL_FORMS = {
    "comparisons": ["硝酸", "記念", "困難", "幸福", "幸せ", "始まり", "不正",
                    "座る", "根", "災難", "戦争", "被害", "損害", "税", "税金",
                    "課税", "規律", "順序", "順", "整理", "制度", "方法", "規則",
                    "名前", "名", "ほめる"],
    "recognition": ["祥い", "禅る", "禅譲", "災い", "禍", "称える", "唱える",
                    "称める", "詳らか", "静か", "秤", "量る"],
}
ADDITIONAL_IDS = {"暗礁": ["2089170"], "発祥": ["1477530"]}
REUSES = {
    "ほめる": {"spelling": "称める", "entryId": "1603550", "senses": [1],
             "senseNumber": 1, "rare": True},
}
COMMON_EXTRA = {"硫": ["硫黄"], "称": ["ほめる"]}
SUPPORT_SPELLINGS = {}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("碑", "ヒ"): "In きねんひ, 記念 supplies きねん and 碑 supplies ひ.",
    ("祥", "ショウ"): "発祥 is はっしょう with a small っ; 不祥事 is ふしょうじ.",
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "硫黄": ("いおう", "1552840", [1], "sulfur", "jukujikun",
             "noun, chemistry", [], """
## Meaning

硫黄 is sulfur, the chemical element. The reading taught here is いおう.

- 図鑑で硫黄の写真を見た。 (ずかんでいおうのしゃしんをみた。) — I saw a photograph of sulfur in an illustrated reference book.
- この標本は硫黄です。 (このひょうほんはいおうです。) — This specimen is sulfur.

The second sentence identifies a specimen; 硫黄の写真 in the first means a photograph of the substance.

## How the kanji combine

@硫 supplies the sulfur association and @黄 yellow, a useful reminder of sulfur's familiar yellow form. Learn **いおう as the whole special reading**. Do not construct it from リュウ + コウ or assign い as a general reading of 硫.

## Synonyms and antonyms

&硫酸 (りゅうさん) is sulfuric acid, a different substance. Shared 硫 does not make the two chemical names interchangeable.

## Distinctive meaning

Keep the final おう in いおう. The dictionary also records ゆおう for this spelling; this article uses いおう as its primary reading. The special reading does not supply a rule for pronouncing other words containing 硫 or 黄.
"""),
    "硫酸": ("りゅうさん", "1552880", [1], "sulfuric acid", "kango",
             "noun, chemistry", [], """
## Meaning

硫酸 means sulfuric acid, the name of a particular chemical substance.

- 教科書に硫酸の説明があった。 (きょうかしょにりゅうさんのせつめいがあった。) — The textbook contained an explanation of sulfuric acid.
- 容器のラベルに「硫酸」と書かれていた。 (ようきのらべるに「りゅうさん」とかかれていた。) — The container's label said "sulfuric acid."

These sentences describe information about a substance, not instructions for handling it.

## How the kanji combine

@硫 contributes sulfur and @酸 acid: the first character specifies the kind of acid. リュウ + サン gives りゅうさん. Keep the small ゅ and the following long vowel in りゅう.

## Synonyms and antonyms

&硫黄 (いおう) is sulfur itself. &硝酸 (しょうさん) is nitric acid. 硫酸 and 硝酸 are different complete names, despite their shared 酸.

## Distinctive meaning

Do not use 硫酸 as the general word for anything acidic. The character 酸 also has a sourness association, but a vocabulary explanation is not a way to identify chemicals by taste.
"""),
    "碑": ("いしぶみ", "1702990", [1], "inscribed stone monument", "wago",
            "noun, monuments", ["記念碑"], """
## Meaning

碑, read いしぶみ here, is a stone monument bearing an inscription, often preserving a memory for later generations.

- 丘の上に古い碑が立っている。 (おかのうえにふるいいしぶみがたっている。) — An old inscribed stone monument stands on the hill.
- 碑に刻まれた文字を読んだ。 (いしぶみにきざまれたもじをよんだ。) — I read the characters carved on the monument.

The first example locates the stone; the second draws attention to its writing.

## How the kanji combine

The single @碑 writes the whole native word いしぶみ. It is not read as a sequence of the character's visible components. The same dictionary family also recognizes the spelling 石文.

## Synonyms and antonyms

&記念碑 (きねんひ) is a commemorative monument or plaque. Its meaning overlaps, but the compound specifically foregrounds commemoration. 石碑 (せきひ) is another word for a stone monument.

## Distinctive meaning

A 碑 is not necessarily a gravestone. It may commemorate a person, event or achievement without marking a burial. The spelling 碑 also has the reading ひ; the primary reading of this article is いしぶみ. In compounds such as 記念碑, use the complete compound reading instead.
"""),
    "記念碑": ("きねんひ", "1223390", [1], "commemorative monument; plaque", "kango",
               "noun, monuments, remembrance", ["碑"], """
## Meaning

記念碑 is a monument or plaque commemorating a person, event or achievement.

- 公園に記念碑が建てられた。 (こうえんにきねんひがたてられた。) — A commemorative monument was erected in the park.
- 私たちは記念碑の前で写真を撮った。 (わたしたちはきねんひのまえでしゃしんをとった。) — We took a photograph in front of the monument.

In the first sentence, に marks the location where the monument was erected. In the second, の前で identifies where the photograph was taken.

## How the kanji combine

@記 concerns recording and @念 remembrance; together &記念 (きねん) means commemoration. That whole element modifies @碑, an inscribed monument: 記念 + 碑, きねん + ひ.

## Synonyms and antonyms

&碑 (いしぶみ) overlaps as an inscribed stone monument. 記念 can also name a keepsake or an act of commemoration; it does not by itself mean a monument.

## Distinctive meaning

The word identifies what the object commemorates, not necessarily a burial. Learn きねんひ with the final ひ; the separate native reading いしぶみ is not substituted into this compound.
"""),
    "暗礁": ("あんしょう", "1154580", [1, 2], "sunken reef; unforeseen difficulty", "kango",
             "noun, navigation, difficulties", ["困難", "障害"], """
## Meaning

暗礁 is a submerged reef or rock. Figuratively it can be an unforeseen difficulty that obstructs progress.

- 船が暗礁に乗り上げた。 (ふねがあんしょうにのりあげた。) — The ship ran aground on a reef.
- 交渉が暗礁に乗り上げた。 (こうしょうがあんしょうにのりあげた。) — The negotiations ran into a serious obstacle.

The same expression 暗礁に乗り上げる (あんしょうにのりあげる) can describe a literal grounding or figurative difficulty. The subject tells you which scene is meant.

## How the kanji combine

@暗 contributes hidden or not readily visible here, and @礁 a reef or rock near the water surface. The first character qualifies the reef. アン + ショウ gives あんしょう.

## Synonyms and antonyms

&座礁 (ざしょう) names running aground, not the reef itself. &困難 (こんなん) is broader difficulty or hardship; the figurative 暗礁 image particularly suggests an obstacle to progress.

## Distinctive meaning

The literal word does not mean that a reef appears only at night. Nor does the negotiation example imply that a real ship is involved. Keep the noun and the whole idiomatic expression distinct.
"""),
    "座礁": ("ざしょう", "1614950", [1], "running aground; stranding", "kango",
             "noun, suru-verb, navigation", [], """
## Meaning

座礁 means running aground or becoming stranded, especially of a ship. 座礁する is intransitive: **船が座礁する**, "a ship runs aground."

- 貨物船が浅瀬で座礁した。 (かもつせんがあさせでざしょうした。) — A cargo ship ran aground in shallow water.
- 座礁した船の写真が新聞に載った。 (ざしょうしたふねのしゃしんがしんぶんにのった。) — A photograph of the grounded ship appeared in the newspaper.

In the second example, 座礁した modifies 船: it identifies the ship that ran aground.

## How the kanji combine

@座 suggests settling or sitting and @礁 a reef. Together they provide an image for a ship coming to rest on an obstruction: ザ + ショウ, ざしょう. The established word also covers grounding on a shoal, not only on a rocky reef.

## Synonyms and antonyms

&暗礁 (あんしょう) names a submerged reef and also an unforeseen difficulty. 暗礁に乗り上げる can describe the ship's grounding; 座礁 names the event rather than the physical reef.

## Distinctive meaning

座礁 does not itself mean sinking. A ship can be grounded without going under water. The dictionary also lists 坐礁 as a rare spelling; this article uses 座礁.
"""),
    "福祉": ("ふくし", "1501060", [1], "welfare; well-being", "kango",
             "noun, society, support", ["幸福", "幸せ"], """
## Meaning

福祉 means welfare or well-being. It is useful for discussing support and services that help people live securely.

- 市は高齢者の福祉に力を入れている。 (しはこうれいしゃのふくしにちからをいれている。) — The city is putting effort into the welfare of older people.
- 大学で福祉について学んでいる。 (だいがくでふくしについてまなんでいる。) — I am studying welfare at university.

高齢者の福祉 identifies whose welfare is concerned. 福祉について marks welfare as the topic of study.

## How the kanji combine

@福 contributes good fortune or well-being and @祉 blessing or well-being. Their related meanings reinforce the favorable conditions of people's lives. The primary reading here is フク + シ, ふくし.

## Synonyms and antonyms

&幸福 (こうふく) and &幸せ (しあわせ) overlap in happiness and well-being. 福祉 often directs attention to support arrangements and services; it is not simply another adjective to insert into 幸せな生活, "a happy life."

## Distinctive meaning

The word is broader than a single cash benefit and does not specify one eligibility rule or provider. The dictionary also records ふくち as a reading of 福祉; this article teaches ふくし without declaring the alternative incorrect.
"""),
    "発祥": ("はっしょう", "1477520", [1], "origin; beginning", "kango",
             "noun, suru-verb, origins", ["始まり", "元", "開始"], """
## Meaning

発祥 concerns the origin or beginning of something, such as a custom or activity. **発祥の地** (はっしょうのち) means its place of origin.

- この町は、その祭りの発祥の地として知られている。 (このまちは、そのまつりのはっしょうのちとしてしられている。) — This town is known as the birthplace of that festival.
- その踊りの発祥について調べた。 (そのおどりのはっしょうについてしらべた。) — I researched the origin of that dance.

The first example identifies a place; the second asks about an origin without necessarily reducing it to one location. 発祥地 (はっしょうち) is a related noun for a place of origin.

## How the kanji combine

@発 has an arising or beginning association, and @祥 an auspicious sign. The dictionary records older imperial and auspicious-sign senses, but the modern origin sense is the one selected here. Do not translate every 発祥 as a lucky omen.

ハツ + ショウ becomes はっしょう, with a small っ before しょ.

## Synonyms and antonyms

&始まり (はじまり) broadly names a beginning or start. 発祥 is particularly useful when discussing where or how a practice originated, rather than merely the scheduled start of today's event.

## Distinctive meaning

Calling a place 発祥の地 is a claim about origins, not proof that the activity is now most popular there. The word does not by itself establish the historical accuracy of that claim.
"""),
    "不祥事": ("ふしょうじ", "1492930", [1], "scandal; misconduct", "kango",
               "noun, conduct, organizations", ["不正"], """
## Meaning

不祥事 means a scandal, impropriety or incident of misconduct.

- 会社は不祥事について謝罪した。 (かいしゃはふしょうじについてしゃざいした。) — The company apologized for the scandal.
- 不祥事の再発を防ぐ対策が必要だ。 (ふしょうじのさいはつをふせぐたいさくがひつようだ。) — Measures to prevent a recurrence of the misconduct are needed.

In the second sentence, 不祥事の再発 is the recurrence to be prevented; it is not a claim that prevention has already succeeded.

## How the kanji combine

@不 contributes negation, @祥 auspiciousness and @事 an affair or event. The established compound names a disgraceful or improper affair: フ + ショウ + ジ, ふしょうじ.

## Synonyms and antonyms

&不正 (ふせい) overlaps in wrongdoing or dishonesty. 不祥事 presents an affair as scandalous or improper; 不正 can also describe improper conduct or an irregularity without focusing on a public scandal.

## Distinctive meaning

Do not use the literal character associations to translate any inconvenient weather or unlucky day as 不祥事. In the uses taught here, the focus is misconduct or a discreditable affair. The noun alone does not establish a particular legal offense.
"""),
    "禅": ("ぜん", "1396420", [1, 2], "Zen Buddhism; meditation", "kango",
            "noun, Buddhism", ["座禅"], """
## Meaning

禅 can mean meditative practice in Buddhism or Zen Buddhism itself. Context determines whether the focus is the practice or the tradition.

- 禅に関する本を読んだ。 (ぜんにかんするほんをよんだ。) — I read a book about Zen.
- 大学で禅の歴史を学んだ。 (だいがくでぜんのれきしをまなんだ。) — I studied the history of Zen at university.

禅の歴史 in the second sentence concerns the tradition's history, not simply how long one meditation session lasted.

## How the kanji combine

This is the single @禅 with the on reading ゼン. There is no two-character compound to split. The dictionary connects the meditation sense with 禅那 (ぜんな) and the tradition sense with 禅宗 (ぜんしゅう).

## Synonyms and antonyms

&座禅 (ざぜん) specifically names seated Zen meditation. It overlaps with the practice sense but is not a replacement for every reference to Zen Buddhism.

## Distinctive meaning

Japanese 禅 is not a general adjective meaning fashionable, minimal or relaxed. The character also has a separate historical throne-transfer branch, seen in 禅譲 (ぜんじょう); that is not the Buddhist word sense selected in this article.
"""),
    "座禅": ("ざぜん", "1291910", [1], "seated Zen meditation", "kango",
             "noun, Buddhism, practice", ["禅"], """
## Meaning

座禅 is seated Zen meditation. **座禅を組む** (ざぜんをくむ) is a useful expression for practicing it.

- 寺で座禅を組んだ。 (てらでざぜんをくんだ。) — I practiced seated Zen meditation at a temple.
- 座禅の体験会に参加した。 (ざぜんのたいけんかいにさんかした。) — I attended an introductory session of seated Zen meditation.

The first sentence names the practice itself. The second names participation in an event; it does not specify every activity that happened there.

## How the kanji combine

@座 contributes sitting and @禅 meditation: the first element specifies the seated form of the practice. ザ + ゼン gives ざぜん.

## Synonyms and antonyms

&禅 (ぜん) has a broader meditation sense and can also mean Zen Buddhism. &座る (すわる) simply means sitting or taking a seated position; sitting down does not by itself constitute 座禅.

## Distinctive meaning

The dictionary describes the practice as usually cross-legged, but the word is not a complete set of posture instructions. 坐禅 is another recognized spelling of the same word; it is not a separate kind of meditation merely because the first character differs.
"""),
    "禍根": ("かこん", "1194410", [1], "root of trouble", "kango",
             "noun, causes, difficulties", ["根"], """
## Meaning

禍根 is a root or source of trouble: something that can give rise to misfortune.

- この問題を放置すると、将来に禍根を残すおそれがある。 (このもんだいをほうちすると、しょうらいにかこんをのこすおそれがある。) — Leaving this problem unresolved risks leaving a source of future trouble.
- 争いの禍根を断つために話し合った。 (あらそいのかこんをたつためにはなしあった。) — We talked in order to eliminate the root of the conflict.

禍根を残す (かこんをのこす) means leaving a source of trouble; 禍根を断つ (かこんをたつ) means cutting it off. In the second example, ために states a purpose, not proof that the talks succeeded.

## How the kanji combine

@禍 contributes calamity or misfortune and @根 a root or underlying source. The first character specifies what the root can produce: カ + コン, かこん.

## Synonyms and antonyms

&根 (ね) has a broader figurative source or cause sense as well as a physical-root sense. &災難 (さいなん) names a misfortune that befalls someone, whereas 禍根 draws attention to its underlying source.

## Distinctive meaning

禍根 is negative: it is not a neutral word for every origin. The first example concerns the risk of future trouble, so the noun does not require the resulting misfortune to have already occurred.
"""),
    "戦禍": ("せんか", "1390160", [1], "ravages of war; war damage", "kango",
             "noun, war, damage", ["被害", "損害"], """
## Meaning

戦禍 means the damage, devastation or suffering caused by war.

- その町は戦禍を免れた。 (そのまちはせんかをまぬがれた。) — That town escaped the ravages of war.
- 博物館には戦禍を伝える写真が展示されている。 (はくぶつかんにはせんかをつたえるしゃしんがてんじされている。) — The museum displays photographs conveying the devastation of war.

The first example says the town escaped that harm. The second concerns photographs documenting it.

## How the kanji combine

@戦 contributes war or battle and @禍 calamity. The first character identifies the cause of the calamity: セン + カ, せんか.

## Synonyms and antonyms

&戦争 (せんそう) names war itself. &被害 (ひがい) and &損害 (そんがい) overlap in harm or damage but do not by themselves identify war as the cause.

## Distinctive meaning

戦禍 is broader than a count of damaged buildings and does not identify a particular weapon or perpetrator. It can concern human suffering as well as physical destruction. Learn it as the consequences-of-war word, not as a general synonym for every battle.
"""),
    "租税": ("そぜい", "1396900", [1], "taxes; taxation", "kango",
             "noun, government, money", ["税", "税金", "課税"], """
## Meaning

租税 means taxes or taxation. It is useful when discussing taxes as a public or institutional matter.

- 租税は公共サービスを支える財源の一つだ。 (そぜいはこうきょうサービスをささえるざいげんのひとつだ。) — Taxes are one source of funding for public services.
- 授業で租税の役割について学んだ。 (じゅぎょうでそぜいのやくわりについてまなんだ。) — We learned about the role of taxation in class.

租税の役割 means the role of taxes or taxation. Neither sentence identifies one particular tax rate.

## How the kanji combine

@租 and @税 both contribute tax-related meanings. Their related meanings reinforce the general taxation concept: ソ + ゼイ, そぜい. The characters do not require dividing the word into two separate payments.

## Synonyms and antonyms

&税 (ぜい) and &税金 (ぜいきん) overlap as tax or tax money. &課税 (かぜい) foregrounds imposing or assessing a tax and can also refer to the tax imposed.

## Distinctive meaning

租税 is not simply a fee for any service. It also does not tell you whether a tax has already been paid. Use the complete statement to distinguish the tax system, a tax obligation and an actual payment.
"""),
    "秩序": ("ちつじょ", "1422520", [1], "order; regularity; discipline", "kango",
             "noun, organization, society",
             ["規律", "順序", "順", "整理", "制度", "方法", "規則"], """
## Meaning

秩序 is an orderly arrangement, regularity or discipline. It can concern a coherent sequence or the order maintained in a group or society.

- 会場では秩序が保たれていた。 (かいじょうではちつじょがたもたれていた。) — Order was maintained at the venue.
- 研究者は自然界の秩序について説明した。 (けんきゅうしゃはしぜんかいのちつじょについてせつめいした。) — The researcher explained order in the natural world.

The first example concerns organized behavior; the second concerns patterns or regularity, not people obeying an instruction.

## How the kanji combine

@秩 and @序 both have order or sequence associations. Their related meanings reinforce orderly arrangement: チツ + ジョ, ちつじょ. Keep つ followed by the small-ょ combination じょ.

## Synonyms and antonyms

&規律 (きりつ) overlaps in discipline and regulated conduct. &順序 (じゅんじょ) emphasizes order or sequence. These are useful tendencies, not a rule that 秩序 can never concern sequence. &整理 (せいり) names sorting or putting things in order, rather than just the orderly state.

## Distinctive meaning

English "order" here is not a purchase request or merely a command. Dictionary glosses such as "system" and "method" concern organized arrangement; they do not make 秩序 a free substitute for every use of 制度 (せいど) or 方法 (ほうほう). Use the surrounding noun and verb to determine the intended sense.
"""),
    "名称": ("めいしょう", "1531620", [1], "name; designation", "kango",
             "noun, names", ["名前", "名"], """
## Meaning

名称 is a name or designation given to something. It is useful for names of organizations, facilities, products and other things.

- 施設の名称が変わった。 (しせつのめいしょうがかわった。) — The facility's name changed.
- 申込書に会社の名称を書いた。 (もうしこみしょにかいしゃのめいしょうをかいた。) — I wrote the company's name on the application form.

In the first sentence, が marks the name that changed. In the second, を marks the name written, while に marks the form on which it was written.

## How the kanji combine

@名 contributes name and @称 calling or naming. Their related meanings reinforce the name or designation: メイ + ショウ, めいしょう.

## Synonyms and antonyms

&名前 (なまえ) is the broader everyday name word. &名 (な) also means a name and has additional renown senses. Their name meanings overlap with 名称; they are not mutually exclusive categories of named things.

## Distinctive meaning

名称 often suits written explanations or discussion of what something is called. It does not by itself prove that the name is officially registered. For a simple personal introduction, お名前 is the useful model rather than mechanically replacing 名前 with 名称.
"""),
    "称賛": ("しょうさん", "1594920", [1], "praise; admiration", "kango",
             "noun, suru-verb, evaluation", ["ほめる"], """
## Meaning

称賛 means praise or admiration. With する it is transitive: the person, quality or achievement praised can take を.

- 彼女の勇気を称賛した。 (かのじょのゆうきをしょうさんした。) — I praised her courage.
- 作品は多くの人から称賛を受けた。 (さくひんはおおくのひとからしょうさんをうけた。) — The work received praise from many people.

The first example expresses praising a quality. The second uses 称賛を受ける, "receive praise," with から identifying who supplied it.

## How the kanji combine

@称 and @賛 both contribute praise here. Their related meanings reinforce the positive evaluation: ショウ + サン, しょうさん.

## Synonyms and antonyms

&ほめる means praising or complimenting and overlaps with 称賛する. The dictionary also recognizes 賞賛 as a spelling of this same praise word; the different first character does not establish two separate kinds of praise.

## Distinctive meaning

称賛 can be conveyed by someone's words or by the response to an achievement; it does not necessarily mean awarding a prize. Nor does praising someone's courage mean agreeing with every decision that person made.
"""),
}

# title, distractors, direct exclusions, selected examples, meaning, mnemonic, notes, source-only rows
cards = {
    "硫": ("sulfur", ["流", "硝", "砕"], [],
        {"リュウ": ["硫酸"]},
        "硫 occurs in sulfur-related vocabulary. &硫酸 is sulfuric acid and &硫黄 sulfur. 石 is the stone radical on the left.",
        "Compare the right-hand shape with 流 and replace its water side with 石. Imagine a labeled yellow mineral specimen. This is a memory aid, not a chemical formula or a historical derivation.",
        "- @流 means flow, @硝 has saltpeter and gunpowder associations, and @砕 means crushing or breaking into pieces.\n- 硫黄 is the whole special reading いおう; it does not give 硫 a general reading い. The linked 硫酸, りゅうさん, supplies the selected リュウ example.\n- Kanjipedia also lists the outside-table on reading ル. It is recognition information, not an added frozen-metadata or practice reading.",
        {}),
    "碑": ("inscribed monument", ["卑", "砕", "硝"], [],
        {"ヒ": ["記念碑"], "いしぶみ": ["碑"]},
        "碑 concerns a stone bearing an inscription, often a monument. &碑 (いしぶみ) is the native word; &記念碑 (きねんひ) specifies a commemorative monument or plaque. The left-side radical is 石.",
        "Notice 石 beside 卑 and imagine an inscription on a standing stone. This is a modern-shape memory aid, not a derivation from 'lowly stone'.",
        "- @卑 means lowly or despicable, @砕 crushing, and @硝 saltpeter or gunpowder. Similar components do not give them a monument meaning.\n- The modern 碑 has 14 strokes. A dictionary's separately displayed older form can have a different count; do not apply that count to this card.\n- A 碑 is not necessarily a grave marker. Keep the whole readings いしぶみ and きねんひ distinct.",
        {}),
    "礁": ("reef; submerged rock", ["焦", "硝", "砕"], ["岩", "石"],
        {"ショウ": ["暗礁", "座礁"]},
        "礁 concerns a reef or rock at or near the water surface. &暗礁 is a submerged reef, while &座礁 names running aground. 石 is the stone radical on the left.",
        "Find 石 beside 焦 and picture a rocky reef on a navigation chart. The scene is a memory aid, not a claim that reefs are scorched stones.",
        "- @焦 means scorching or impatience, @硝 has chemical associations, and @砕 means crushing. Their meanings do not become reef meanings because of a shared part.\n- @岩 and @石 overlap in the rock or stone idea; the complete word tells you whether a reef is meant.\n- Kanjipedia also records かくれいわ outside the standard-use readings. The frozen metadata has no kun entry; the practice anchor here is ショウ.",
        {}),
    "祉": ("blessing; well-being", ["社", "祖", "礼"], ["福", "幸", "祥", "吉"],
        {"シ": ["福祉"]},
        "祉 concerns blessing or well-being. &福祉 (ふくし) is the useful modern compound for welfare. The canonical radical 示 appears in its left-side form 礻.",
        "Find 礻 beside 止 and imagine pausing at a sign about people's well-being. This is a memory image, not a derivation from 'stop'.",
        "- @福, @幸, @祥 and @吉 overlap in blessing, good fortune or auspiciousness. The compound 福祉 concerns welfare, not only luck.\n- @社 concerns a company or shrine, @祖 ancestors, and @礼 bows or thanks. Distinguish their right sides from 止 in 祉.\n- Kanjipedia also records さいわい as an outside-table kun reading. The linked 福祉 article records ふくち as a separate dictionary reading of that whole word; this card selects シ through ふくし.",
        {}),
    "祥": ("auspicious sign; good fortune", ["洋", "群", "税"], ["福", "幸", "祉", "吉", "兆"],
        {"ショウ": ["発祥", "不祥事"]},
        "祥 is associated with auspicious signs and good fortune. &発祥 now commonly concerns origins, while &不祥事 is a scandal or improper affair. The established word meaning matters; the character does not make every compound positive. 示 appears as 礻 on the left.",
        "Find 礻 beside 羊 and imagine a sheep beside a good-omen sign. This is a modern-shape mnemonic, not a historical explanation.",
        "- @福, @幸, @祉 and @吉 overlap in good fortune; @兆 also concerns a sign or omen. @洋 means ocean or Western style, @群 a flock or crowd, and @税 tax.\n- The source-only rows distinguish an attested spelling from character glosses. Do not turn every dictionary gloss into a new everyday spelling.\n- [Jitsu's historical character entry](https://kotobank.jp/word/%E7%A5%A5-508856) supports old good/auspicious and detailed/clear glosses. Kanjipedia's header does not independently list よい or つまびらか.",
        {
            "さいわ.い": ("祥い (さいわい) — an auspicious sign or appearance, an outside-table spelling verified by [Kanjipedia](https://www.kanjipedia.jp/kotoba/0003384800). 祥 writes さいわ and い remains kana; recognition only here.", []),
            "きざ.し": ("きざし — a sign or omen, recorded as a character reading by Kanjipedia. The frozen dot notation is retained, but this card does not invent a modern model word 祥し. Source-only recognition.", []),
            "よ.い": ("よい — good or auspicious in the historical character-gloss tradition; Jitsu records older ヨシ. This is not a recommendation to replace ordinary よい with a new spelling. Source-only.", []),
            "つまび.らか": ("つまびらか — detailed or clear, a historical gloss associated with @詳. Jitsu records this connection; it does not establish an ordinary modern spelling 祥らか. Source-only.", ["2106780"]),
        }),
    "禅": ("Zen; meditation", ["単", "弾", "税"], ["静"],
        {"ゼン": ["禅", "座禅"]},
        "禅 concerns Buddhist meditation and Zen Buddhism. &座禅 specifies seated Zen meditation. A separate historical sense concerns an emperor yielding the throne. 示 appears as 礻 on the left.",
        "Notice 礻 beside the 単-shaped component and imagine one quiet meditation space. This is a modern memory cue, not an account of the character's origin.",
        "- @単 means single or simple, @弾 has bullet, instrument-playing and bouncing senses, and @税 concerns tax. Their related outlines do not mean Zen.\n- @静 is the normal character in 静か (しずか), quiet. The historical しずか gloss below does not make 禅か a model modern spelling.\n- 禅譲 is ぜんじょう, including in the actual Kanjipedia word entry; do not use it as a セン example. Source-only means retained for recognition, not selected for reading questions.",
        {
            "セン": ("セン is an additional dictionary on reading, marked outside the standard-use table by Kanjipedia. No modern practice example is asserted for it here; 禅譲 is ぜんじょう, not せんじょう.", ["1802290"]),
            "しずか": ("しずか — a historical character gloss connected with Buddhist contemplation in [Jitsu](https://kotobank.jp/word/%E7%A6%85-87959). It is not a recommendation to substitute 禅 for 静か. Source-only.", ["1381820"]),
            "ゆず.る": ("禅る (ゆずる) — an emperor yields the throne, an outside-table spelling verified by [Kanjipedia](https://www.kanjipedia.jp/kotoba/0004148500). 禅 writes ゆず and る remains kana; not a general everyday give-away example.", []),
        }),
    "禍": ("calamity; misfortune", ["渦", "過", "福"], ["災", "厄", "凶", "害", "難", "損"],
        {"カ": ["禍根", "戦禍"]},
        "禍 concerns calamity or misfortune. &禍根 is a source of trouble and &戦禍 the ravages of war. The radical 示 appears as 礻 on the left.",
        "Compare the box-like right side with 渦 and 過, but keep the 礻 side. Imagine a warning label about misfortune. This is a modern-shape memory aid, not an etymology.",
        "- @災 and @厄 overlap in calamity; @凶 in ill fortune; @害, @難 and @損 in harm, trouble or loss. Different short labels are not enough to separate all these meaning choices.\n- @渦 means a whirlpool and @過 going beyond or passing. @福 is good fortune, a useful contrast with 禍.\n- Kanjipedia also lists まが. JMdict's 禍/まが family is archaic; it is not the music word 曲 (きょく). No shared-spelling reuse is made between those unrelated words.",
        {"わざわい": ("禍 (わざわい) — calamity or misfortune, an alternate spelling in the 災い family. It is not marked rare there; source-only here means recognition rather than a reading-quiz selection.", ["1295080", "2261020"])}),
    "租": ("tax; rent", ["祖", "相", "私"], ["税", "賃", "借"],
        {"ソ": ["租税"]},
        "租 has tax or tribute associations and also a paid-rental branch. &租税 (そぜい) is taxes or taxation. 禾 is the grain-shaped radical on the left.",
        "Find 禾 beside 且 and picture a record of a harvest payment. This is a modern memory aid, not a claim that all taxes are paid in grain.",
        "- @税 overlaps in taxation, @賃 in rent or payment, and @借 in paid borrowing. The complete word determines which branch applies.\n- @祖 means ancestor, @相 mutual relationship or aspect, and @私 private or I. 租 has 禾, not the 礻 of 祖 or the 木 of 相.\n- Kanjipedia also records みつぎ and ちんがり outside the standard-use readings. These remain recognition information, not additions to the frozen metadata or new practice keys.",
        {}),
    "秩": ("order; regularity", ["鉄", "私", "秋"], ["序", "順", "整", "規", "律", "位"],
        {"チツ": ["秩序"]},
        "秩 concerns order or an orderly arrangement. &秩序 (ちつじょ) is the main modern anchor here. The character dictionary also records official rank and pay senses. 禾 is the radical on the left.",
        "Notice 禾 beside 失 and imagine grain bundles arranged in order. This is a modern memory aid, not a claim that 失 means order.",
        "- @序 and @順 overlap in order, @整 in putting in order, @規 and @律 in rules or regulation, and @位 in rank. These are related meanings, not safe contrasts based solely on different titles.\n- @鉄 means iron, @私 private or I, and @秋 autumn. Compare 鉄's 金 side with the 禾 in 秩; both have a 失-shaped right side.\n- Kanjipedia also records ついで and ふち as outside-table character readings. The practice example uses チツ, with the full-sized つ in ちつじょ.",
        {}),
    "称": ("name; praise", ["秒", "秋", "税"], ["名", "呼", "賛"],
        {"ショウ": ["名称", "称賛"]},
        "称 has naming and praising branches, illustrated by &名称 and &称賛. It also occurs in weighing or matching vocabulary. 禾 is the grain-shaped radical on the left.",
        "Notice 禾 beside the 尔-shaped right part and imagine a label naming a grain sample. This is a modern-shape memory cue, not a historical account.",
        "- @名 overlaps in naming, @呼 in calling, and @賛 in praise. @秒 is a second of time, @秋 autumn, and @税 tax.\n- Two different words are written 称える: たたえる, praise, and となえる, call or name. Do not import the chanting and advocacy meanings of 唱える merely because it also reads となえる.\n- The table separates verified word spellings from historical character glosses. [Jitsu](https://kotobank.jp/word/%E7%A7%B0-530339) supports the older weighing, raising and matching glosses; it is not evidence that every imagined modern spelling is idiomatic.",
        {
            "たた.える": ("称える (たたえる) — praise or extol. 称 writes たた and える remains kana. A verified word, retained for recognition rather than a selected practice key here.", ["1351230"]),
            "とな.える": ("称える (となえる) — call or name. This is a separate dictionary family from both たたえる and 唱える/となえる. 称 writes とな and える remains kana; source-only here.", ["1351240", "1347490"]),
            "あ.げる": ("あげる — raise or lift in the historical character-gloss tradition. No modern model word 称げる was verified in the pinned query; do not substitute it for ordinary 上げる. Source-only.", []),
            "かな.う": ("かなう — match or be in proportion, a character gloss verified by Kanjipedia and Jitsu. This is not a model spelling for every modern かなう. Source-only.", []),
            "はか.り": ("はかり — scales or balance in Jitsu's historical glosses. The frozen dot notation is preserved, not treated as proof of a modern noun spelling 称り. Source-only.", ["1474220"]),
            "はか.る": ("はかる — weigh, a character reading recorded by Kanjipedia and Jitsu. The source-only treatment does not invent a modern model spelling 称る or change the usual 量る spelling.", ["1600650"]),
            "ほめ.る": ("Rare 称める (ほめる) — praise or compliment; see &ほめる. Here 称 writes ほ and める remains kana, despite the frozen metadata's dot position. The primary article remains ほめる; recognition only.", ["1603550"]),
        }),
}
