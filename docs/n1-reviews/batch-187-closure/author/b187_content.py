"""Off-runtime B187 definitions; review and verified delivery remain required."""
BASE = "2992cfd92059e193779106e2596375667db0a8b0"
MEMBERS = list("羅翁耐聖聴肖肝肢肥肪")
WEBLIO_WORDS = set()
ADDITIONAL_FORMS = {
    "comparisons": ["おじいさん", "年寄り", "忍ぶ", "耳", "見る", "要点",
                    "大事", "重大", "育てる", "中心", "姿", "絵", "図"],
    "literalCompounds": ["耐震性", "耐震工事", "工事", "肖像画", "聖人", "老翁"],
}
ADDITIONAL_IDS = {
    "網羅": ["1167180"],
    "羅列": ["1558340"],
    "耐震": ["1410380", "1278130", "1410350", "1410390"],
    "聖書": ["1380380", "1251620"],
    "神聖": ["2084380"],
    "聴覚": ["1428950"],
    "視聴": ["1312520"],
    "肖像": ["1351470"],
    "四肢": ["1328080"],
    "肥料": ["1186920"],
    "肥やす": ["1409790"],
    "聞く": ["2843441"],
}
REUSES = {
    "たえる": {"spelling": "耐える", "entryId": "1211310", "senses": [1, 2],
             "senseNumber": 1, "rare": False, "recognitionOnly": False},
    "聞く": {"spelling": "聴く", "entryId": "1591110", "senses": [2, 3],
           "senseNumber": 2, "rare": False, "recognitionOnly": False,
           "supportGloss": "listen; ask in official contexts"},
    "太る": {"spelling": "肥る", "entryId": "1408220", "senses": [1],
           "senseNumber": 1, "rare": True, "recognitionOnly": True},
}
COMMON_EXTRA = {"肥": ["太る"]}
SUPPORT_SPELLINGS = {}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("肝", "カン"): "肝心 is かんじん: 心's シン is voiced to ジン in this word.",
    ("肥", "こ.える"): "肥 writes こ; える stays in kana.",
    ("肥", "こ.やす"): "肥 writes こ; やす stays in kana.",
    ("肥", "こ.やし"): "肥 writes こ; やし stays in kana. This is a noun.",
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "網羅": ("もうら", "1534450", [1], "comprehensive coverage", "kango",
            "noun, suru-verb, transitive, information", [], """
## Meaning

網羅 means covering or including all the relevant items in a range. 網羅する is transitive: what is covered takes を.

- この一覧は必要な項目を網羅している。 (このいちらんはひつようなこうもくをもうらしている。) — This list covers all the necessary items.
- 関連する資料を網羅的に調べた。 (かんれんするしりょうをもうらてきにしらべた。) — I surveyed the relevant materials comprehensively.

網羅的 (もうらてき) describes comprehensive coverage. The range still comes from context: "all the necessary items" is not "everything in the world."

## How the kanji combine

@網 and @羅 both have a net association. As a meaning aid, imagine gathering the whole relevant set into a net. The established information-related meaning is comprehensive inclusion, not physically wrapping the information: モウ + ラ, もうら.

## Synonyms and antonyms

&羅列 (られつ) is listing or enumeration. A list can be incomplete, so 羅列 does not itself promise 網羅. &覆う (おおう), covering something such as a surface, is not a general substitute for exhaustively including information.

## Distinctive meaning

網羅 emphasizes breadth of coverage, not the depth or quality of the explanation. A document can cover all the required topics briefly. Whether it really omits nothing is a claim to check, not a guarantee supplied by the word.
"""),
    "羅列": ("られつ", "1547580", [1], "listing; enumeration", "kango",
            "noun, suru-verb, information", ["並べる"], """
## Meaning

羅列 is listing or enumeration. With 羅列する, the listed items can take を; the word can also describe items appearing in a list.

- 名前を順番に羅列した。 (なまえをじゅんばんにられつした。) — I listed the names in order.
- 理由の羅列だけでは、説明が足りない。 (りゆうのられつだけでは、せつめいがたりない。) — Merely listing the reasons is not enough of an explanation.

The second sentence criticizes a bare list; 羅列 itself need not always be criticism.

## How the kanji combine

@羅 contributes arranging or spreading out, and @列 a row or series. Together they suggest setting items out in sequence: ラ + レツ, られつ.

## Synonyms and antonyms

&並べる (ならべる) can mean arranging things in a line and also listing points. 列挙 (れっきょ) is another enumeration word. &網羅 (もうら) instead emphasizes covering the whole relevant range.

## Distinctive meaning

A 羅列 may be orderly or poorly explained; it is not necessarily random. Learn the distinction between listing items, explaining their relationships, and covering every relevant item. These are different properties of a piece of writing.
"""),
    "翁": ("おきな", "1576720", [1], "venerable old man", "wago",
           "noun, people, literature", ["老人", "年寄り", "おじいさん"], """
## Meaning

翁 (おきな) is an old man, with a respectful or venerable association. It is especially useful for recognizing story and cultural language rather than as a routine way to address an older stranger.

- 物語に翁が登場する。 (ものがたりにおきながとうじょうする。) — An old man appears in the story.
- 翁は静かにうなずいた。 (おきなはしずかにうなずいた。) — The old man nodded quietly.

These are narrative examples. The word does not mean that the man is the speaker's grandfather.

## How the kanji combine

The single @翁 writes the whole native word おきな. There is no kana ending to separate off. Its other reading おう also occurs in the dictionary and in a respectful suffix; that is not the reading used in these examples.

## Synonyms and antonyms

&老人 (ろうじん) and &年寄り (としより) refer to an elderly person without specifying a man. &おじいさん can mean a grandfather or an elderly man. The shared age association does not erase their differences in gender, relationship and register.

## Distinctive meaning

Kanjipedia also records 翁 as a Noh mask and the associated ceremonial performance. Here the examples teach the person sense. Neither the respectful dictionary sense nor an English "venerable" gloss makes it an appropriate form of address in every situation.
"""),
    "忍耐": ("にんたい", "1467500", [1], "endurance; patience", "kango",
            "noun, suru-verb, transitive, endurance",
            ["我慢", "こらえる", "たえる", "凌ぐ", "忍ぶ"], """
## Meaning

忍耐 is endurance, perseverance or patience in the face of difficulty. It is a noun and can take する.

- この作業には忍耐が必要だ。 (このさぎょうにはにんたいがひつようだ。) — This task requires patience.
- 長い練習の間、彼女は忍耐を示した。 (ながいれんしゅうのあいだ、かのじょはにんたいをしめした。) — She showed perseverance throughout the long practice.

忍耐が必要だ says patience is needed; 忍耐を示す says someone demonstrates it.

## How the kanji combine

@忍 and @耐 both contribute enduring or bearing difficulty. This is a reinforcing combination: ニン + タイ, にんたい. 忍's separate secrecy association does not make this a word about hiding.

## Synonyms and antonyms

&我慢 (がまん) overlaps in enduring discomfort and can emphasize holding back a desire. &たえる is a verb for enduring or withstanding; it can also describe objects resisting heat or pressure. These are useful contrasts, not absolute divisions.

## Distinctive meaning

忍耐 names a quality or act of endurance, not a judgment that every hardship should be tolerated. In practical conversation, explain what someone is bearing and why rather than assuming that endurance is always beneficial.
"""),
    "耐震": ("たいしん", "1410370", [1], "earthquake resistance", "kango",
            "noun, buildings, resistance", [], """
## Meaning

耐震 concerns resistance to earthquakes. It is useful in compound descriptions of buildings, design and construction work.

- この建物は耐震性が高い。 (このたてものはたいしんせいがたかい。) — This building has high earthquake resistance.
- 学校の耐震工事が始まった。 (がっこうのたいしんこうじがはじまった。) — Work to improve the school's earthquake resistance has begun.

耐震性 (たいしんせい) names the resistance property. 耐震工事 (たいしんこうじ) names construction work addressing it.

## How the kanji combine

@耐 contributes withstanding or resisting, and @震 concerns quaking. The first element states resistance to what the second names: タイ + シン, たいしん.

## Synonyms and antonyms

地震 (じしん) names an earthquake itself, not resistance to it. 耐火 (たいか), fire resistance, and 耐熱 (たいねつ), heat resistance, show other things that 耐 can precede.

## Distinctive meaning

English sometimes renders 耐震 as "earthquake-proof." For learning the word, "earthquake-resistant" avoids implying that no earthquake could cause damage. The noun alone supplies no engineering rating, certification or guarantee.
"""),
    "聖書": ("せいしょ", "1380340", [1], "Bible", "kango",
            "noun, religion, books", [], """
## Meaning

聖書 is the Bible in Christian contexts.

- 図書館で聖書を借りた。 (としょかんでせいしょをかりた。) — I borrowed a Bible from the library.
- 日本語の聖書を読んでいる。 (にほんごのせいしょをよんでいる。) — I am reading the Bible in Japanese.

日本語の specifies the language. A translation into a different language does not require changing the basic noun.

## How the kanji combine

@聖 contributes sacred or holy, and @書 a book or written text. This is a modifier-plus-text combination: セイ + ショ, せいしょ. The established word is more specific than the literal components "sacred book."

## Synonyms and antonyms

聖典 (せいてん) means sacred scriptures more broadly; 経典 (きょうてん) is useful for Buddhist scriptures. &教会 (きょうかい), a church, names an institution or building rather than this book.

## Distinctive meaning

Do not use 聖書 as an automatic translation for every religion's sacred text. The usual Christian meaning is the one taught here; the kanji alone do not make those books interchangeable.
"""),
    "神聖": ("しんせい", "1364730", [1], "sacred; holy", "kango",
            "noun, na-adjective, religion", [], """
## Meaning

神聖 describes something as sacred or holy. It is a noun and a na-adjective: 神聖な before a noun, 神聖だ or 神聖です as a predicate.

- この森は神聖な場所とされている。 (このもりはしんせいなばしょとされている。) — This forest is regarded as a sacred place.
- 人々は神聖な儀式に参加した。 (ひとびとはしんせいなぎしきにさんかした。) — The people took part in a sacred ceremony.

場所とされている reports how the place is regarded. The adjective does not identify a particular religion by itself.

## How the kanji combine

@神 contributes a divine association and @聖 sacredness. The related meanings reinforce the sacred quality: シン + セイ, しんせい. This is not a compound naming two separate beings.

## Synonyms and antonyms

聖なる (せいなる) also means holy or sacred before a noun. &神 (かみ) names a deity; it does not have the same grammatical job as 神聖な. &聖書 (せいしょ) is the established name for the Bible, not a general adjective.

## Distinctive meaning

Calling something 神聖 can express that it deserves special reverence or must not be violated. It is stronger and more specific than simply saying that a room is physically clean or that an object is expensive.
"""),
    "聴覚": ("ちょうかく", "1428880", [1], "sense of hearing", "kango",
            "noun, perception", ["耳"], """
## Meaning

聴覚 is the sense of hearing: the ability to perceive sound.

- この動物は聴覚が発達している。 (このどうぶつはちょうかくがはったつしている。) — This animal has a well-developed sense of hearing.
- 授業で聴覚の仕組みを学んだ。 (じゅぎょうでちょうかくのしくみをまなんだ。) — We learned how hearing works in class.

聴覚の仕組み concerns the mechanism of hearing, not the contents of a particular conversation.

## How the kanji combine

@聴 contributes hearing, and @覚 sensory awareness. The first character specifies the kind of perception: チョウ + カク, ちょうかく. 覚 is not about memorizing here.

## Synonyms and antonyms

&耳 (みみ) names the ear and can also refer to hearing, as in 耳がいい (みみがいい), "have good hearing." 聴力 (ちょうりょく) concerns hearing ability. &聞く (きく) is a verb for hearing or listening, not the name of the sensory faculty.

## Distinctive meaning

Hearing a sound and understanding a language are different abilities. 聴覚 alone does not mean listening comprehension. Conversely, it is not limited to deliberately paying attention to a speaker.
"""),
    "視聴": ("しちょう", "1312070", [1], "viewing; watching and listening", "kango",
            "noun, suru-verb, transitive, media", ["見る", "聞く"], """
## Meaning

視聴 means viewing or watching and listening, especially to broadcast or recorded material. 視聴する is transitive; the programme or video takes を.

- 昨夜、この番組を視聴した。 (さくや、このばんぐみをしちょうした。) — I watched this programme last night.
- 授業の動画は後から視聴できる。 (じゅぎょうのどうがはあとからしちょうできる。) — The lesson video can be watched later.

視聴できる says viewing is possible. It does not by itself say that the material is free.

## How the kanji combine

@視 contributes looking and @聴 listening. They coordinate the two activities: シ + チョウ, しちょう. Learn the complete word rather than replacing every occurrence of either ordinary verb with 視聴する.

## Synonyms and antonyms

&見る (みる) is the broad everyday verb for seeing or watching; &聞く (きく) covers hearing and listening. 視聴 is useful in programme descriptions, instructions and reports. 試聴 (しちょう) is a different spelling for listening to try or preview something.

## Distinctive meaning

The taught reading is しちょう. JMdict also records してい, explicitly marked obsolete; recognize it in older material rather than using it as a new everyday variant. The dictionary additionally has public-attention and technical signal-reception senses; the examples here teach media viewing.
"""),
    "肖像": ("しょうぞう", "1351460", [1], "portrait; likeness", "kango",
            "noun, art, representation", [], """
## Meaning

肖像 is a portrait or likeness of a person.

- 美術館で作家の肖像を見た。 (びじゅつかんでさっかのしょうぞうをみた。) — I saw a portrait of a writer at the art museum.
- 祖父の肖像が壁に掛かっている。 (そふのしょうぞうがかべにかかっている。) — A portrait of my grandfather hangs on the wall.

Nの肖像 identifies whose likeness is represented.

## How the kanji combine

@肖 contributes resembling or depicting, and @像 an image or likeness. Together they name a representation of a person's appearance: ショウ + ゾウ, しょうぞう.

## Synonyms and antonyms

肖像画 (しょうぞうが) specifically names a painted or drawn portrait. &写真 (しゃしん) is a photograph: a portrait can be photographic, but not every photograph is a portrait. &似る (にる) is the verb "resemble," not a noun for the resulting picture.

## Distinctive meaning

肖像 does not mean only a self-portrait. Nor does it guarantee that the image is realistic or flattering. The subject, medium and style need further description.
"""),
    "肝": ("きも", "1214630", [1, 2, 3], "liver; courage; crux", "wago",
           "noun, body, feelings, importance", ["肝臓", "勇気", "要点", "中心"], """
## Meaning

肝 (きも) can mean a liver or innards. It also has figurative uses for courage and the essential point of something.

- 魚の肝を取り除いた。 (さかなのきもをとりのぞいた。) — I removed the fish's liver.
- あの人は肝が据わっている。 (あのひとはきもがすわっている。) — That person is unflappable.
- ここが説明の肝です。 (ここがせつめいのきもです。) — This is the crux of the explanation.

肝が据わる (きもがすわる) is a fixed expression for having nerve or being composed. It is not a statement about an organ's physical position.

## How the kanji combine

The single @肝 writes the whole native noun きも. The on reading カン belongs to compounds such as &肝臓 (かんぞう).

## Synonyms and antonyms

&肝臓 names the liver as an organ. &勇気 (ゆうき) overlaps with courage; &要点 (ようてん) and &中心 (ちゅうしん) can overlap with a key point or core. None substitutes for 肝 in all three branches.

## Distinctive meaning

The common dictionary family also contains 胆, but its reading たん is restricted to that spelling, not 肝. Learn 肝 as きも here. A food discussion, a fixed expression and an explanation of a key point can activate different senses of the same word.
"""),
    "肝臓": ("かんぞう", "1214660", [1], "liver", "kango",
            "noun, body, anatomy", [], """
## Meaning

肝臓 is the liver, the internal organ.

- この図は肝臓の位置を示している。 (このずはかんぞうのいちをしめしている。) — This diagram shows the liver's position.
- 授業で肝臓の働きについて学んだ。 (じゅぎょうでかんぞうのはたらきについてまなんだ。) — We learned about the liver's functions in class.

Nの位置 (いち) identifies its position; Nの働き (はたらき) its functions.

## How the kanji combine

@肝 identifies the liver and @臓 the internal-organ category. The second character makes the organ reference explicit: カン + ゾウ, かんぞう.

## Synonyms and antonyms

&肝 (きも) can also mean liver, but it has courage and key-point senses as well. &心臓 (しんぞう) is the heart: sharing 臓 does not make the two organs interchangeable.

## Distinctive meaning

Use the whole noun for an anatomical liver reference. Do not transfer every figurative 肝 expression to 肝臓: the crux of an explanation is 説明の肝 (せつめいのきも), not a literal liver in the explanation.
"""),
    "肝心": ("かんじん", "1590870", [1], "crucial; essential", "kango",
            "noun, na-adjective, importance", ["重要", "大切", "大事", "重大"], """
## Meaning

肝心 means crucial, essential or particularly important. It can modify a noun with な: 肝心な点 (かんじんなてん), "the crucial point." 肝心の is also an established noun-modifying form.

- 肝心なことを言い忘れた。 (かんじんなことをいいわすれた。) — I forgot to say the most important thing.
- 最初によく確認することが肝心です。 (さいしょによくかくにんすることがかんじんです。) — It is essential to check carefully at the start.

Verb + ことが肝心です identifies an action as essential. It does not turn the preceding verb into an adjective.

## How the kanji combine

@肝 and @心 have vital-organ associations. Kanjipedia connects the word's essential meaning with indispensable organs and also records the spelling 肝腎. Learn the whole adjective rather than translating it as a medical list. カン + シン becomes かんじん, with voiced ジン.

## Synonyms and antonyms

&重要 (じゅうよう), &大切 (たいせつ) and &大事 (だいじ) overlap in importance. 肝心 highlights what is crucial to the matter at hand; it does not automatically express personal affection or preciousness.

## Distinctive meaning

肝心な話 can identify the key part of a discussion. It does not mean every minor detail is equally central. JMdict marks 肝腎 as a rare spelling in this family; this article keeps the primary spelling 肝心.
"""),
    "四肢": ("しし", "1307210", [1], "arms and legs; four limbs", "kango",
            "noun, body, anatomy", [], """
## Meaning

四肢 means the four limbs. For a person, these are the two arms and two legs.

- 四肢をゆっくり動かした。 (ししをゆっくりうごかした。) — I moved my arms and legs slowly.
- この運動では四肢を使う。 (このうんどうではししをつかう。) — This exercise uses the arms and legs.

The noun names the limbs collectively, not four separate fingers.

## How the kanji combine

@四 supplies the number four and @肢 a limb. This is number plus body-part category: シ + シ, しし. Neither syllable is lengthened.

## Synonyms and antonyms

手足 (てあし) is the everyday hands-and-feet or limbs expression. &足 (あし) alone can mean foot or leg; it does not by itself specify the complete four-limb set.

## Distinctive meaning

四肢 suits anatomical or formal descriptions. It is not the ordinary way to count four people's arms, and it does not mean that every creature has four limbs. The examples describe which parts are used, not a medical instruction.
"""),
    "選択肢": ("せんたくし", "1392330", [1], "option; alternative", "kango",
              "noun, choices, decisions", ["選択", "候補"], """
## Meaning

選択肢 is an option or alternative that can be chosen. It can refer to an answer in a question or a possible course of action.

- 選択肢から一つ選んでください。 (せんたくしからひとつえらんでください。) — Please choose one of the options.
- ほかの選択肢も考えよう。 (ほかのせんたくしもかんがえよう。) — Let's consider other alternatives too.

から marks the set from which a choice is made. The noun alone does not say how many options there are.

## How the kanji combine

@選 and @択 together form &選択 (せんたく), selection. @肢 contributes a branch or member of the set, yielding an option for selection: セン + タク + シ, せんたくし. No physical limb is being chosen in the ordinary decision-making sense.

## Synonyms and antonyms

&選択 can name choosing or a choice, so the two nouns overlap but emphasize different things. &候補 (こうほ) is a candidate or possible choice still under consideration.

## Distinctive meaning

An option is not necessarily a good choice, and several options do not guarantee that any is suitable. The word is also not restricted to exams: transport, plans and other decisions can have 選択肢.
"""),
    "肥料": ("ひりょう", "1484310", [1], "fertilizer", "kango",
            "noun, gardening, agriculture", ["肥やし"], """
## Meaning

肥料 is fertilizer, material used to supply nutrients for plant growth.

- 畑に肥料をまいた。 (はたけにひりょうをまいた。) — I spread fertilizer on the field.
- この植物には肥料が必要だ。 (このしょくぶつにはひりょうがひつようだ。) — This plant needs fertilizer.

に marks where fertilizer is applied in the first example. The second names what is needed; it does not specify a quantity.

## How the kanji combine

@肥 contributes fertilizing or enriching the soil, and @料 material. The first character specifies the material's purpose: ヒ + リョウ, ひりょう. 料 is not a fee in this word.

## Synonyms and antonyms

&肥やし (こやし) overlaps with manure or fertilizer. &養分 (ようぶん) names nutrients or nourishment; the fertilizer and the nutrients it supplies are not identical concepts. 化学肥料 (かがくひりょう) specifies chemical fertilizer.

## Distinctive meaning

肥料 is not limited to animal manure. A product's ingredients, suitable plants and application amount require further information; the word alone does not provide those instructions.
"""),
    "肥える": ("こえる", "1484260", [1, 2, 3, 4], "grow fat; become fertile", "wago",
             "verb, intransitive, growth", ["太る", "豊か"], """
## Meaning

肥える is an intransitive ichidan verb. It can describe gaining weight, soil becoming fertile, or a person's taste and judgment becoming discerning.

- 猫が少し肥えた。 (ねこがすこしこえた。) — The cat gained a little weight.
- この畑の土はよく肥えている。 (このはたけのつちはよくこえている。) — The soil in this field is very fertile.
- 彼女は音楽をよく聴くので、耳が肥えている。 (かのじょはおんがくをよくきくので、みみがこえている。) — She listens to music a lot, so she has a discerning ear.

In the last example, the ear is not physically growing larger. The dictionary also records becoming wealthy; context must identify that financial sense.

## How the kanji combine

@肥 writes こ and える stays in kana. Remove only the final る to form the ichidan stem: 肥えます (こえます), 肥えない (こえない). Do not confuse this with the godan verb &肥やす (こやす).

## Synonyms and antonyms

&太る (ふとる) overlaps with gaining weight. &痩せる (やせる) contrasts with it in body-weight contexts and can also describe soil becoming poor. &豊か (ゆたか) describes richness or abundance, but is a na-adjective, not this change-of-state verb.

## Distinctive meaning

肥えている often presents the resulting state, as with fertile soil or a discerning ear. The subject decides which sense fits; do not translate every occurrence as a comment on body size. Comments about another person's body need care regardless of which verb is used.
"""),
    "肥やす": ("こやす", "1593450", [1, 2, 3], "fertilize; enrich", "wago",
             "verb, transitive, growth", [], """
## Meaning

肥やす is a transitive godan verb: make soil fertile, fatten an animal, or cultivate taste and judgment. What is enriched takes を.

- 堆肥で土を肥やす。 (たいひでつちをこやす。) — Enrich the soil with compost.
- 美術館に通って目を肥やす。 (びじゅつかんにかよってめをこやす。) — Refine one's eye by visiting art museums.

The first example names a material with で. In the second, visiting museums is a way to develop discernment, not to enlarge an eye.

## How the kanji combine

@肥 writes こ, with やす in kana. The verb conjugates as 肥やします, 肥やした, 肥やさない (こやします、こやした、こやさない). Its final す changes with the godan pattern.

## Synonyms and antonyms

&肥える (こえる) is intransitive: 土が肥える, soil becomes fertile. 肥やす presents an agent enriching it: 土を肥やす. &育てる (そだてる) more broadly means raising or nurturing, not specifically making something fatter or more fertile.

## Distinctive meaning

Do not infer transitivity from the English word "grow." Contrast the Japanese particles and verb forms. &肥やし (こやし) is an established noun for fertilizer or a resource for development, even though its shape resembles the stem of 肥やす.
"""),
    "肥やし": ("こやし", "1484270", [1, 2], "fertilizer; resource for growth", "wago",
             "noun, gardening, experience", [], """
## Meaning

肥やし is manure or fertilizer. Figuratively, it is something that helps a person develop in the future.

- 畑に肥やしをまいた。 (はたけにこやしをまいた。) — I spread fertilizer on the field.
- この失敗も自分の肥やしにしたい。 (このしっぱいもじぶんのこやしにしたい。) — I want to learn and grow even from this failure.

The second example treats an experience as nourishment for future development. It is not about literal fertilizer.

## How the kanji combine

@肥 writes こ; やし remains in kana. The complete word こやし is a noun. It is related to &肥やす (こやす), but a sentence containing the noun does not automatically contain a conjugated form of that verb.

## Synonyms and antonyms

&肥料 (ひりょう) overlaps with the literal fertilizer sense. &養分 (ようぶん) means nutrients or nourishment rather than necessarily a fertilizer substance. Neither comparison automatically carries over to every figurative experience.

## Distinctive meaning

JMdict also lists 肥し with the same reading and senses. This article uses 肥やし, the selected spelling. In the noun pattern Nを肥やしにする, N is made into a resource for growth; it is not the thing being physically fattened.
"""),
    "脂肪": ("しぼう", "1311820", [1], "fat; body fat", "kango",
            "noun, body, food", ["脂", "油"], """
## Meaning

脂肪 is fat, including body fat and fat in food.

- この肉には脂肪が多い。 (このにくにはしぼうがおおい。) — This meat contains a lot of fat.
- 食品に含まれる脂肪の量を調べた。 (しょくひんにふくまれるしぼうのりょうをしらべた。) — I checked the amount of fat contained in the food.

脂肪の量 (しぼうのりょう) is the amount of fat. The noun by itself does not state the quantity.

## How the kanji combine

@脂 and @肪 both contribute fat. This is a reinforcing combination, not a contrast between two separate ingredients: シ + ボウ, しぼう. The second part is ボウ, not ホウ in this word.

## Synonyms and antonyms

&脂 (あぶら) overlaps with fat or grease. &油 (あぶら) is the separate oil word; learn the substance and context rather than treating the two spellings as a universal solid-versus-liquid rule. &肉 (にく) is meat or flesh, not just its fatty component.

## Distinctive meaning

脂肪 is a substance noun, not the adjective "fat" for a person's build. &太る (ふとる) instead describes gaining weight. Neither a body description nor the amount of fat in one food supplies a complete health judgment.
"""),
}

# title, three distractors, direct exclusions, selected examples, meaning,
# explicitly modern mnemonic, notes, remaining source-reading dispositions
cards = {
    "羅": ("net; arrange; thin silk", ["罪", "署", "四"], ["網", "列", "並", "連"],
        {"ラ": ["網羅", "羅列"]},
        "羅 has netting, arranging and thin-silk associations. &網羅 concerns comprehensive inclusion; &羅列 listing. The radical 网 appears as the flattened 罒 at the top. It also occurs in phonetic foreign-name spellings, whose whole readings must be learned separately.",
        "See the net-like 罒 above the dense lower strokes and imagine items caught and set out in a net. This is a memory aid for the modern shape, not historical derivation.",
        "- @網 overlaps in net meaning; @列, @並 and @連 in arranging or forming a series.\n- @罪 means crime or guilt, @署 a signature or office, and @罰 punishment. They share the top shape, not all the meanings. @四 means four and provides a simpler outline comparison.\n- The frozen うすもの reading is independently recorded in JMdict. Kanjipedia's kun header instead lists あみ, つらなる and うすぎぬ; those are additional recognition readings, not replacements for frozen metadata.\n- 羅馬 (ローマ), Rome, illustrates a whole foreign-name spelling. Do not infer a new per-character reading from the sound of that whole name.",
        {"うすもの": ("羅 (うすもの) — lightweight fabric or clothing; thin silk. JMdict groups this spelling with 薄物 and also permits ら specifically for 羅. This textile word is recognition-only here, not the selected compound reading example.", ["1690510"])}),
    "翁": ("venerable elderly man", ["公", "羽", "習"], ["老"],
        {"おきな": ["翁"]},
        "翁 concerns an elderly man, especially as a respectful description. &翁 teaches the native noun おきな. The radical 羽 forms the lower part.",
        "Find 公 above 羽 and imagine an old storyteller wrapped in a feather-light shawl. This is an invented modern-shape memory cue, not the character's origin.",
        "- @老 overlaps in old age. @公 means public or official, @羽 feather, and @習 learning or practice; compare their complete shapes.\n- Respectful meaning is not permission to address every older stranger as 翁. The linked word article distinguishes the narrative use from ordinary forms of address.",
        {"オウ": ("老翁 (ろうおう) — an old man, marked formal or literary in JMdict. 翁 itself also has おう and a respectful suffix use restricted to that reading. Recognition-only here; the selected word practice uses おきな.", ["1561020", "1576720"])}),
    "耐": ("endure; resist", ["雨", "同", "寸"], ["忍", "堪", "凌", "抗", "抵"],
        {"タイ": ["忍耐", "耐震"], "た.える": ["たえる"]},
        "耐 concerns enduring hardship or withstanding a force. &忍耐 is patience or endurance; &耐震 is earthquake resistance. The radical is the 而-shaped left side.",
        "See 而 beside 寸 and imagine the framed left side standing firm while pressure is applied beside it. This is a modern-shape mnemonic, not a historical account.",
        "- @忍, @堪 and @凌 overlap in endurance; @抗 and @抵 in resisting. These overlaps do not make all their words interchangeable.\n- @雨 means rain and has a larger frame with inner dots; @同 means same; @寸 has the right-side shape but not 而.\n- 耐える (たえる) is linked to the existing kana-headed &たえる article, not duplicated. 耐 writes た and える remains kana. The separate こらえる reading of 堪える does not become a reading of 耐える.",
        {}),
    "聖": ("holy; sage", ["耳", "取", "職"], ["賢", "清", "浄", "皇", "帝", "師"],
        {"セイ": ["聖書", "神聖"]},
        "聖 concerns sacredness and a sage or highly virtuous person. It also appears in terms for outstanding masters, revered monks and imperial matters. &聖書 and &神聖 teach the sacredness branch. 耳 is the radical at the upper left.",
        "Notice 耳 beside 口 above the broad lower strokes and imagine listening carefully before speaking wisely. This is a modern-shape memory aid, not a claim about historical components.",
        "- @賢 overlaps in wisdom; @清 and @浄 in purity. @皇 and @帝 connect with the imperial use, and @師 with a master or teacher.\n- @耳 means ear, @取 taking, and @職 employment or a post. Their shared ear shapes do not make them synonyms for sacredness.\n- The lower shape can look like 王, but that resemblance is not an etymological explanation. Do not derive each word's meaning from it.",
        {
            "ショウ": ("聖人 (しょうにん) has Buddhist uses, including a respectful term for a high priest. This is a separate dictionary entry from 聖人 (せいじん), saint or sage. Recognition-only here; not an unrestricted reading swap.", ["2838665", "1380350"]),
            "ひじり": ("聖 (ひじり) — a virtuous or revered monk, a saintly person, and other listed historical or specialized uses. The frozen native reading remains for recognition; it is not the everyday adjective in &神聖.", ["2262400"]),
        }),
    "聴": ("listen; heed a request", ["耳", "取", "職"], ["聞", "許"],
        {"チョウ": ["聴覚", "視聴"], "き.く": ["聞く"]},
        "聴 concerns attentive listening and also hearing or granting a request. &聴覚 is the sense of hearing; &視聴 viewing and listening. 耳 is the radical on the left.",
        "Find 耳 beside the right-hand strokes ending in 心 and imagine listening with attention. This is a modern-shape mnemonic, not a reconstruction of the older character.",
        "- @聞 overlaps in hearing and asking; @許 in permitting or accepting a request. The meanings are not separated by an absolute passive-hearing versus active-listening rule.\n- @耳 means ear, @取 taking, and @職 employment or a post; distinguish their complete shapes.\n- 聴く (きく) is a verified spelling in the existing &聞く family. It especially marks listening, and JMdict also records it for asking in legal or official contexts. 聴 writes き; く remains kana.",
        {
            "テイ": ("&視聴 also has the reading してい in JMdict, explicitly marked obsolete. It provides recognition evidence for テイ, not a recommended replacement for modern しちょう.", ["1312070"]),
            "ゆる.す": ("聴す (ゆるす) — hear or grant a request. Kanjipedia verifies this verb; JMdict includes the spelling as search-only and mentions its occasional permission use within &許す. It is not proposed as a general spelling for forgiving faults. Recognition only.", ["1232870"]),
        }),
    "肖": ("resemble; depict", ["消", "削", "育"], ["似", "像", "写", "描", "象"],
        {"ショウ": ["肖像"]},
        "肖 concerns resembling or depicting. &肖像 is a portrait or likeness of a person. The radical 肉 appears as the 月-shaped lower part, not as the moon.",
        "See small upper strokes above the flesh-shaped lower part and imagine a small likeness of a person. This is a modern-shape memory aid, not historical derivation.",
        "- @似 overlaps in resemblance; @像, @写, @描 and @象 in likeness or representation.\n- @消 adds water on the left, while @削 adds a knife-shaped right side. @育 has different upper strokes. Their meanings are extinguishing, shaving or paring, and raising or growing, respectively.\n- Kanjipedia also lists にる and かたどる outside standard-use readings. They are recognition information; the frozen metadata and selected ショウ practice remain unchanged.",
        {"あやか.る": ("肖る (あやかる) — share in someone's good fortune or follow a favorable example. This godan-ru verb is usually written in kana. 肖 writes あやか and る remains kana. No qualifying support spelling is selected for practice here; lack of a priority tag is not a rarity judgment.", ["1351450"])}),
    "肝": ("liver; courage; essential point", ["月", "干", "服"], ["臓", "心", "要", "勇", "敢"],
        {"カン": ["肝臓", "肝心"], "きも": ["肝"]},
        "肝 concerns the liver and has figurative courage and essential-point uses. &肝臓 names the organ, &肝 the native noun, and &肝心 what is crucial. The radical 肉 appears as 月 on the left.",
        "Find the flesh-shaped left side beside 干 and imagine a vital organ at the body's core. This is a modern-shape memory cue, not an origin claim.",
        "- @臓 overlaps in internal organs, @心 in inner feeling, @要 in an essential point, and @勇 and @敢 in courage or boldness.\n- @月 means moon or month, @干 drying, and @服 clothing. Their shapes are useful comparisons, not alternative names for the liver.\n- 肝 (きも) can be figurative, while 肝臓 (かんぞう) explicitly names the organ. The 胆-only reading たん in a shared dictionary family is not assigned to 肝.",
        {}),
    "肢": ("limb; branch of a set", ["月", "服", "技"], ["足", "枝", "岐", "支"],
        {"シ": ["四肢", "選択肢"]},
        "肢 concerns limbs and, by extension, a branch or member separated from a larger set. &四肢 is the arms and legs; &選択肢 an option. The radical 肉 appears as 月 on the left.",
        "Find the flesh-shaped left side beside 支 and imagine a limb extending from the body. This is a modern-shape mnemonic, not a historical or phonetic claim.",
        "- @足 overlaps with the leg or foot branch. @枝, @岐 and @支 have branching associations; that does not make tree branches and human limbs interchangeable words.\n- @月 has no right-hand 支. @服 has a different right side, and @技 has the hand-shaped left side rather than 肉.\n- Kanjipedia additionally lists てあし. JMdict also permits 肢 (あし), especially in the leg sense of the &足 family; its transport sense is restricted to 足. These are recognition notes, not additions to the empty frozen kun list.",
        {}),
    "肥": ("fatten; fertilize", ["月", "色", "目"], ["太", "豊", "培", "養"],
        {"ヒ": ["肥料"], "こ.える": ["肥える"], "こ.やす": ["肥やす"], "こ.やし": ["肥やし"]},
        "肥 connects gaining flesh, fertile soil and fertilizer. &肥える describes a change or resulting state; &肥やす making something richer; &肥やし and &肥料 name fertilizer. The radical 肉 is the 月-shaped left side.",
        "See the flesh-shaped left side beside 巴 and imagine enriching a patch of soil. This is a modern-shape mnemonic, not the character's historical origin.",
        "- @太 overlaps in becoming fat; @豊 in richness or abundance; @培 and @養 in cultivating or nourishing. @肪 concerns fat as a substance.\n- @月 is the moon character, @色 has 巴 at the bottom, and @目 has enclosed inner bars. None has the complete 肉-plus-巴 shape of 肥.\n- 肥える is intransitive and ichidan; 肥やす is transitive and godan; 肥やし is a noun. Their three selected raw kun rows share the normalized こ practice key, not three different stem readings.\n- 肥る is a rare spelling of &太る, not another pronunciation of 肥える. Kanjipedia also records 肥 as an abbreviation associated with the historical Hizen and Higo provinces; that does not change the fertilizer examples.",
        {
            "こえ": ("肥 (こえ) — manure or fertilizer, a noun recorded in JMdict. Unlike 肥える, no following える is present. Recognition-only here; the linked &肥やし and &肥料 are the selected fertilizer articles.", ["1484250"]),
            "ふと.る": ("肥る (ふとる) — gain weight; a rare spelling in the &太る family. 肥 writes ふと and る remains kana. Recognize it without changing that article's primary spelling, reading or level.", ["1408220"]),
        }),
    "肪": ("animal fat", ["月", "服", "用"], ["脂", "油", "肥"],
        {"ボウ": ["脂肪"]},
        "肪 concerns fat in an animal's body. Its useful compound &脂肪 names fat. The radical 肉 appears as 月 on the left.",
        "See the flesh-shaped left side beside 方 and imagine the fatty part of a piece of meat. This is a modern-shape memory cue, not an etymological or phonetic explanation.",
        "- @脂 and @油 overlap in fat, grease or oil associations; @肥 in fatness. Character associations do not supply a rigid rule for substituting their whole words.\n- @月 means moon or month, @服 clothing, and @用 use. Compare their complete shapes with the extra right-hand 方 of 肪.\n- Kanjipedia additionally lists ホウ and あぶら outside standard-use readings. These remain recognition information, not new frozen metadata or a reason to pronounce 脂肪 as しほう.",
        {}),
}
