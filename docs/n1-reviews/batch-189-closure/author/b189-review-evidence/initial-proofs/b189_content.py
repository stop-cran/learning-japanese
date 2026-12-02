"""Off-runtime B189 definitions; source reconciliation and reviews are pending."""
BASE = "820171441344d381647139af76c196de3a7a0639"
MEMBERS = list("舶艇艦芳茎菌薪薫藍藤")
WEBLIO_WORDS = set()
ADDITIONAL_FORMS = {
    "recognition": ["薫く", "芳しくない"],
    "comparisons": ["青い", "いい"],
}
ADDITIONAL_IDS = {}
REUSES = {
    "香り": {"spelling": "薫り", "entryId": "1589820", "senses": [1],
            "senseNumber": 1, "rare": True, "recognitionOnly": True},
}
COMMON_EXTRA = {"薫": ["香り"]}
SUPPORT_SPELLINGS = {("薫", "香る"): "薫る"}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("舶", "ハク"): "In 船舶, 舶 is ぱく; 舶来 preserves はく. Learn each complete word.",
    ("芳", "かんば.しい"): "芳 writes かんば; しい remains kana.",
    ("薫", "かお.る"): "The linked 香る article explicitly teaches 薫る too: 薫 writes かお and る remains kana.",
}
PRIORITY_EXCEPTIONS = {
    "薫風": (
        "No non-search-only spelling containing 薫 has a qualifying priority tag "
        "in the pinned candidate inventory. 薫風1247370 has an unrestricted "
        "くんぷう reading, supplies frozen クン, uses existing 風, and has "
        "independently inspected Kanjipedia early-summer-breeze evidence. "
        "This is the explicit untagged fallback, not a frequency claim. "
        "薫製1247350 concerns smoking food; 薫陶1247360 concerns formative "
        "education; 薫香1247330 includes incense. 薫風 directly illustrates "
        "the fragrance branch without conflating those different senses."
    ),
}
CARD_EXTRA_FORMS = {
    "舶": ["舶"], "艇": ["艇"], "艦": ["艦", "軍艦", "戦艦"],
    "芳": ["芳名", "芳志", "芳しい", "芳しくない", "香ばしい"],
    "茎": ["茎", "根茎"], "菌": ["菌", "茸"],
    "薪": ["薪", "薪能"],
    "薫": ["薫", "薫る", "薫り", "薫製", "薫陶", "薫く"],
    "藍": ["藍", "藍色", "伽藍", "藍綬褒章"],
    "藤": ["藤", "葛藤", "藤色"],
}
WORD_EXTRA_FORMS = {
    "舶来": ["舶来品"], "競艇": ["ボート"],
    "艦艇": ["軍艦", "戦艦"], "芳しい": ["芳しい", "芳しくない", "香ばしい"],
    "茎": ["幹", "根茎"], "細菌": ["菌", "ウイルス"],
    "菌類": ["真菌", "茸", "黴"], "薪": ["薪", "薪能"],
    "薪炭": ["炭", "燃料"], "香る": ["薫る", "薫り"],
    "藍": ["藍色", "藍染め"], "藤": ["藤色", "藤棚"],
}
ORIGINS = {
    "舶": ("phonetic-compound", "白",
           "Kanjipedia analyzes 舶 as the boat element 舟 plus the sound element 白. The latter is a sound cue, not a claim that ships are white."),
    "艇": ("phonetic-compound", "廷",
           "Kanjipedia analyzes 艇 as 舟 for the boat association plus 廷 as the sound element."),
    "艦": ("phonetic-compound", "監",
           "Kanjipedia analyzes 艦 as 舟 for the boat association plus 監 as the sound element. The modern warship meaning is not derived by translating 監 as an English word."),
    "芳": ("phonetic-compound", "方",
           "Kanjipedia analyzes 芳 as the plant element 艸 plus 方 as the sound element, associated with the fragrance of plants."),
    "茎": ("phonetic-compound", None,
           "Kanjipedia analyzes the older form 莖 as a plant element plus a sound element; modern 茎 is a simplified form. The modern lower strokes should not be read as a literal story about a plant."),
    "菌": ("phonetic-compound", "囷",
           "Kanjipedia analyzes 菌 as the plant element 艸 plus the sound element 囷, the enclosing shape around 禾. This historical classification is not a modern claim that bacteria are plants."),
    "薪": ("compound, phonetic-compound", "新",
           "Kanjipedia analyzes 薪 as 艸 plus 新, with the latter contributing sound and an older firewood-gathering association. The modern meaning of 新, new, does not mean that firewood must be newly cut."),
    "薫": ("phonetic-compound", None,
           "Kanjipedia analyzes the older 薰 as 艸 plus the sound element 熏. Modern 薫 is a simplified form. The older form's 17 strokes do not replace this card's sourced 16-stroke modern form."),
    "藍": ("phonetic-compound", "監",
           "Kanjipedia analyzes 藍 as the plant element 艸 plus 監 as the sound element. A historical sound relationship is not a promise that both characters have the same modern Japanese reading."),
    "藤": ("phonetic-compound", "滕",
           "Kanjipedia analyzes 藤 as the plant element 艸 plus 滕 as the sound element, associated with climbing plants."),
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "船舶": ("せんぱく", "1392080", [1], "vessels; ships", "kango",
            "noun, transport", ["船", "舟", "ボート", "ヨット", "ランチ", "艦艇"], """
## Meaning

船舶 names ships or vessels as a general category. It is useful in descriptions of ports, navigation and shipping, rather than only one particular kind of ship.

- 港には多くの船舶が停泊している。 (みなとにはおおくのせんぱくがていはくしている。) — Many vessels are anchored in the harbor.
- 船舶の安全について学んだ。 (せんぱくのあんぜんについてまなんだ。) — I learned about vessel safety.

The noun does not change form for singular or plural; 多くの supplies "many" in the first example.

## How the kanji combine

@船 and @舶 both have ship associations. This is a combination of related meanings, not a ship carrying a second ship. セン + ハク appears as せんぱく: 舶 is ぱく here.

## Synonyms and antonyms

&船 (ふね), also written &舟, is the broad everyday boat/ship word. &艦艇 (かんてい) specifically names naval vessels. &ボート can also mean a boat, especially a rowing boat on its own.

## Distinctive meaning

船舶 does not by itself mean warships or passenger ships only. Identify the vessel type separately when it matters. Its broad shipping-category use is not a fixed size boundary between 船 and 舶.
"""),
    "舶来": ("はくらい", "1475450", [1], "imported; foreign-made", "kango",
           "noun, trade", ["輸入"], """
## Meaning

舶来 describes something imported or foreign-made. Learn 舶来の + noun and 舶来品 (はくらいひん), "imported goods."

- 祖父は舶来の時計を大切にしていた。 (そふははくらいのとけいをたいせつにしていた。) — My grandfather treasured a foreign-made watch.
- 博物館には昔の舶来品が展示されている。 (はくぶつかんにはむかしのはくらいひんがてんじされている。) — Imported goods from the past are displayed in the museum.

## How the kanji combine

@舶 contributes the ship association and @来 coming. The combination suggests something coming from abroad by ship: ハク + ライ, はくらい. That meaning aid does not establish how a particular item was transported.

## Synonyms and antonyms

&輸入 (ゆにゅう) names importing; 輸入品 names imported goods. 国産 (こくさん), domestically produced, is a useful contrast.

## Distinctive meaning

舶来 highlights foreign origin. It does not guarantee high quality, high price, or that the owner bought the item abroad. The examples describe possessions and exhibits, not the action of personally importing them.
"""),
    "競艇": ("きょうてい", "1234200", [1], "motorboat racing", "kango",
           "noun, sport", [], """
## Meaning

競艇 is motorboat racing, particularly the Japanese racing and betting sport known as kyotei. It is not the ordinary word for taking a rowing boat out on a lake.

- 友人と競艇を観戦した。 (ゆうじんときょうていをかんせんした。) — I watched motorboat racing with a friend.
- 競艇のレースが始まった。 (きょうていのレースがはじまった。) — The motorboat race began.

The first example describes watching; it does not say that the speaker raced or placed a bet.

## How the kanji combine

@競 contributes competition and @艇 boats. The established sport name combines キョウ + テイ, きょうてい. The dictionary meaning is more specific than the literal "competing boats."

## Synonyms and antonyms

ボートレース is another way to refer to boat racing. The noun &ボート alone names a boat, not this event. 漕艇 (そうてい) concerns rowing and is not the same sport.

## Distinctive meaning

Use the full word for the named motorboat sport, not automatically for any race involving watercraft. The spelling's 艇 does not mean that every craft called a 艇 must be a racing boat.
"""),
    "艦艇": ("かんてい", "1214760", [1], "naval vessels; warships", "kango",
           "noun, transport, military", ["船", "舟", "ボート"], """
## Meaning

艦艇 names naval vessels or warships. It can refer collectively to vessels of different kinds; context supplies their number and type.

- 港に艦艇が停泊している。 (みなとにかんていがていはくしている。) — Naval vessels are anchored in the harbor.
- 資料で艦艇の種類を調べた。 (しりょうでかんていのしゅるいをしらべた。) — I looked up types of naval vessels in reference material.

## How the kanji combine

@艦 contributes warships, and @艇 boats or smaller craft. Their combination groups naval vessels rather than naming a boat's individual parts: カン + テイ, かんてい.

## Synonyms and antonyms

軍艦 (ぐんかん) is another warship word. &船舶 (せんぱく) and &船 (ふね) are broader vessel words and need not be military. &艦隊 (かんたい) is an organized fleet, not merely a synonym for any one ship.

## Distinctive meaning

艦艇 does not mean "battleship" exclusively. 戦艦 (せんかん) names that more specific type. The characters' large/small associations are a learning aid, not a universal technical classification by tonnage.
"""),
    "艦隊": ("かんたい", "1214740", [1], "naval fleet; armada", "kango",
           "noun, military, groups", [], """
## Meaning

艦隊 is a naval fleet: ships organized as a group. It is a noun.

- 艦隊が港を出た。 (かんたいがみなとをでた。) — The fleet left the harbor.
- この本は艦隊の歴史を紹介している。 (このほんはかんたいのれきしをしょうかいしている。) — This book introduces the history of the fleet.

In the first example, が marks the departing group; を marks the place it leaves.

## How the kanji combine

@艦 supplies the naval-vessel meaning and @隊 an organized unit or body. 艦 modifies 隊: a fleet of warships. カン + タイ gives かんたい.

## Synonyms and antonyms

&艦艇 (かんてい) names naval vessels, whereas 艦隊 presents them as an organized fleet. &軍隊 (ぐんたい) names armed forces or troops more broadly.

## Distinctive meaning

Several unrelated ships happening to share a harbor are not necessarily a 艦隊. Nor is 艦隊 the general word for a fleet of delivery vans: the naval association matters.
"""),
    "芳香": ("ほうこう", "1517760", [1], "fragrance; sweet aroma", "kango",
           "noun, senses", ["香り", "におい", "香水", "匂う"], """
## Meaning

芳香 is a pleasant fragrance or sweet aroma. It is a noun, as in 芳香を放つ (ほうこうをはなつ), "give off a fragrance."

- 花が芳香を放っている。 (はながほうこうをはなっている。) — The flowers are giving off a sweet fragrance.
- 部屋にバラの芳香が漂っていた。 (へやにバラのほうこうがただよっていた。) — The fragrance of roses lingered in the room.

## How the kanji combine

@芳 and @香 both contribute a fragrance association. The related meanings reinforce one another: ホウ + コウ, ほうこう. This is not a list of two different perfumes.

## Synonyms and antonyms

&香り (かおり) also names an aroma or fragrance. &におい is broader and can be pleasant or unpleasant. 悪臭 (あくしゅう), a bad smell, provides a useful contrast.

## Distinctive meaning

芳香 describes the perceived scent; it does not automatically name a bottled perfume product. The examples identify the source with 花 or バラ. English "fragrance" can name either a scent or a product, so attend to the Japanese construction.
"""),
    "芳しい": ("かんばしい", "1578885", [1, 2], "fragrant; favorable", "wago",
            "i-adjective, senses, evaluation", ["良い", "いい", "有利", "上等", "優秀", "香る", "匂う"], """
## Meaning

芳しい has a fragrant sense and an evaluative sense concerning a reputation, condition or result. The evaluative use is usually negative: 芳しくない (かんばしくない), "not good; unsatisfactory."

- 花の芳しい香りがした。 (はなのかんばしいかおりがした。) — There was a sweet fragrance of flowers.
- 試験の結果は芳しくなかった。 (しけんのけっかはかんばしくなかった。) — The examination results were not good.

It is an い-adjective. The negative replaces final い with くない; past negative is くなかった. Do not insert な before a following noun.

## How the kanji combine

@芳 writes かんば, while しい is the visible ending. This is a native adjective, not a two-kanji compound.

## Synonyms and antonyms

&良い (よい) gives a broader positive evaluation. &芳香 (ほうこう) names a fragrance as a noun. 香ばしい (こうばしい), especially appetizing roasted aromas, is a different adjective.

## Distinctive meaning

The second example evaluates results; it does not describe their smell. The spelling 芳しい also occurs with the separate reading かぐわしい, "fragrant." That does not make the readings interchangeable in every use; this article teaches かんばしい and its negative evaluation pattern.
"""),
    "茎": ("くき", "1251950", [1], "stalk; plant stem", "wago",
          "noun, plants", ["幹"], """
## Meaning

茎 is a plant's stalk or stem. It is a noun, and の identifies the plant whose stem you mean.

- この花は茎が長い。 (このはなはくきがながい。) — This flower has a long stem.
- セロリの茎を切った。 (セロリのくきをきった。) — I cut the celery stalks.

The word itself does not distinguish one stalk from several.

## How the kanji combine

@茎 writes the whole native noun くき. Its on reading ケイ appears in compounds such as 根茎 (こんけい), a rhizome. That compound does not change the reading of the standalone noun.

## Synonyms and antonyms

&幹 (みき) is the trunk of a tree. &根 (ね) names a root, and &葉 (は) a leaf. These are plant-part comparisons, not three antonyms of 茎.

## Distinctive meaning

A stem need not be above ground: 根茎 is an underground stem, not simply another name for a root. The separate dictionary word 茎 (なかご), including a sword's tang, is not the plant noun くき taught here.
"""),
    "細菌": ("さいきん", "1295590", [1], "bacteria; bacterium", "kango",
           "noun, biology", [], """
## Meaning

細菌 means a bacterium or bacteria. The Japanese noun does not change form for singular and plural.

- 顕微鏡で細菌を観察した。 (けんびきょうでさいきんをかんさつした。) — I observed bacteria through a microscope.
- 授業で細菌について学んだ。 (じゅぎょうでさいきんについてまなんだ。) — I learned about bacteria in class.

The first example marks the instrument with で and the observed organisms with を.

## How the kanji combine

@細 contributes smallness or fineness, and @菌 microorganisms. 細 modifies 菌 in the established biological word: サイ + キン, さいきん.

## Synonyms and antonyms

菌 (きん) has broader uses involving bacteria and fungi. &菌類 (きんるい) names fungi, not a synonym for all bacteria. ウイルス means a virus and is a different category.

## Distinctive meaning

細菌 does not mean "something that necessarily causes disease." The word identifies a kind of organism, not its effect in a particular situation. The homophone 最近 (さいきん), "recently," is an entirely different word.
"""),
    "菌類": ("きんるい", "1241980", [1], "fungi", "kango",
           "noun, biology", [], """
## Meaning

菌類 names fungi, including familiar examples such as mushrooms and molds. It is a category noun.

- 授業で菌類について学んだ。 (じゅぎょうできんるいについてまなんだ。) — I learned about fungi in class.
- キノコは菌類の一種だ。 (キノコはきんるいのいっしゅだ。) — Mushrooms are a type of fungus.

一種 (いっしゅ) means a kind or type; the second sentence does not identify a particular mushroom species.

## How the kanji combine

@菌 contributes the fungus association here, and @類 a kind or category. キン + ルイ gives きんるい. Translate the established whole word, not every possible sense of 菌 at once.

## Synonyms and antonyms

真菌 (しんきん) is a related technical fungus term. &細菌 (さいきん) means bacteria. Both words contain 菌, but that shared character does not make them interchangeable biological labels.

## Distinctive meaning

菌類 is not a synonym for germs that cause illness. It also does not tell you whether a mushroom is edible. These examples explain a vocabulary category, not food-safety advice.
"""),
    "薪": ("まき", "1365010", [1], "firewood", "wago",
          "noun, fuel", ["木"], """
## Meaning

薪 is firewood, especially pieces cut or split from logs. This article uses まき.

- 冬に備えて薪を用意した。 (ふゆにそなえてまきをよういした。) — I prepared firewood for winter.
- 小屋に薪を積んだ。 (こやにまきをつんだ。) — I stacked firewood in the shed.

These are examples of using the noun, not instructions for lighting or managing a fire.

## How the kanji combine

@薪 is one kanji read まき in this native word. No following kana mark an ending.

## Synonyms and antonyms

薪 can also be read たきぎ. The dictionary gives that reading a kindling/twigs-and-branches branch as well as a shared firewood use; the two readings do not form an absolute material boundary. &薪炭 (しんたん) groups firewood and charcoal. &木材 (もくざい) concerns wood as material more generally.

## Distinctive meaning

The word identifies wood as fuel rather than a living tree. Recognizing たきぎ does not require changing every まき to that reading. In 薪能 (たきぎのう), fire-lit outdoor noh performance, learn the established whole compound.
"""),
    "薪炭": ("しんたん", "1365030", [1], "firewood and charcoal", "kango",
           "noun, fuel", ["薪"], """
## Meaning

薪炭 groups firewood and charcoal as fuels. It is a noun; it does not describe a chemical mixture of the two.

- 昔、この町では薪炭を売っていた。 (むかし、このまちではしんたんをうっていた。) — In the past, firewood and charcoal were sold in this town.
- 資料で薪炭の利用を調べた。 (しりょうでしんたんのりようをしらべた。) — I investigated the use of firewood and charcoal in reference material.

## How the kanji combine

@薪 contributes firewood and @炭 charcoal. This is a paired list of related materials: シン + タン, しんたん.

## Synonyms and antonyms

&薪 (まき) names firewood alone, and 炭 (すみ) charcoal. 燃料 (ねんりょう), fuel, is broader and includes other materials.

## Distinctive meaning

薪炭 is useful for describing a fuel category, trade or historical practice. It does not say that every household used both materials, or that any fuel can be called 薪炭.
"""),
    "薫風": ("くんぷう", "1247370", [1], "balmy early-summer breeze", "kango",
           "noun, weather, seasons", ["風", "そよそよ"], """
## Meaning

薫風 is a pleasant early-summer breeze, evoking the scent of fresh leaves. Kanjipedia marks it as a summer seasonal word.

- 薫風が心地よく吹く。 (くんぷうがここちよくふく。) — A pleasant early-summer breeze blows.
- 手紙に「薫風」という言葉を使った。 (てがみに「くんぷう」ということばをつかった。) — I used the word "kunpuu" in a letter.

The first sentence follows Kanjipedia's short model clause, with its headword filled in. The second talks about the word itself.

## How the kanji combine

@薫 contributes fragrance and @風 wind. The combination evokes a fragrant breeze. クン + フウ appears as くんぷう; retain the final long vowel.

## Synonyms and antonyms

&風 (かぜ) is the broad wind/breeze word. &香る (かおる), also written 薫る, is a verb about a pleasant scent, not another weather noun.

## Distinctive meaning

薫風 carries a seasonal image rather than naming every warm gust or giving a measured wind speed. Use it when that early-summer image matters; ordinary 風 is broader.
"""),
    "香る": ("かおる", "1589830", [1], "be fragrant; smell sweet", "wago",
           "godan-verb, intransitive, senses", ["匂う", "嗅ぐ", "香り", "におい"], """
## Meaning

香る means to give off a pleasant scent or be fragrant. 薫る is another spelling in the same dictionary family.

- バラがほのかに香る。 (バラがほのかにかおる。) — The roses give off a faint fragrance.
- 風薫る五月。 (かぜかおるごがつ。) — May, with its fragrant breeze.

The second is Kanjipedia's short phrase under 薫る, not a complete sentence with a stated predicate about May.

## How the kanji combine

In 香る, @香 writes かお and る remains kana. The alternative 薫る uses @薫 for the same かお. The primary spelling of this article remains 香る; it does not create two different verbs.

## Synonyms and antonyms

&匂う (におう) also describes giving off a smell. &香り (かおり) is the related fragrance noun. 香りがする describes a scent being perceptible; &芳香 (ほうこう) is another fragrance noun. &におい is broader and need not be pleasant.

## Distinctive meaning

香る is intransitive: the thing giving off a scent can take が. It is not the action of deliberately sniffing something. It is a godan verb despite ending in る: 香らない (かおらない), 香ります (かおります), 香って (かおって).
"""),
    "藍": ("あい", "1549400", [1, 2, 3], "indigo; indigo plant", "wago",
          "noun, plants, dye, color", ["青", "青い", "紺"], """
## Meaning

藍 names the plant used to produce indigo, the indigo dye, or the indigo color. The plant name is often written in kana as アイ or あい.

- 畑で藍を育てている。 (はたけであいをそだてている。) — They grow indigo plants in the field.
- 布を藍で染めた。 (ぬのをあいでそめた。) — I dyed the cloth with indigo.

The first example concerns a plant. In the second, で identifies the dye, not the resulting color.

## How the kanji combine

@藍 writes the whole native word あい. There is no two-kanji compound to divide. The color word 藍色 (あいいろ) adds 色, color.

## Synonyms and antonyms

インディゴ also names indigo dye. &青 (あお) is a broader blue word. &紺 (こん) names navy or deep blue, and &瑠璃 (るり) can name lapis blue as well as the stone. English blue glosses overlap without making these Japanese shade names identical.

## Distinctive meaning

Use context to distinguish a plant, a dye and a color. 藍色の布 (あいいろのぬの), indigo-colored cloth, does not by itself prove which dye was used. Nor does 藍 identify every plant that can produce a blue dye.
"""),
    "藤": ("ふじ", "1449910", [1], "wisteria", "wago",
          "noun, plants", [], """
## Meaning

藤 is wisteria, a climbing plant with hanging flower clusters.

- 庭の藤が咲いた。 (にわのふじがさいた。) — The wisteria in the garden bloomed.
- 藤の花を見に行った。 (ふじのはなをみにいった。) — I went to see the wisteria flowers.

The second sentence uses 見に行く (みにいく), go to see; it does not mean "go while looking."

## How the kanji combine

@藤 is one kanji with the native reading ふじ. A dictionary's katakana フジ can identify the same plant; it is not a different pronunciation.

## Synonyms and antonyms

藤棚 (ふじだな) is a wisteria trellis or arbor. 藤色 (ふじいろ) names a light purple color, related to &紫 (むらさき); it is not the plant itself.

## Distinctive meaning

Read this standalone plant name ふじ. The character also appears in surnames, but this article is not a surname-reading rule. Do not assign the reading of an entire name to the plant noun.
"""),
}

# title, distractors, direct exclusions, selected examples, meaning, mnemonic,
# notes, source-only rows (display explanation and complete-family ids)
cards = {
    "舶": ("seagoing ship", ["白", "泊", "目"], ["船", "舟", "艇", "艦", "器"],
           {"ハク": ["船舶", "舶来"]},
           "舶 has a ship association, especially a large seagoing vessel. &船舶 (せんぱく) is a broad vessel word; &舶来 (はくらい) concerns imported or foreign-made goods. The 舟 radical is on the left.",
           "Find 舟 beside 白 and picture a ship with a bright sail. The imagined sail is a memory aid, not the character's origin.",
           "- @船 and @舟 also concern ships or boats. @艇 and @艦 have boat and warship associations. These overlap rather than creating absolute English size categories.\n- @器 has the English gloss vessel, but concerns a container, not a ship. That English ambiguity is kept out of meaning choices.\n- @白 is white, @泊 lodging or anchoring, and @目 an eye. Their different meanings make useful shape comparisons.\n- Kanjipedia additionally records おおぶね; the pinned JMdict 舶 (つむ) is archaic. Neither changes this card's frozen empty kun list.", {}),
    "艇": ("small boat; craft", ["庭", "建", "近"], ["船", "舟", "器"],
           {"テイ": ["競艇", "艦艇"]},
           "艇 has a boat or smaller-craft association. &競艇 (きょうてい) is motorboat racing; &艦艇 (かんてい) names naval vessels. The 舟 radical appears on the left.",
           "Find 舟 beside 廷 and imagine a narrow craft alongside a long landing. This is a visual memory scene, not a historical derivation.",
           "- The small-boat association is a guide, not a technical maximum size. Compound meanings matter. @船 and @舟 are broader boat words; @器 concerns a container, despite its English vessel gloss.\n- @庭 means a garden/courtyard, @建 build, and @近 near. Compare their extended lower strokes with the right side of 艇.\n- Kanjipedia also lists こぶね outside the standard-use table. The frozen metadata here has テイ and no kun reading.", {}),
    "艦": ("warship", ["監", "鑑", "皿"], ["船", "舟", "艇", "器"],
           {"カン": ["艦艇", "艦隊"]},
           "艦 concerns a warship. &艦艇 (かんてい) names naval vessels, while &艦隊 (かんたい) is an organized fleet. The 舟 radical is the left-hand boat element.",
           "Find the boat element beside the dense 監 block and imagine a lookout aboard a ship. This image helps memory; the sound component is not a literal command to supervise.",
           "- @監 concerns supervising, @鑑 a mirror or model, and @皿 a dish. Shared-looking blocks do not make those ship words.\n- 軍艦 (ぐんかん) is a warship; 戦艦 (せんかん) is a battleship. 艦 is not limited to the latter class. @船, @舟 and @艇 are broader vessel comparisons. @器 has a different container sense of English vessel.\n- Kanjipedia also lists いくさぶね, while frozen metadata keeps an empty kun list. That difference does not invalidate either source's documented scope.", {}),
    "芳": ("fragrant; favorable reputation", ["方", "万", "花"], ["香", "薫", "良", "佳", "善", "宜", "好", "評"],
           {"ホウ": ["芳香"], "かんば.しい": ["芳しい"]},
           "芳 has pleasant-fragrance and favorable-reputation associations. &芳香 (ほうこう) is a fragrance; &芳しい (かんばしい) also evaluates results, usually in the negative 芳しくない. The indexing radical 艸 appears as the grass top 艹.",
           "See the grass top over 方 and imagine a flower's fragrance spreading in every direction. This is a memory image, not the origin of 方 or 芳.",
           "- 芳名 (ほうめい) can politely refer to another person's name, or mean a good reputation. 芳志 (ほうし) concerns kindness. These are not descriptions of physical smell.\n- @香 and @薫 overlap in fragrance. @良, @佳, @善, @宜 and @好 have positive-quality glosses; @評 includes reputation. These English labels can overlap without making every Japanese compound interchangeable.\n- @方 means direction/way, @万 ten thousand, and @花 a flower. Flower and fragrance are related, not the same meaning.\n- 芳しい can also be read かぐわしい in a separate dictionary entry. Kanjipedia also records かおり. These do not replace the frozen reading かんば.しい.", {}),
    "茎": ("plant stem; stalk", ["経", "径", "怪"], ["幹", "柄"],
           {"くき": ["茎"]},
           "茎 names a plant's stem or stalk, also extended to stem-like shapes. &茎 (くき) is the standalone plant noun. The radical 艸 appears as the grass top 艹.",
           "Find the grass top over the compact lower block. Picture leaves growing from an upright stalk. This is only a modern-shape memory cue.",
           "- @幹 overlaps in trunk or stem and @柄 in a stalk or shaft. The exact plant part or object still needs context.\n- @経 concerns passing through or managing, @径 a path/diameter, and @怪 strangeness. Their shared lower outline is not evidence that they all mean stem.\n- Kanjipedia's additional なかご is a separate lexical use, including a sword's tang. It does not make the existing word 中心 (ちゅうしん) support 茎 or add a new reading to this frozen metadata.",
           {"ケイ": ("Source-only here: 根茎 (こんけい), a rhizome or underground stem, illustrates ケイ. It remains recognition material rather than a linked practice word in this lesson.", ["1803840"]),
            "キョウ": ("Source-only metadata: キョウ is preserved from the frozen dictionary, but this lesson has no independently verified non-name word example for it. It is not asked in practice; do not infer it from くき or こんけい.", [])}),
    "菌": ("fungus; bacterium", ["困", "国", "園"], [],
           {"キン": ["細菌", "菌類"]},
           "菌 appears in words about fungi and bacteria. &細菌 (さいきん) means bacteria; &菌類 (きんるい) means fungi. The radical 艸 appears as the grass top 艹; the character's historical plant association is not a modern biological classification.",
           "Find a grass top above a frame enclosing 禾 and imagine a small organism inside that frame. This is a visual mnemonic, not a drawing of an actual cell.",
           "- 菌 does not mean that an organism necessarily causes illness. Learn the whole word rather than treating every 菌 compound as a synonym for a harmful germ.\n- Kanjipedia and JMdict also recognize 菌 with mushroom readings きのこ and たけ, outside the frozen empty kun list. The mushroom word is usually written in kana; these readings are not added to practice here.\n- @困 means trouble, @国 a country, and @園 a garden. Their enclosures are shape comparisons, not fungus meanings.", {}),
    "薪": ("firewood; kindling", ["新", "親", "折"], ["木"],
           {"シン": ["薪炭"], "まき": ["薪"]},
           "薪 names wood used as fuel. &薪 (まき) is firewood, and &薪炭 (しんたん) groups firewood and charcoal. The radical 艸 appears as the grass top 艹.",
           "Find the grass top over 新 and imagine a bundle of cut wood. The picture does not claim that every piece is freshly cut.",
           "- まき and たきぎ are both genuine readings. JMdict particularly associates まき with cut or split logs and gives たきぎ a kindling branch; this is not an absolute division between materials.\n- @新 is new, @親 a parent/intimate, and @折 folding or breaking. Compare the lower outlines without treating the characters as fuel words.\n- @木 names wood more broadly and is not a safe competing English meaning here.",
           {"たきぎ": ("Source-only here: 薪 (たきぎ), firewood or kindling, is a real reading. The linked article is headed 薪 (まき) and explains the overlap; this lesson practices まき rather than presenting two readings as two different wood substances.", ["1365010"])}),
    "薫": ("fragrance; scenting", ["勲", "重", "動"], ["香"],
           {"クン": ["薫風"], "かお.る": ["香る"]},
           "薫 concerns pleasant fragrance and scenting, with related smoking and formative-influence uses. &薫風 (くんぷう) is an early-summer breeze; the linked &香る (かおる) article also teaches 薫る. The radical 艸 appears as the grass top 艹.",
           "Notice the grass top, dense middle and four dots below. Picture a scent rising through the shape. This is a memory aid, not the historical sound analysis.",
           "- 薫製 (くんせい) is a spelling used for smoked food or smoking food, and 薫陶 (くんとう) concerns formative education. The fragrance image alone does not determine every compound's meaning.\n- &香り (かおり) records 薫り as a rare spelling; that noun-spelling flag is not assigned to the separate verb 薫る.\n- @勲 concerns meritorious service, @重 heaviness, and @動 movement. Compare their central shapes. @香 overlaps in fragrance.\n- Kanjipedia additionally lists かおりぐさ and たく; these do not change the frozen クン and かお.る lists.", {}),
    "藍": ("indigo dye; indigo plant", ["監", "皿", "艦"], ["青", "紺"],
           {"あい": ["藍"]},
           "藍 is associated with the indigo plant, its dye and its color. &藍 (あい) explains those uses separately. The radical 艸 appears as the grass top 艹.",
           "See the grass top above 監 and picture leaves above a dye vessel. This is a memory scene, not a literal analysis of 監.",
           "- @監 concerns supervising, @皿 a dish and @艦 a warship. Shared components do not give them the indigo meaning or the same Japanese reading.\n- @青 is broader blue and @紺 navy/deep blue. Those English color glosses can overlap without identifying the Japanese color words. Lapis lazuli is a different material, not another name for indigo dye.\n- 伽藍 (がらん), a temple, is a Buddhist loanword abbreviation, not a compositional phrase about indigo. 藍綬褒章 (らんじゅほうしょう) is the Medal with Blue Ribbon. Neither is added as a new support article here.",
           {"ラン": ("Source-only here: 藍色 also has the dictionary reading らんしょく, illustrating ラン; its other reading is あいいろ. This recognition example is not a rule for replacing あい in every 藍 word.", ["1549410"])}),
    "藤": ("wisteria; climbing vine", ["勝", "朕", "服"], [],
           {"ふじ": ["藤"]},
           "藤 names wisteria and has a broader climbing-vine association. &藤 (ふじ) teaches the plant name. The radical 艸 appears as the grass top 艹.",
           "Find the grass top over the dense lower block and imagine hanging clusters of flowers. The picture is a mnemonic, not an account of the character's historical sound element.",
           "- 葛藤 (かっとう) means conflict or discord in its usual reading; it does not mean a wisteria flower. Its other whole-word dictionary reading つづらふじ is a separate lexical use, not a general reading replacement.\n- 藤色 (ふじいろ) names a light purple color. The color compound does not make every use of 藤 a color word.\n- @勝 concerns winning, @朕 an emperor's first-person pronoun, and @服 clothing. Compare their 月-shaped left blocks with the lower part of 藤; none means wisteria.\n- Personal-name readings are not a practice objective here.",
           {"トウ": ("Source-only here: 葛藤 (かっとう), conflict or discord, illustrates トウ in an established compound. Its other constituent 葛 has no card in the current accepted set, so this is not a new support article.", ["1208780", "2464550"]),
            "ドウ": ("Source-only metadata: ドウ is preserved from the frozen dictionary. No independently verified non-name word example is supplied here, and it is not offered for practice.", [])}),
}
