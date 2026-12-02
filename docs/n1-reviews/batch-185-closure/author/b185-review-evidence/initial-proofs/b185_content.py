"""Off-runtime B185 draft; source expansion, review and delivery remain required."""
BASE = "0a074eef4a9ab5fe6933ae6753c300a337907d95"
MEMBERS = list("窃窒窮窯竜箇篤簿粘粛")
WEBLIO_WORDS = set()
ADDITIONAL_FORMS = {
    "comparisons": ["盗難", "盗む", "泥棒", "狭い", "厳しい", "困難", "釜", "炉",
                    "寄付", "病気", "重篤", "帳面", "手帳", "土", "べたべた",
                    "頑張る", "我慢", "遠慮", "控える", "酸素", "竜蝦"],
    "recognition": ["窃む", "窃か", "窮まる", "窮まり", "窮み", "箇箇", "篤い", "粛む"],
}
ADDITIONAL_IDS = {"名簿": ["2639540"]}
REUSES = {
    "極める": {"spelling": "窮める", "entryId": "1591970", "senses": [1, 2],
             "senseNumber": 1, "rare": True, "recognitionOnly": True},
    "個所": {"spelling": "箇所", "entryId": "1590250", "senses": [1, 2],
           "senseNumber": 1, "rare": False, "recognitionOnly": False},
    "厚い": {"spelling": "篤い", "entryId": "1275320", "senses": [2],
           "senseNumber": 2, "rare": False, "recognitionOnly": True,
           "supportGloss": "warmhearted; kind (this spelling, not physical thickness)"},
    "ねばねば": {"spelling": "粘々", "entryId": "1600180", "senses": [1, 2],
              "senseNumber": 1, "rare": True, "recognitionOnly": True},
}
COMMON_EXTRA = {"窮": ["極める"], "篤": ["厚い"], "粘": ["ねばねば"]}
SUPPORT_SPELLINGS = {}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("窃", "セツ"): "セツ + トウ becomes せっとう, with a small っ.",
    ("窒", "チツ"): "チツ + ソ and チツ + ソク become ちっそ and ちっそく, with a small っ.",
    ("箇", "カ"): "The linked article retains 個所 as its primary spelling and explicitly teaches 箇所 with the same かしょ reading.",
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "窃盗": ("せっとう", "1386110", [1], "theft; stealing", "kango",
             "noun, suru-verb, crime", ["盗む", "盗難", "泥棒"], """
## Meaning

窃盗 means theft or stealing. It is useful in descriptions of incidents and offenses.

- 警察は窃盗事件を調べている。 (けいさつはせっとうじけんをしらべている。) — The police are investigating a theft.
- 店は窃盗を防ぐ対策を考えている。 (みせはせっとうをふせぐたいさくをかんがえている。) — The shop is considering measures to prevent theft.

窃盗事件 (せっとうじけん) means a theft incident. In the second example, を marks the theft being prevented.

## How the kanji combine

@窃 and @盗 both concern stealing, reinforcing the theft meaning. セツ + トウ becomes **せっとう**, with a small っ before と and a long vowel in とう.

## Synonyms and antonyms

&盗む (ぬすむ) is the verb "steal." &盗難 (とうなん) often presents a theft as a loss suffered; &泥棒 (どろぼう) can name either a thief or theft. Their meanings overlap, but they do not have identical sentence patterns.

## Distinctive meaning

窃盗 names the act, not by itself the person committing it. It is also recorded as a する-verb, whereas 盗難する is not the ordinary pattern for saying that someone steals. A short vocabulary gloss is not a definition of every legal requirement of an offense.
"""),
    "窒素": ("ちっそ", "1422530", [1], "nitrogen", "kango",
             "noun, chemistry", [], """
## Meaning

窒素 is nitrogen, the chemical element represented by N.

- 理科の授業で窒素について学んだ。 (りかのじゅぎょうでちっそについてまなんだ。) — We learned about nitrogen in science class.
- この表には窒素の性質が書かれている。 (このひょうにはちっそのせいしつがかかれている。) — This table describes the properties of nitrogen.

窒素について identifies the topic of study; 窒素の性質 (ちっそのせいしつ) means nitrogen's properties.

## How the kanji combine

@窒 has a blocking association and is used in this element's name; @素 contributes the element association. Learn the established scientific name rather than trying to identify a substance from the literal characters. チツ + ソ becomes **ちっそ**, with a small っ.

## Synonyms and antonyms

酸素 (さんそ) is oxygen, a different element. &窒息 (ちっそく) means suffocation or choking, not nitrogen.

## Distinctive meaning

Keep the two complete words apart: 窒素 ends in そ, while 窒息 ends in そく. Shared characters and similar sounds do not make a substance and a physical condition interchangeable.
"""),
    "窒息": ("ちっそく", "1422540", [1], "suffocation; choking", "kango",
             "noun, suru-verb, health", [], """
## Meaning

窒息 means suffocation, choking or asphyxia. 窒息する is intransitive: the person affected is marked with が, not as the object of this verb.

- 小さな部品には、窒息の危険を知らせる表示がある。 (ちいさなぶひんには、ちっそくのきけんをしらせるひょうじがある。) — Small parts carry a warning about the risk of choking.
- 講習で窒息の予防について学んだ。 (こうしゅうでちっそくのよぼうについてまなんだ。) — I learned about preventing choking in a training course.

窒息の危険 (ちっそくのきけん) names a risk; the sentence does not say that someone has already choked.

## How the kanji combine

@窒 concerns blockage and @息 breath. Together they suggest breathing being obstructed. チツ + ソク becomes **ちっそく**, with a small っ before そ.

## Synonyms and antonyms

息ができない (いきができない), "cannot breathe," is a useful everyday description. &窒素 (ちっそ) is the name of nitrogen; it is not another word for 窒息.

## Distinctive meaning

This is not the ordinary word for simply feeling winded after exercise. The compound identifies a serious breathing problem; the examples teach its vocabulary, not medical diagnosis or treatment.
"""),
    "窮屈": ("きゅうくつ", "1230080", [1, 3], "cramped; constrained", "kango",
             "noun, na-adjective, space, feelings", ["狭い", "厳しい", "拘束"], """
## Meaning

窮屈 describes being cramped, tight or constrained. It is a na-adjective: 窮屈な before a noun, 窮屈です at the end of a polite sentence.

- この靴は少し窮屈です。 (このくつはすこしきゅうくつです。) — These shoes are a little tight.
- 規則が多すぎて、窮屈に感じる。 (きそくがおおすぎて、きゅうくつにかんじる。) — There are so many rules that I feel constrained.

The first example concerns physical fit; the second concerns restricted freedom. 窮屈に感じる means "feel constrained."

## How the kanji combine

@窮 suggests being hemmed in or unable to move freely, and @屈 bending or yielding. Together they support the cramped or constrained image. キュウ + クツ gives きゅうくつ; keep the long vowel in きゅう.

## Synonyms and antonyms

&狭い (せまい) overlaps in narrow or cramped space, but it is an i-adjective: 狭い部屋, not 狭いな部屋. &厳しい (きびしい) concerns strictness or harshness. Strict rules may feel 窮屈, but the speaker's constrained feeling is a different focus.

## Distinctive meaning

The word is not restricted to room size. Dictionaries also record stiff or formal behavior and tight finances. This article starts with physical fit and a feeling of constraint, not a rule that all strictness or all small objects are 窮屈.
"""),
    "窮地": ("きゅうち", "1230100", [1], "predicament; dilemma", "kango",
             "noun, difficulties", ["困難"], """
## Meaning

窮地 is a predicament: a difficult position from which it is hard to find a way out.

- 会社は資金不足で窮地に陥った。 (かいしゃはしきんぶそくできゅうちにおちいった。) — The company fell into a predicament because of a shortage of funds.
- 友人の助言で窮地を脱した。 (ゆうじんのじょげんできゅうちをだっした。) — Advice from a friend helped me get out of the predicament.

窮地に陥る (きゅうちにおちいる) means to fall into a predicament; 窮地を脱する (きゅうちをだっする) means to escape one. Notice に in the first pattern and を in the second.

## How the kanji combine

@窮 contributes being cornered or stuck and @地 a place or position. The first character qualifies the position: キュウ + チ, きゅうち.

## Synonyms and antonyms

&困難 (こんなん) is difficulty more broadly. A task may be 困難 without putting someone in a 窮地. Conversely, 窮地 focuses on the difficult position someone or something is in.

## Distinctive meaning

The position need not be a physical location. Financial, practical and interpersonal trouble can all create a predicament. English "dilemma" here does not require exactly two possible choices.
"""),
    "窯": ("かま", "1546450", [1], "kiln; furnace", "wago",
            "noun, manufacturing", [], """
## Meaning

窯 is a kiln or furnace: equipment for firing or melting materials at high temperatures.

- 職人は窯で皿を焼いた。 (しょくにんはかまでさらをやいた。) — The craftsperson fired plates in a kiln.
- 工場で大きな窯を見学した。 (こうじょうでおおきなかまをけんがくした。) — We toured a large furnace at the factory.

In the first example, 皿を marks what is fired and 窯で the equipment used. In the second, 窯を is what the visitors looked at.

## How the kanji combine

The single @窯 writes the entire native noun かま. There are no separately pronounced compound parts. Its on reading ヨウ appears in &窯業 (ようぎょう).

## Synonyms and antonyms

&釜 (かま) is a cooking pot or kettle, a separate word with the same sound. A 窯 is heating equipment; the cooking vessel 釜 is not simply another spelling to substitute in every example.

## Distinctive meaning

窯 is not restricted to pottery: its dictionary description also covers equipment used in making glass. The selected family lists 竈 and 竃 as alternative spellings; this article teaches 窯 in the kiln/furnace use.
"""),
    "窯業": ("ようぎょう", "1546460", [1], "ceramics industry", "kango",
             "noun, industry", [], """
## Meaning

窯業 is the ceramics industry, broadly involving the high-temperature processing of mineral materials. It includes fields such as glass and cement manufacture, not just handmade pottery.

- この地域では窯業が盛んだ。 (このちいきではようぎょうがさかんだ。) — The ceramics industry is thriving in this region.
- 図書館で窯業の歴史を調べた。 (としょかんでようぎょうのれきしをしらべた。) — I researched the history of the ceramics industry at the library.

窯業の歴史 names the industry's history. The second sentence does not mean making pottery in the library.

## How the kanji combine

@窯 contributes kiln or furnace and @業 an industry or occupation. The first character specifies the kind of industry: ヨウ + ギョウ, ようぎょう.

## Synonyms and antonyms

&窯 (かま) is the equipment, not the industry. 陶芸 (とうげい), ceramic art or pottery-making, overlaps in subject matter but does not cover every industrial field included in 窯業.

## Distinctive meaning

English "ceramics" can mean objects, an art activity or an industrial field. Here 業 points to the industry. Do not translate every occurrence as a collection of plates and bowls.
"""),
    "竜": ("たつ", "1629170", [1], "dragon", "wago",
            "noun, mythology", [], """
## Meaning

竜 is a dragon, especially the dragon of East Asian tradition. This article teaches the native reading **たつ**. The same spelling is also read **りゅう**, so たつ is not its only correct reading.

- 壁に大きな竜の絵がある。 (かべにおおきなたつのえがある。) — There is a large picture of a dragon on the wall.
- この物語には竜が登場する。 (このものがたりにはたつがとうじょうする。) — A dragon appears in this story.

竜の絵 is a picture of the creature. The second example uses が for the dragon appearing in the story.

## How the kanji combine

The single @竜 writes the whole native noun たつ, without kana endings. 龍 is another dictionary spelling. The same family recognizes the on readings りゅう and りょう; use the complete word and sense to choose a reading.

## Synonyms and antonyms

ドラゴン also means dragon. &恐竜 (きょうりゅう) means dinosaur, not a mythical dragon; it uses リュウ. &竜巻 (たつまき) means tornado and uses たつ.

## Distinctive meaning

The dictionary also records a Buddhist mythological being and, in shogi, a promoted rook. The shogi sense accepts りゅう or りょう in that family, not たつ. This article teaches the creature without assigning every alternate reading to every sense.
"""),
    "恐竜": ("きょうりゅう", "1591710", [1], "dinosaur", "kango",
             "noun, animals, prehistory", [], """
## Meaning

恐竜 means dinosaur.

- 博物館で恐竜の化石を見た。 (はくぶつかんできょうりゅうのかせきをみた。) — I saw dinosaur fossils at the museum.
- 子どもは恐竜の名前をたくさん知っている。 (こどもはきょうりゅうのなまえをたくさんしっている。) — The child knows the names of many dinosaurs.

恐竜の化石 identifies what the fossils are from; 恐竜の名前 concerns the animals' names.

## How the kanji combine

@恐 contributes a fearsome association and @竜 dragon. These characters form the established word for dinosaur: キョウ + リュウ, きょうりゅう. Both parts have a small ょ or ゅ followed by a long vowel.

## Synonyms and antonyms

&竜 (たつ in the linked article, also read りゅう) names a mythical dragon. 恐竜 names dinosaurs instead; the shared character is not a claim that the two are the same kind of creature.

## Distinctive meaning

The 恐 character does not mean that every dinosaur was frightening, large or carnivorous. Learn the established animal category rather than turning a character association into a biological rule. 恐龍 is another dictionary spelling.
"""),
    "竜巻": ("たつまき", "1597060", [1], "tornado; whirlwind", "wago",
             "noun, weather", [], """
## Meaning

竜巻 means a tornado or whirlwind; the dictionary also includes waterspouts.

- ニュースで竜巻の映像を見た。 (にゅーすでたつまきのえいぞうをみた。) — I saw footage of a tornado on the news.
- その町は竜巻で大きな被害を受けた。 (そのまちはたつまきでおおきなひがいをうけた。) — The town suffered major damage from a tornado.

The first example identifies the subject of footage. In the second, で identifies the cause of the damage.

## How the kanji combine

@竜 is the native たつ here, and @巻 contributes winding or curling, read まき in this compound. The image of a twisting dragon is a memory aid, not a claim that a real dragon causes the weather.

## Synonyms and antonyms

&竜 (たつ in its linked article) is the creature. 台風 (たいふう), a typhoon, is a different weather term; it is not another pronunciation or spelling of 竜巻.

## Distinctive meaning

Learn the whole word たつまき rather than applying リュウ to this compound. 龍巻 is a rare spelling in the same family. A metaphorical image in the characters does not by itself describe a storm's size, duration or danger.
"""),
    "危篤": ("きとく", "1218680", [1], "critical medical condition", "kango",
             "noun, health", [], """
## Meaning

危篤 means being in a critical medical condition, with life in danger.

- 病院から危篤の知らせが届いた。 (びょういんからきとくのしらせがとどいた。) — Word arrived from the hospital that the patient was in critical condition.
- 患者はまだ危篤の状態だ。 (かんじゃはまだきとくのじょうたいだ。) — The patient is still in critical condition.

Use 危篤だ or 危篤の状態 (きとくのじょうたい). The の connects the noun to 状態; this is not a model for 危篤な.

## How the kanji combine

@危 contributes danger, and @篤 serious illness here. Their meanings reinforce a dangerously ill condition. キ + トク gives きとく.

## Synonyms and antonyms

&病気 (びょうき) means illness more broadly and does not itself specify a life-threatening state. 重篤 (じゅうとく) also concerns serious or critical illness. These dictionary glosses do not establish a universal medical ranking between the two terms.

## Distinctive meaning

危篤 is not a casual word for being tired or feeling slightly unwell. It describes the patient's condition, not a declaration that the patient has already died.
"""),
    "篤志家": ("とくしか", "1455480", [1], "charitable person; philanthropist", "kango",
               "noun, people, support", [], """
## Meaning

篤志家 is a charitable person or philanthropist, someone who supports a worthwhile cause.

- 篤志家から図書館に寄付があった。 (とくしかからとしょかんにきふがあった。) — A philanthropist made a donation to the library.
- 篤志家の支援で、この施設ができた。 (とくしかのしえんで、このしせつができた。) — This facility was created with support from charitable people.

から marks the donor in the first sentence; の connects the people to their support in the second.

## How the kanji combine

@篤 contributes earnestness or warmhearted devotion, @志 an intention or aspiration, and @家 a person associated with an activity. 篤志 (とくし) concerns charitable intent; 家 (カ) makes the whole compound a person: とくしか.

## Synonyms and antonyms

&寄付 (きふ) names a donation, not its donor. 篤志家 focuses on the person providing support. The dictionary also gives volunteer and supporter senses, so the noun does not require support to consist only of money.

## Distinctive meaning

家 here does not mean the person's house or family. Nor does the word itself specify the size of a donation or prove that someone is wealthy. It is a description of a person's charitable activity, not a formal professional qualification.
"""),
    "名簿": ("めいぼ", "1531830", [1], "list of names; roster", "kango",
             "noun, records", ["帳簿"], """
## Meaning

名簿 is a list of names, register or roster.

- 参加者の名簿を確認した。 (さんかしゃのめいぼをかくにんした。) — I checked the list of participants.
- 名簿に私の名前がなかった。 (めいぼにわたしのなまえがなかった。) — My name was not on the list.

参加者の名簿 identifies whose names are listed. 名簿に marks where the name was absent in the second example.

## How the kanji combine

@名 contributes names and @簿 a register or record book. The first character specifies what the register contains: メイ + ボ, めいぼ.

## Synonyms and antonyms

&帳簿 (ちょうぼ) is a ledger or register, especially for accounts. 名簿 specifically foregrounds names. The broad English word "register" can describe either, so use the contents and purpose to distinguish them.

## Distinctive meaning

名簿 need not be a bound paper book; a list of names can be electronic. The same spelling has a separate historical dictionary entry read みょうぶ for a Heian-period identity document. That is not the ordinary roster reading taught in these examples.
"""),
    "帳簿": ("ちょうぼ", "1427560", [1], "ledger; register", "kango",
             "noun, records, accounting", ["名簿", "手帳"], """
## Meaning

帳簿 is a ledger, account book or register used to keep organized records.

- 帳簿に売上を記入した。 (ちょうぼにうりあげをきにゅうした。) — I entered the sales in the ledger.
- 毎月、帳簿を確認している。 (まいつき、ちょうぼをかくにんしている。) — I check the books every month.

In the first example, 売上を is the information entered and 帳簿に is where it is entered. In the second, 帳簿を is what is checked.

## How the kanji combine

@帳 and @簿 both have record-book associations; the related meanings reinforce the compound. チョウ + ボ gives ちょうぼ, with the long vowel in ちょう.

## Synonyms and antonyms

&名簿 (めいぼ) specifically lists names. &手帳 (てちょう) is a pocket notebook or diary, useful for personal notes and appointments. These words can all concern records, but they highlight different purposes.

## Distinctive meaning

English "books" in an accounting context can mean 帳簿, not reading material. The noun does not itself require every record to be on paper, nor does it mean every ordinary book on a shelf.
"""),
    "粘る": ("ねばる", "1469700", [1, 2], "be sticky; persist", "wago",
             "godan-verb, intransitive, texture, persistence", ["ねばねば", "べたべた", "我慢", "継続", "飽くまで", "ねちねち"], """
## Meaning

粘る means to be sticky or adhesive and, figuratively, to persist or hold out. It is an intransitive godan verb: 粘ります (ねばります), 粘って (ねばって), 粘らない (ねばらない).

- この糊はよく粘る。 (こののりはよくねばる。) — This glue is very sticky.
- チームは最後まで粘った。 (ちーむはさいごまでねばった。) — The team held out until the end.

The first sentence describes a material's property; the second describes persistence, not physical stickiness.

## How the kanji combine

@粘 writes ねば and る is written in kana. Keep the final る in the dictionary form; 粘って is the connecting or te-form.

## Synonyms and antonyms

&ねばねば emphasizes sticky viscosity, often with stringiness. &べたべた can describe a sticky surface. 頑張る (がんばる) overlaps with persevering or doing one's best, while &我慢 (がまん) can describe patient endurance.

## Distinctive meaning

Persistence is not automatically praise: the context may present holding out as admirable or as refusing to give way. A material that 粘る is not necessarily being used to glue two things together; the verb can simply describe its sticky nature.
"""),
    "粘土": ("ねんど", "1469760", [1], "clay", "kango",
             "noun, materials", ["土"], """
## Meaning

粘土 means clay.

- 子どもたちは粘土で動物を作った。 (こどもたちはねんどでどうぶつをつくった。) — The children made animals out of clay.
- この土には粘土が多く含まれている。 (このつちにはねんどがおおくふくまれている。) — This soil contains a lot of clay.

で marks the material used in the first example. The second identifies clay as a component of soil, rather than calling every kind of soil clay.

## How the kanji combine

@粘 contributes stickiness and @土 earth or soil: the first character qualifies the material. ネン + ド gives ねんど. Do not substitute the standalone 土 reading つち into this primary compound reading.

## Synonyms and antonyms

&土 (つち) is earth or soil more broadly; its dictionary senses also include clay. 粘土 specifies the clay material rather than every bit of dirt.

## Distinctive meaning

The word is useful both for natural clay and for clay used in modeling or crafts; the exact product name may add further information. The dictionary also records ねばつち, へなつち and へな for this spelling. These are whole-word alternatives, not a rule for replacing ネン in other compounds.
"""),
    "自粛": ("じしゅく", "1317920", [1], "voluntary restraint; refraining", "kango",
             "noun, suru-verb, conduct", ["遠慮", "我慢", "控える", "抑制", "ブレーキ", "拘束"], """
## Meaning

自粛 means voluntarily exercising restraint or refraining from an activity. 自粛する can take the activity as an object with を.

- 主催者はイベントの開催を自粛した。 (しゅさいしゃはいべんとのかいさいをじしゅくした。) — The organizer refrained from holding the event.
- 外出の自粛を求める通知が届いた。 (がいしゅつのじしゅくをもとめるつうちがとどいた。) — A notice requesting that people refrain from going out arrived.

The first example reports an action taken. The second reports a request; it does not say that everyone complied.

## How the kanji combine

@自 contributes self and @粛 restraint or disciplined conduct. Together they name restraining one's own conduct: ジ + シュク, じしゅく.

## Synonyms and antonyms

&遠慮 (えんりょ) overlaps in holding back or refraining, often out of consideration. &控える (ひかえる) can mean limiting or refraining from something, and &我慢 (がまん) also has a self-restraint sense. Their other meanings and usual constructions differ.

## Distinctive meaning

"Voluntary" in the gloss does not prove that there was no request, pressure or recommendation. 自粛を求める can ask someone else to exercise restraint. The word alone does not establish whether an activity is legally prohibited.
"""),
    "厳粛": ("げんしゅく", "1262670", [1, 2], "solemn; grave", "kango",
             "noun, na-adjective, atmosphere", ["厳しい", "深刻"], """
## Meaning

厳粛 describes something solemn, grave or serious. It is a na-adjective: use 厳粛な before a noun.

- 式は厳粛な雰囲気の中で行われた。 (しきはげんしゅくなふんいきのなかでおこなわれた。) — The ceremony took place in a solemn atmosphere.
- その厳粛な事実を受け止めた。 (そのげんしゅくなじじつをうけとめた。) — I faced that sobering fact.

The first example concerns an atmosphere; the second concerns the seriousness of a fact. The word does not always describe a person's manner.

## How the kanji combine

@厳 contributes severity or strictness and @粛 solemn restraint. Their related meanings reinforce the serious, dignified impression. ゲン + シュク gives げんしゅく.

## Synonyms and antonyms

&厳しい (きびしい) concerns strictness or harshness more broadly. 静粛 (せいしゅく) concerns quietness; a quiet place is not necessarily solemn. 厳粛 describes more than the absence of sound.

## Distinctive meaning

Use 厳粛に for an adverbial description and 厳粛です as a polite predicate. The grave-truth sense can be rendered "sobering" or "harsh," rather than forcing English "solemn" into every context.
"""),
}

# title, visual distractors, direct exclusions, selected examples, meaning, mnemonic, notes, source-only rows
cards = {
    "窃": ("steal; secretly", ["切", "空", "窓"], ["盗", "密", "秘", "忍"],
        {"セツ": ["窃盗"]},
        "窃 concerns stealing or doing something secretly. &窃盗 (せっとう) is the main modern compound here. 穴 is the radical at the top.",
        "Find 穴 above 切 and imagine a hidden opening through which something is taken. This is a memory image, not an account of the character's history.",
        "- @盗 overlaps in stealing; @密, @秘 and @忍 have secrecy associations. @切 means cutting, @空 empty or sky, and @窓 a window; shared shapes do not make them theft words.\n- The source-only spellings are recognition information. They are not instructions to replace the usual &盗む or 密か (ひそか) in everyday writing.",
        {
            "ぬす.む": ("窃む (ぬすむ) — take secretly; an outside-table spelling verified by [Kanjipedia](https://www.kanjipedia.jp/kotoba/0003993300). 窃 writes ぬす and む remains kana. Source-only recognition.", []),
            "ひそ.か": ("Rare 窃か (ひそか) — secret or private, an adjectival spelling in the 密か family. The adverb is 窃かに (ひそかに), also verified by [Kanjipedia](https://www.kanjipedia.jp/kotoba/0003993400). 窃 writes ひそ; source-only here.", ["1612520"]),
        }),
    "窒": ("block; obstruct breathing", ["室", "空", "穴"], ["閉"],
        {"チツ": ["窒息", "窒素"]},
        "窒 has a blocking or closing association. &窒息 (ちっそく) concerns suffocation, while &窒素 (ちっそ) is nitrogen. 穴 is the top radical.",
        "Notice 穴 above 至 and imagine an opening blocked at its end. This is a modern-shape memory cue, not a historical derivation.",
        "- @室 means a room and has 宀 over 至; 窒 instead has 穴 over 至. @空 has a different lower part, and @穴 is the opening radical itself.\n- @閉 overlaps in closing. 窒息 is a particular whole word, not a universal substitute for every closing action.\n- Kanjipedia also lists ふさがる outside the standard-use readings. The frozen metadata has no kun reading, and this card's practice uses チツ through the small-っ forms shown above.",
        {}),
    "窮": ("cornered; reach a limit", ["安", "学", "力"], ["困", "極", "究", "苦", "貧", "難", "尽"],
        {"キュウ": ["窮屈", "窮地"]},
        "窮 concerns reaching a limit or being hemmed in, stuck or distressed. &窮屈 is cramped or constrained; &窮地 a predicament. 穴 is the top radical.",
        "Under 穴, find 身 beside 弓 and imagine a body squeezed into a space with no room to move. This is a memory image based on the modern shape, not an etymology.",
        "- @困, @苦, @貧 and @難 overlap in trouble or hardship; @極, @究 and @尽 in limits or thorough pursuit. Meaning depends on the complete word.\n- Compare the covered tops of @安, cheap or peaceful, and @学, study, with 穴 in 窮. @力 means power; its bent outline is not the 弓 at the lower right of 窮. These are shape comparisons, not shared meanings.\n- Source-only readings are retained for recognition, not interchangeable ways to read 窮屈 or 窮地.",
        {
            "キョウ": ("キョウ is retained in the frozen KANJIDIC2 inventory. The KANJIDIC2 panel on [Weblio](https://www.weblio.jp/content/%E7%AA%AE) repeats it, but no practical word example is established here. Use キュウ in the linked compounds; source-only.", []),
            "きわ.める": ("Rare 窮める (きわめる) — take to an extreme or reach a peak; see &極める. 窮 writes きわ and める remains kana. This does not merge the separate verb 究める, investigate thoroughly. Source-only here.", ["1591970", "2860220"]),
            "きわ.まる": ("窮まる (きわまる) — reach a limit or be at a loss, intransitive. 窮 writes きわ and まる remains kana; the pinned family particularly associates the stuck/dilemma sense with this spelling. Source-only.", ["1591960"]),
            "きわ.まり": ("窮まり (きわまり) — an end or limit, a noun in the 極まり family. 窮 writes きわ and まり remains kana. Source-only; not the separate きまり word for a rule.", ["2809700", "1609660"]),
            "きわ.み": ("窮み (きわみ) — an extreme, height or limit, a spelling in the 極み family. 窮 writes きわ and み remains kana. The spelling is not marked rare in that entry; source-only here describes its practice treatment.", ["1240190"]),
        }),
    "窯": ("kiln; firing furnace", ["窃", "窮", "空"], ["炉"],
        {"ヨウ": ["窯業"], "かま": ["窯"]},
        "窯 concerns a kiln or furnace for high-temperature processing. &窯業 names the broader ceramics industry. 穴 is the top radical.",
        "See 穴 over the 羊-like middle and four dots at the bottom, and picture a heated chamber. This is a modern-shape mnemonic, not a claim about the character's origin.",
        "- @炉 overlaps in furnace or hearth meanings. @窃 concerns theft, @窮 being cornered or at a limit, and @空 empty or sky.\n- &釜 (かま) is a cooking pot or kettle, not a safe spelling substitution for the heating equipment 窯. Identical pronunciation alone does not identify a word.",
        {}),
    "竜": ("dragon; dragon imagery", ["電", "車", "日"], ["辰"],
        {"リュウ": ["恐竜"], "たつ": ["竜", "竜巻"]},
        "竜 means dragon and contributes dragon imagery to compounds. &恐竜 is dinosaur and &竜巻 tornado. The frozen KANJIDIC2 index uses 立 (no. 117), visible at the top; other dictionaries, including Kanjipedia, group 竜 under 龍 (no. 212).",
        "Notice the 立-shaped top and the lower hooked, curling form, and picture a dragon lifting its head. This is a modern memory cue, not a reconstruction of its historical shape.",
        "- @電, electricity, also has a hooked lower outline but a different top. @車 means a vehicle and has a straight central stroke; @日 means sun or day and is just a simple box-like form. None means dragon.\n- @辰 names the zodiac Dragon, so its meaning can overlap even though it is a different character.\n- The linked &竜 article uses たつ as primary and recognizes りゅう and りょう with sense restrictions. Kanjipedia also lists リン. ロウ and いせ below are source-inventory information, not established everyday substitutions.",
        {
            "リョウ": ("竜 (りょう) — dragon, an additional reading in the same JMdict family as りゅう and たつ. The family also permits りょう for the shogi promoted-rook sense, but not たつ. Source-only here; the linked &竜 article uses たつ as primary.", ["1629170"]),
            "ロウ": ("ロウ is retained in the frozen KANJIDIC2 inventory and listed by [SLJFAQ's character index](https://kanji.sljfaq.org/k/u7ADC.html). No modern model word is asserted here. Source-only.", []),
            "いせ": ("いせ is retained in the frozen inventory and [SLJFAQ's kun list](https://kanji.sljfaq.org/k/u7ADC.html). JMdict recognizes irregular 竜蝦 (いせえび), spiny lobster, as a whole word; this does not establish a productive independent いせ reading. Do not substitute it for りゅう or たつ. Source-only.", ["1587250"]),
        }),
    "箇": ("counting individual units", ["固", "簡", "箱"], ["個"],
        {"カ": ["個所"]},
        "箇 is used in counting or referring to individual units. 箇所 (かしょ), taught in the existing &個所 article, identifies or counts particular places. 竹 is the radical, in its compressed top form.",
        "Find the bamboo top over 固 and imagine marking one unit at a time. This is a modern-shape memory aid, not an explanation of the character's history.",
        "- @個 overlaps in individual-unit and counting meanings. The article keeps 個所 as its primary spelling while explicitly explaining 箇所.\n- @固 means hard or firm, @簡 simple or brief, and @箱 a box. Look at the whole character below the bamboo top.\n- In 三ヶ所 (さんかしょ), the small written ヶ does not make the word さんけしょ. The linked article separates the noun and counter spellings.",
        {
            "コ": ("箇箇 (ここ) — individual or each, also written 個々/個個; verified by JMdict and [Kanjipedia](https://www.kanjipedia.jp/kotoba/0000717400). This is not the location pronoun ここ, 'here.' Source-only recognition.", ["1593190", "1288810"]),
        }),
    "篤": ("devoted; seriously ill", ["馬", "笛", "範"], ["厚", "忠", "病", "懇"],
        {"トク": ["危篤", "篤志家"]},
        "篤 has warmhearted or earnest-devotion meanings and a separate serious-illness branch. &篤志家 concerns charitable people; &危篤 a critical medical condition. 竹 is the radical in its compressed top form.",
        "Find the bamboo top above 馬 and imagine a dedicated keeper tending a horse. This is a memory cue, not a historical explanation or a suggestion that the illness sense concerns only horses.",
        "- @厚 and @懇 overlap in warmheartedness or sincerity, @忠 in devotion, and @病 in illness. 篤い is not the spelling for a physically thick book.\n- @馬 means horse, @笛 a flute, and @範 a model or pattern. Distinguish their lower parts.\n- The warmth sense of 篤い is explained in the linked &厚い article without changing that article's primary physical-thickness spelling or meaning.",
        {
            "あつ.い": ("篤い (あつい) — warmhearted or kind; see the qualified spelling note in &厚い. The separate serious-illness sense is restricted to 篤い in the dictionary. 篤 writes あつ and い remains kana; source-only here, not a physical-thickness example.", ["1275320"]),
        }),
    "簿": ("register; record book", ["時", "海", "新"], ["帳", "録", "記", "籍", "本", "誌"],
        {"ボ": ["名簿", "帳簿"]},
        "簿 concerns a register or record book. &名簿 lists names; &帳簿 is a ledger or register. 竹 is the radical in its compressed top form.",
        "Look for the bamboo top, the water-shaped part at lower left and 寸 at lower right, and imagine a carefully maintained record book. This is a modern-shape mnemonic, not an etymology.",
        "- @帳, @録, @記, @籍 and @誌 overlap in record-keeping; @本 can name a book more broadly. They are not interchangeable characters in every compound.\n- The closest comparison is @薄, thin: its grass top differs from the bamboo top of 簿. In the simpler shape comparisons, @時 means time and also has 寸 at the lower right; @海 means sea and shares the water-shaped strokes. @新 means new: distinguish its compact upper strokes from the bamboo top of 簿. These comparisons do not give them a record-book meaning.\n- Kanjipedia also records ホ outside the standard-use readings. The frozen metadata and linked examples select ボ.",
        {}),
    "粘": ("sticky; persistent", ["来", "古", "店"], ["着", "付", "執"],
        {"ネン": ["粘土"], "ねば.る": ["粘る"]},
        "粘 concerns stickiness and, figuratively, persistence. &粘る illustrates both branches; &粘土 is clay. 米 is the radical on the left.",
        "Find 米 beside 占 and imagine sticky rice holding its place. This is a modern-shape memory cue, not a claim that 占 means stickiness.",
        "- @着 and @付 overlap in sticking or attachment, and @執 in persistence. The word and situation determine whether the sense is physical or figurative.\n- @来 means come; compare its crossed strokes with the 米 at the left of 粘. @古 means old and has 十 over 口, while the right of 粘 is 占, with a different top. @店 means shop and places 占 under a different surrounding shape.\n- Kanjipedia also records デン. Rare 粘々 and 粘粘 are recognition spellings of &ねばねば; the article remains kana-first. Whole-word 粘土 alternatives do not establish a productive へな reading of 粘.",
        {}),
    "粛": ("solemn restraint; discipline", ["筆", "書", "津"], ["厳", "慎", "静", "敬", "節", "律"],
        {"シュク": ["自粛", "厳粛"]},
        "粛 concerns solemn restraint and disciplined conduct. &自粛 is voluntary restraint; &厳粛 solemnity or gravity. The indexing radical is 聿, whose brush-like strokes can be recognized in the upper part of the simplified character.",
        "Notice the brush-like upper strokes above the dense lower lines and imagine pausing to compose yourself before writing. This is a modern-shape mnemonic, not a historical derivation.",
        "- @厳 overlaps in severity, @慎 and @節 in restraint, @静 in quietness, @敬 in respectful conduct and @律 in discipline or regulation.\n- @筆 means a writing brush, @書 writing, and @津 a port. Their brush-shaped components do not give them the complete meaning of 粛.\n- 粛正 (しゅくせい), enforcing discipline, and 粛清 (しゅくせい), a purge, are distinct words. Shared pronunciation does not make their meanings identical.",
        {
            "スク": ("スク is retained as an additional on reading in the frozen KANJIDIC2 inventory. No modern practice example is asserted for it here; the linked compounds use シュク. Source-only.", []),
            "つつし.む": ("粛む (つつしむ) — compose oneself solemnly or respectfully, verified as an outside-table spelling by [Kanjipedia](https://www.kanjipedia.jp/kotoba/0003204800). 粛 writes つつし and む remains kana. Source-only, not a general replacement for 慎む or 謹む.", []),
        }),
}
