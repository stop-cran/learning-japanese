"""Off-runtime B190 definitions; source reconciliation and reviews are pending."""
BASE = "d6e1c4d7de940ce1088e31ed6c13880c8dacb6a8"
MEMBERS = list("藩藻虐虜虞蛮衡衰衷褐")
WEBLIO_WORDS = set()
ADDITIONAL_IDS = {}
ADDITIONAL_FORMS = {
    "comparisons": ["恐怖", "恐れる", "憂慮", "危ない", "濫用", "乱暴", "低下",
                    "下降", "釣り合う", "差し引き", "茶色い", "茶", "気持ち", "中心"],
}
REUSES = {
    "いじめる": {"spelling": "虐める", "entryId": "1195140", "senses": [1],
               "senseNumber": 1, "rare": False, "recognitionOnly": True,
               "supportGloss": "bully; pick on (usually written in kana)"},
}
COMMON_EXTRA = {"虐": ["いじめる"]}
SUPPORT_SPELLINGS = {("虞", "恐れ"): "虞"}
SUPPORT_SENSES = {("虞", "恐れ"): [2]}
RARE_SUPPORT_SPELLINGS = {("虞", "恐れ")}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("虐", "しいた.げる"): "虐 writes しいた; げる remains kana.",
    ("虞", "おそれ"): "虞 writes the whole おそれ. This is a rare spelling to recognize, not the recommended spelling for new sentences.",
    ("衰", "おとろ.える"): "衰 writes おとろ; える remains kana.",
    ("衷", "チュウ"): "In 折衷, セツ + チュウ becomes せっちゅう.",
    ("褐", "カツ"): "カツ + ショク becomes かっしょく in 褐色.",
}
PRIORITY_EXCEPTIONS = {
    "恐れ": (
        "Target-spelling exception for 虞 only: the pinned scan finds no qualifying "
        "non-search-only spelling containing 虞. Primary 恐れ1236660 carries ichi1/news1 "
        "and teaches useful fear/risk senses; alternate 虞 carries no priority tag "
        "and is explicitly rare. Sense2 risk is usually kana. Kanjipedia independently "
        "verifies standard おそれ and a harmful-outcome 虞がある use. Select おそれ "
        "for recognition of this standard character reading while recommending kana "
        "for risk writing. Do not transfer primary-spelling or reading tags to 虞. "
        "Untagged 虞美人草1245270 supplies グ but is less directly useful for the "
        "risk meaning; retain it as a sourced recognition example without a new article."
    ),
}
CARD_EXTRA_FORMS = {
    "藩": ["藩", "藩主", "藩士", "廃藩置県", "封建"],
    "藻": ["藻", "海藻", "藻類", "藍藻"],
    "虐": ["虐げる", "虐待", "虐める", "虐め", "残虐"],
    "虜": ["虜", "捕虜", "虜囚", "とりく"],
    "虞": ["恐れ", "虞", "虞美人草", "慮る", "憂える", "欺く", "誤る", "望む", "楽しむ"],
    "蛮": ["野蛮", "蛮勇", "南蛮", "えびす"],
    "衡": ["均衡", "平衡", "衡"],
    "衰": ["衰える", "衰退", "盛衰"],
    "衷": ["折衷", "衷心"],
    "褐": ["褐", "褐色", "茶褐色"],
}
WORD_EXTRA_FORMS = {
    "藩": ["藩", "廃藩置県"], "藩主": ["藩士"],
    "藻": ["藻", "藻類"], "海藻": ["海藻", "藻類"],
    "虐待": ["虐げる", "いじめる"], "虐げる": ["虐待", "いじめる"],
    "虜": ["虜"], "捕虜": ["虜", "囚人"],
    "恐れ": ["恐れ", "虞"], "野蛮": ["野蛮", "蛮勇"],
    "蛮勇": ["勇気", "勇敢"], "均衡": ["平衡", "不均衡"],
    "平衡": ["均衡"], "衰える": ["弱まる", "弱める", "栄える"],
    "衰退": ["衰退", "低下"], "折衷": ["折衷", "和洋折衷", "妥協"],
    "衷心": ["衷心", "中心", "忠心", "内心", "本音"],
    "褐色": ["褐色", "茶色", "茶褐色"],
}
ORIGINS = {
    "藩": ("phonetic-compound", "潘",
           "Kanjipedia analyzes 藩 as the plant element 艸 plus 潘 as a sound element, originally associated with an enclosure or fence. The historical formation is separate from the Japanese domain system."),
    "藻": ("phonetic-compound", None,
           "Kanjipedia describes a phonetic formation involving the plant element, water and a sound element, giving 巢 or 喿 in its account. These older-form alternatives are not a literal story about three mouths eating a tree."),
    "虐": ("compound", None,
           "Kanjipedia describes an older combination of a tiger element and a claw association, connected with cruelty; the modern form is abbreviated. This is the source's historical account, not an instruction to treat every tiger-component character as cruel."),
    "虜": ("phonetic-compound", "虍",
           "Kanjipedia describes the older form as combining @力 and a piercing element with 虍 as a historical sound cue. Modern 虜 is a later variant. Its present 男-like lower outline does not establish a literal tiger-man etymology."),
    "虞": ("phonetic-compound", None,
           "Kanjipedia analyzes the older form with 虍 and the sound element 吳, an older form related to @呉. It describes the fear meaning as a borrowed use, not the literal combination of tiger and an ancient state's name."),
    "蛮": ("phonetic-compound", None,
           "Kanjipedia analyzes the older character as @虫 plus a sound element; modern 蛮 is a simplified later form. Its historical use as an outsider label reflects the speakers' prejudice, not a fact about the people described."),
    "衡": ("phonetic-compound", "行",
           "Kanjipedia describes an older horn-and-person combination with @行 supplying sound: a crosspiece associated with an animal's horns, later connected with a balance beam and weighing. The central modern shape is not a literal fish."),
    "衰": ("pictograph", None,
           "Kanjipedia traces the older shape to a grass rain garment and describes decline as a borrowed meaning. It is not a picture of a person becoming weak."),
    "衷": ("compound, phonetic-compound", "中",
           "Kanjipedia analyzes 衷 as @衣 plus @中, with a related meaning and sound contribution: an inner garment, then inside and sincerity. This historical account is separate from any modern mnemonic."),
    "褐": ("phonetic-compound", None,
           "Kanjipedia analyzes the older form as @衣 plus 曷 as a sound element, associated with coarse clothing. Modern 褐 is simplified; its dark-brown sense is separately documented."),
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "藩": ("はん", "1481760", [1], "feudal domain", "kango", "noun, history", [], """
## Meaning

藩 names a han: a domain governed by a daimyo, a regional lord, in Japan's Edo and early Meiji periods. It can refer to the domain's governing organization as well as its territory.

- 江戸時代には多くの藩があった。 (えどじだいにはおおくのはんがあった。) — There were many domains in the Edo period.
- この資料で藩の歴史を調べた。 (このしりょうではんのれきしをしらべた。) — I researched the domain's history using this material.

## How the kanji combine

@藩 stands alone with the on reading ハン, はん. It also follows a place name in the name of a particular domain; it is not a second word meaning a family.

## Synonyms and antonyms

&藩主 (はんしゅ) is the domain's lord; 藩士 (はんし), a domain retainer, is a different role. &国 (くに) has broader country and historical province uses; it is not an exact replacement for this administrative unit.

## Distinctive meaning

The English translation "clan" can hide the territory and government involved. Start with "domain," not merely a group of relatives. 藩 is a historical category, not the current word for a Japanese prefecture.
"""),
    "藩主": ("はんしゅ", "1481780", [1], "domain lord; daimyo", "kango", "noun, history, people", [], """
## Meaning

藩主 is the lord of a Japanese feudal domain. It names the person, not the domain's entire population.

- 藩主が城に住んでいた。 (はんしゅがしろにすんでいた。) — The domain lord lived in the castle.
- 博物館で藩主の肖像画を見た。 (はくぶつかんではんしゅのしょうぞうがをみた。) — I saw a portrait of the domain lord at the museum.

## How the kanji combine

@藩 is the domain and @主 its lord or master. 藩 modifies 主: the lord of that domain. ハン + シュ gives はんしゅ.

## Synonyms and antonyms

大名 (だいみょう), daimyo, is a related historical title. &藩 (はん) names the domain itself. 藩士 (はんし) is a retainer, not another pronunciation or rank-equivalent word for its lord.

## Distinctive meaning

This is not a modern job title for a prefectural governor. Keep the historical office separate from modern administration and from a generic head of a household.
"""),
    "藻": ("も", "1402240", [1], "algae; waterweed", "wago", "noun, nature", ["海藻"], """
## Meaning

藻 names algae or waterweed, including seaweed in suitable contexts. The everyday word is broader than a single biological group and is not restricted to the sea.

- 池に藻が生えている。 (いけにもがはえている。) — Algae are growing in the pond.
- 水槽の藻を取り除いた。 (すいそうのもをとりのぞいた。) — I removed the algae from the tank.

## How the kanji combine

@藻 stands alone and writes the one-mora word も. The kana is not an abbreviation of the on reading ソウ.

## Synonyms and antonyms

&海藻 (かいそう) specifically means seaweed. 藻類 (そうるい) is another algae/waterweed term. A waterweed label alone does not identify a species or say whether it is edible.

## Distinctive meaning

The pond and tank examples concern freshwater growth, so "seaweed" would be too narrow there. Do not confuse this noun with the unrelated particle も, "also"; spelling, context and grammar identify the word.
"""),
    "海藻": ("かいそう", "1201590", [1], "seaweed", "kango", "noun, nature", [], """
## Meaning

海藻 is seaweed. It can describe marine growth or seaweed used as food; the word alone does not guarantee that a particular species is edible.

- 海岸で海藻を観察した。 (かいがんでかいそうをかんさつした。) — I observed seaweed at the coast.
- サラダに海藻を加えた。 (サラダにかいそうをくわえた。) — I added seaweed to the salad.

## How the kanji combine

@海 supplies the sea association and @藻 algae or waterweed. 海 narrows the kind of growth: カイ + ソウ, かいそう.

## Synonyms and antonyms

&藻 (も) is broader and can occur in freshwater contexts. わかめ and 昆布 (こんぶ) name particular kinds of seaweed, not every 海藻.

## Distinctive meaning

Do not use the literal sea association to call every plant by the shore 海藻. Nor does the cooking example make it exclusively a food word.
"""),
    "虐待": ("ぎゃくたい", "1226950", [1], "abuse; ill-treatment", "kango",
            "noun, suru-verb, transitive, treatment", ["虐げる", "いじめる", "濫用"], """
## Meaning

虐待 is abuse or ill-treatment. 虐待する is transitive: the person or animal mistreated takes を.

- 児童虐待を防ぐ取り組みが必要だ。 (じどうぎゃくたいをふせぐとりくみがひつようだ。) — Efforts to prevent child abuse are needed.
- 動物を虐待してはいけない。 (どうぶつをぎゃくたいしてはいけない。) — You must not mistreat animals.

The first example names abuse as the thing to prevent; the second names the animal affected by 虐待する.

## How the kanji combine

@虐 contributes cruel treatment and @待 treating or dealing with someone. 虐 qualifies the treatment. ギャク + タイ gives ぎゃくたい; 待 does not mean waiting for someone here.

## Synonyms and antonyms

&虐げる (しいたげる) concerns oppressing or persecuting someone. &いじめる is bullying or picking on someone. &濫用 (らんよう) concerns misuse or excessive use, such as abuse of authority; English "abuse" does not make the Japanese words interchangeable.

## Distinctive meaning

虐待 is a serious description, not a neutral word for being strict. It need not refer only to physical violence. This vocabulary example does not determine a particular case's legal classification.
"""),
    "虐げる": ("しいたげる", "1226910", [1], "oppress; persecute", "wago",
             "verb, ichidan, transitive, treatment", ["いじめる"], """
## Meaning

虐げる means to oppress or persecute someone, treating them cruelly or unjustly. It is a transitive ichidan verb.

- 弱い立場の人を虐げてはならない。 (よわいたちばのひとをしいたげてはならない。) — We must not oppress people in vulnerable positions.
- 虐げられている人々を支援する。 (しいたげられているひとびとをしえんする。) — Support people who are being oppressed.

In the first example, を marks the people affected by 虐げる. In the second, 虐げられている is passive: those people receive the oppressive treatment.

## How the kanji combine

@虐 writes しいた; げる is the written ending. Useful forms are 虐げます (しいたげます), 虐げて (しいたげて) and 虐げない (しいたげない).

## Synonyms and antonyms

&虐待 (ぎゃくたい) names abuse and takes する. &いじめる means bully or pick on. These meanings overlap, but their different endings and constructions must not be copied from one verb to another.

## Distinctive meaning

This is not an ordinary description of giving difficult homework or setting a firm rule. The word presents the treatment as oppressive or unjust; the examples reject that treatment.
"""),
    "捕虜": ("ほりょ", "1514260", [1], "prisoner of war; captive", "kango",
            "noun, people, history", ["虜", "囚人"], """
## Meaning

捕虜 is a prisoner of war or captive, especially someone captured in war. It is a noun naming the captured person.

- 戦争の後、捕虜が帰国した。 (せんそうのあと、ほりょがきこくした。) — After the war, the prisoners of war returned to their country.
- 捕虜の待遇について学んだ。 (ほりょのたいぐうについてまなんだ。) — I learned about the treatment of prisoners of war.

## How the kanji combine

@捕 supplies capturing and @虜 a captive. The whole word names a captured person: ホ + リョ, ほりょ. Keep りょ together as one mora.

## Synonyms and antonyms

&虜 (とりこ) also has a captive sense, but can describe being captivated by something. &囚人 (しゅうじん) is a broader prisoner word and does not by itself establish prisoner-of-war status.

## Distinctive meaning

Do not automatically use 捕虜 for every person in prison or every hostage. The word points to war captivity; these examples are vocabulary guidance, not a legal decision about a person's status.
"""),
    "虜": ("とりこ", "1585420", [1, 2], "captive; captivated person", "wago",
          "noun, people, feelings", ["囚人"], """
## Meaning

虜 can name a captive. Figuratively it describes someone whose attention or feelings have been captured by another person or thing.

- 敵の虜になった兵士が解放された。 (てきのとりこになったへいしがかいほうされた。) — The soldier who had become the enemy's captive was released.
- 彼女の歌声の虜になった。 (かのじょのうたごえのとりこになった。) — I was captivated by her singing voice.

Xの虜になる means to become X's captive or to become captivated by X. The singing example is figurative, not a claim of literal imprisonment.

## How the kanji combine

@虜 alone writes the complete word とりこ. Its compound reading リョ appears in &捕虜 (ほりょ); do not mechanically read the standalone word from that compound.

## Synonyms and antonyms

&捕虜 particularly concerns war captivity. &囚人 (しゅうじん) is another prisoner word, but it does not automatically fit the singing example.

## Distinctive meaning

The dictionary also has an archaic standalone 虜 read りょ, in a separate entry. That recognized reading is not another pronunciation to substitute in every とりこ expression. This article teaches とりこ with both literal and figurative uses.
"""),
    "恐れ": ("おそれ", "1236660", [1, 2], "fear; risk", "wago",
           "noun, feelings, possibility", ["恐怖", "恐れる", "心配", "不安", "憂慮", "危険", "びくびく", "ひやひや", "はらはら", "怖い"], """
## Meaning

恐れ names fear or concern. In おそれがある it also expresses a risk that an unwanted event may occur; that risk sense is usually written in kana.

- 彼は失敗への恐れを口にした。 (かれはしっぱいへのおそれをくちにした。) — He expressed his fear of failure.
- 大雨で電車が止まるおそれがある。 (おおあめででんしゃがとまるおそれがある。) — There is a risk that heavy rain will stop the trains.

For the second pattern, put a plain-form verb before おそれがある: 止まるおそれがある. With a noun, use の, as in 遅延のおそれ (ちえんのおそれ), "risk of delay." This warns of a possibility; it does not report that the event has already happened.

## How the kanji combine

In 恐れ, @恐 writes おそ and れ remains kana, as in the noun related to &恐れる (おそれる). The dictionary also recognizes @虞 alone as a rare spelling of the complete おそれ. 虞がある is a recognition spelling, not a reason to replace ordinary おそれがある in your own writing.

## Synonyms and antonyms

&恐怖 (きょうふ) names fear or terror; &心配 (しんぱい) is worry or concern. &危険 (きけん) names danger. Those overlaps do not make their grammar interchangeable with clause + おそれがある.

## Distinctive meaning

Do not use the risk construction as a neutral prediction of a welcome outcome. Keep emotional fear and an unwanted event's possibility distinct; the same noun family supports both. Rare spellings do not make the ordinary pronunciation おそれ rare.
"""),
    "野蛮": ("やばん", "1537590", [1], "barbaric; savage", "kango",
           "noun, na-adjective, behavior", ["乱暴"], """
## Meaning

野蛮 describes something as barbaric, savage or uncivilized. It is a strong negative judgment. Learn it through criticism of behavior, not as a neutral classification of a people or culture.

- 暴力で解決しようとするのは野蛮だ。 (ぼうりょくでかいけつしようとするのはやばんだ。) — Trying to resolve things through violence is barbaric.
- 野蛮な行為を許してはいけない。 (やばんなこういをゆるしてはいけない。) — We must not condone barbaric acts.

Before a noun use 野蛮な, as in 野蛮な行為; at the end of a plain sentence use 野蛮だ.

## How the kanji combine

@野 has wilds or open-country associations, and @蛮 contributes rough or barbaric behavior. Their established combination is an evaluation, not a literal statement that someone is outdoors. ヤ + バン gives やばん.

## Synonyms and antonyms

&乱暴 (らんぼう) also criticizes rough or violent behavior. &蛮勇 (ばんゆう) is foolhardy courage, a different noun. &丁寧 (ていねい), careful or polite, can contrast with rough treatment in a particular situation.

## Distinctive meaning

Historical texts may use this word with prejudiced assumptions about outsiders. Recognizing that usage does not endorse it. Nor should a learner use 野蛮 merely to describe an unfamiliar custom.
"""),
    "蛮勇": ("ばんゆう", "1482580", [1], "foolhardy courage; recklessness", "kango",
           "noun, behavior", ["乱暴"], """
## Meaning

蛮勇 is foolhardy courage: rushing ahead without sufficient thought. It is not straightforward praise for bravery.

- あれは勇気ではなく、蛮勇だった。 (あれはゆうきではなく、ばんゆうだった。) — That was not courage but recklessness.
- 蛮勇を振るって断行する。 (ばんゆうをふるってだんこうする。) — Push ahead with foolhardy courage.

The second is a short Kanjipedia model clause, with its headword placeholder expanded. It illustrates the expression, not a recommendation to act recklessly.

## How the kanji combine

@蛮 qualifies @勇, courage, as rash or foolhardy. バン + ユウ gives ばんゆう, with a long ゆう.

## Synonyms and antonyms

&勇気 (ゆうき), courage, and &勇敢 (ゆうかん), brave, do not by themselves imply this lack of judgment. &乱暴 (らんぼう) can describe recklessness too, but also has rough-treatment and violence senses.

## Distinctive meaning

The contrast is not that courage means absence of danger. 蛮勇 criticizes the way someone proceeds without adequate thought. A cautious decision can still require courage.
"""),
    "均衡": ("きんこう", "1241270", [1], "balance; equilibrium", "kango",
           "noun, suru-verb, intransitive, balance", ["平衡", "バランス", "釣り合う", "差し引き"], """
## Meaning

均衡 is balance or equilibrium between things. It is useful for opposing forces, supply and demand, and other things that balance one another.

- 需要と供給の均衡が崩れた。 (じゅようときょうきゅうのきんこうがくずれた。) — The balance between supply and demand broke down.
- 二つの勢力は均衡している。 (ふたつのせいりょくはきんこうしている。) — The two forces are in equilibrium.

均衡する is intransitive: the things that balance are the subject. 均衡を保つ (きんこうをたもつ) is a separate pattern meaning to maintain a balance.

## How the kanji combine

@均 contributes evenness and @衡 balance or weighing. The related associations combine in キン + コウ, きんこう.

## Synonyms and antonyms

&平衡 (へいこう) and &バランス overlap in balance. &釣り合う (つりあう) is a verb, "balance; be well matched." 不均衡 (ふきんこう) means imbalance.

## Distinctive meaning

Balance is not a promise of fairness or of numerical identity in every respect. &平等 (びょうどう) concerns equality; choose the word for the relationship you mean, not from a single English association.
"""),
    "平衡": ("へいこう", "1507310", [1], "equilibrium; balance", "kango",
           "noun, balance", ["バランス", "釣り合う", "差し引き"], """
## Meaning

平衡 is equilibrium or balance. It can concern physical balance or a balanced state described in science.

- 体の平衡を保つ。 (からだのへいこうをたもつ。) — Maintain the body's balance.
- 授業で化学平衡について学んだ。 (じゅぎょうでかがくへいこうについてまなんだ。) — I learned about chemical equilibrium in class.

The first expression uses the noun with を保つ, "maintain." The second identifies a particular scientific kind of equilibrium.

## How the kanji combine

@平 contributes evenness or levelness and @衡 balance. ヘイ + コウ gives へいこう. The relationship is reinforcing, not a command to make a street flat.

## Synonyms and antonyms

&均衡 (きんこう) and &バランス also express balance. Their uses overlap; the two examples here do not establish that 平衡 is restricted to science or that 均衡 cannot describe physical forces.

## Distinctive meaning

Learn the whole expression rather than substituting it for every English "balance." For example, &差し引き (さしひき) can name a financial balance after deductions, not the body's physical equilibrium.
"""),
    "衰える": ("おとろえる", "1372430", [1], "weaken; decline", "wago",
             "verb, ichidan, intransitive, change", ["衰退", "低下", "下降"], """
## Meaning

衰える means to weaken or decline in strength, vigor or ability. It is an intransitive ichidan verb: the thing that weakens takes が.

- 運動不足で体力が衰えた。 (うんどうぶそくでたいりょくがおとろえた。) — My physical strength declined through lack of exercise.
- 彼の集中力はまだ衰えていない。 (かれのしゅうちゅうりょくはまだおとろえていない。) — His ability to concentrate has not yet weakened.

The second sentence denies a decline up to now; it does not predict that one must occur later.

## How the kanji combine

@衰 writes おとろ; える remains kana. Forms include 衰えます (おとろえます), 衰えて (おとろえて) and 衰えない (おとろえない).

## Synonyms and antonyms

弱まる (よわまる), become weaker, overlaps. Weakening something deliberately instead calls for a transitive expression such as 弱める (よわめる). &衰退 (すいたい) is a decline noun that also takes する.

## Distinctive meaning

Do not treat 衰える as the transitive "weaken something." &低下 (ていか) can name a decline in a measured level too, but not every downward movement is loss of vigor.
"""),
    "衰退": ("すいたい", "1372550", [1], "decline; decay", "kango",
           "noun, suru-verb, intransitive, change", ["低下", "下降"], """
## Meaning

衰退 is decline or decay in strength, activity or prosperity. 衰退する is intransitive: the industry, power or activity that declines takes が.

- 地域の産業が衰退している。 (ちいきのさんぎょうがすいたいしている。) — Local industry is declining.
- その都市の衰退の原因を調べた。 (そのとしのすいたいのげんいんをしらべた。) — I investigated the causes of that city's decline.

The second example treats the decline as a noun with の; it does not say that the speaker caused it.

## How the kanji combine

@衰 contributes weakening and @退 retreating or receding. The related meanings reinforce decline: スイ + タイ, すいたい.

## Synonyms and antonyms

&衰える (おとろえる) is a related verb. &低下 (ていか) can mean a decrease in a level or quality. &発展 (はってん), development, and &繁栄 (はんえい), prosperity, provide contextual contrasts.

## Distinctive meaning

This is not the ordinary verb for an aircraft descending or for a person politely declining an invitation. The English word "decline" spans several Japanese expressions; specify what is becoming less active or prosperous.
"""),
    "折衷": ("せっちゅう", "1385960", [1], "compromise; blending", "kango",
           "noun, suru-verb, transitive, ideas", ["混ぜる", "混合", "混ざる", "混じる"], """
## Meaning

折衷 means bringing together elements of different ideas or styles in a compromise or blend. 折衷する is transitive: the ideas or features combined can take を.

- 二人の意見を折衷した案を作った。 (ふたりのいけんをせっちゅうしたあんをつくった。) — We made a proposal combining the two people's views.
- この建物は和洋折衷の様式だ。 (このたてものはわようせっちゅうのようしきだ。) — This building has a style blending Japanese and Western elements.

## How the kanji combine

Kanjipedia places @折's dividing sense alongside 折衷; @衷 contributes a middle or balanced position. Learn their established combination as a compromise or blending, not literal paper folding. セツ + チュウ becomes せっちゅう.

## Synonyms and antonyms

妥協 (だきょう), compromise or making concessions, overlaps, but does not always involve combining features into one proposal or design. &混ぜる (まぜる) is a broader mixing verb; not every physical mixture is a 折衷. 折衷案 (せっちゅうあん) is a compromise proposal.

## Distinctive meaning

折衷 does not promise that both sides contribute exactly half or that every combination is successful. The dictionary also recognizes 折中 as a spelling of the same word; the primary spelling here is 折衷.
"""),
    "衷心": ("ちゅうしん", "1426810", [1], "innermost feelings; sincerity", "kango",
           "noun, feelings", ["気持ち", "感情", "胸"], """
## Meaning

衷心 names one's innermost feelings or sincere heart. Learn it in expressions such as 衷心より, "from the bottom of one's heart."

- 衷心より同情する。 (ちゅうしんよりどうじょうする。) — Sympathize sincerely, from the heart.
- 衷心よりお礼申し上げます。 (ちゅうしんよりおれいもうしあげます。) — I offer my sincere thanks.

The first is a short Kanjipedia model clause, with the headword placeholder expanded. The second uses a formal expression of thanks. Here より indicates the figurative source of the feeling; it is not a comparison meaning "more than."

## How the kanji combine

@衷 contributes the inner or sincere part and @心 the heart or mind. 衷 qualifies 心: one's inner heart. チュウ + シン gives ちゅうしん.

## Synonyms and antonyms

&気持ち (きもち) is a broader everyday feeling word. 本音 (ほんね), one's real feelings or intentions, is not automatically a replacement in a formal expression of thanks. &中心 (ちゅうしん), a center, shares the pronunciation but not this meaning.

## Distinctive meaning

Use the formal expression as a whole; 衷心 is not a general replacement for "I feel" in conversation. 忠心 (ちゅうしん), loyalty, is another distinct word, not an alternative spelling to substitute here.
"""),
    "褐色": ("かっしょく", "1208800", [1], "dark brown; tanned color", "kango",
           "noun, color", ["茶色", "茶色い", "茶"], """
## Meaning

褐色, read かっしょく, is dark brown, including the brown color of tanned skin. It is a noun: use 褐色の before another noun.

- 木の実は褐色だった。 (きのみはかっしょくだった。) — The nut was dark brown.
- 日に焼けて肌が褐色になった。 (ひにやけてはだがかっしょくになった。) — My skin turned brown from the sun.

The second example describes a color change, not a recommendation about sun exposure.

## How the kanji combine

@褐 supplies the brown association and @色 color. 褐 modifies 色. カツ + ショク becomes かっしょく, with small っ.

## Synonyms and antonyms

&茶色 (ちゃいろ) is the everyday brown noun; &茶色い is its adjective. 茶褐色 (ちゃかっしょく) names a dark reddish-brown shade. These color words do not specify a unique numerical color value.

## Distinctive meaning

The same spelling 褐色 also has a separate historical color word, かちいろ, very dark indigo rather than brown. JMdict also records かついろ and かちんいろ in that family. Those are recognized readings, not mistakes, but do not substitute them in this article's brown-color examples.
"""),
}

# title, three choices, direct exclusions, selected reading examples, meaning,
# mnemonic, notes, unselected frozen-reading dispositions
cards = {
    "藩": ("feudal domain", ["落", "番", "薄"], ["領", "封", "垣"],
           {"ハン": ["藩", "藩主"]},
           "藩 names a Japanese historical domain and its governing organization. &藩 (はん) explains the category, and &藩主 (はんしゅ) names its lord. The radical 艸 appears as the grass top 艹.",
           "Find the grass top, water-shaped strokes and 番-like lower block; imagine a boundary around a domain. This is a memory scene, not a derivation of the political system.",
           "- A 藩 is not simply a family clan or a modern prefecture.\n- @落 means falling, @番 a turn or number, and @薄 thin or dilute. Their lower shapes distinguish them from 藩.\n- @領 overlaps territory; @垣 is a fence. @封 appears in related feudal vocabulary such as 封建 (ほうけん), but that whole word does not make domain the general meaning of bare 封. The historical enclosure meaning is separate from the modern domain explanation.\n- Kanjipedia also lists outside-table まがき, fence. It is not added to the frozen empty kun list.", {}),
    "藻": ("algae; aquatic growth", ["操", "燥", "巣"], ["草"],
           {"ソウ": ["海藻"], "も": ["藻"]},
           "藻 concerns algae or waterweed. &藻 (も) is the broad noun; &海藻 (かいそう) specifies seaweed. The radical 艸 appears as the grass top 艹, with water-shaped strokes below it.",
           "Find the grass top, water side and three box-like shapes over 木; imagine growth spreading in water. The boxes are a shape cue, not literal mouths.",
           "- 藻 is not restricted to marine growth or to edible seaweed. Its everyday range is not a precise modern biological classification.\n- @操 concerns operating, @燥 drying and @巣 a nest. Shared lower outlines do not give them the algae meaning. @草 has a broader grass/weed meaning.\n- The particle も and the mourning word 喪 (も) are different lexical identities, not alternate meanings of this plant word.\n- Kanjipedia's additional あや concerns an ornate-pattern or literary branch, not an ordinary replacement reading in 海藻.", {}),
    "虐": ("oppress; cruel treatment", ["虚", "虎", "慮"], ["圧", "惨"],
           {"ギャク": ["虐待"], "しいた.げる": ["虐げる"]},
           "虐 concerns oppressive or cruel treatment. &虐待 (ぎゃくたい) is abuse, and &虐げる (しいたげる) means oppress or persecute. The radical 虍 is the upper-left tiger-shaped frame.",
           "Notice the tiger-shaped frame over the short lower strokes and remember cruel treatment. This modern-shape cue does not add a new historical derivation.",
           "- &いじめる (いじめる), bully or pick on, also has the spelling 虐める. Its usual kana spelling and retained article remain unchanged.\n- @虚 is empty or false, @虎 a tiger, and @慮 consideration. A shared top does not make each character an oppression word.\n- @圧 overlaps oppression and @惨 cruelty; @蛮 can criticize barbaric behavior. These are meaning comparisons, not unrestricted word substitutions.\n- Kanjipedia also lists outside-table むごい. The frozen metadata and this lesson's practice remain separate.", {}),
    "虜": ("captive; enthralled", ["虎", "男", "力"], ["囚", "捕"],
           {"リョ": ["捕虜"], "とりこ": ["虜"]},
           "虜 concerns captivity and, figuratively, being captivated. &捕虜 (ほりょ) is a prisoner of war; &虜 (とりこ) can be a captive or someone enthralled by something. The radical 虍 is the upper-left frame.",
           "Find the tiger-shaped frame above a 男-like block containing 力. Picture a captive under a frame; do not treat that picture as the origin of the character.",
           "- @虎 is a tiger, @男 a man or male, and @力 power. Those modern component comparisons do not mean that 虜 literally says tiger-man.\n- @囚 and @捕 overlap captivity and capturing. A figurative とりこ is not automatically a prisoner of war.\n- The source's modern thirteen strokes are retained; an older glyph in character dictionaries has a different count.\n- Kanjipedia additionally records historical servant and outsider labels. They are not neutral modern labels to apply to people.",
           {"ロ": ("Recognition-only here: Kanjipedia independently lists ロ outside the standard-use table. No verified non-name compound is supplied for practice.", []),
            "とりく": ("Source-only metadata: とりく is preserved from the frozen source, but no verified word written with 虜 is supplied. The separate word 屠戮 (とりく) is not evidence for this spelling.", ["2843210"])}),
    "虞": ("risk; apprehension", ["虜", "呉", "虎"], ["恐", "怖", "危", "険", "慮", "憂", "悩", "煩"],
           {"おそれ": ["恐れ"]},
           "虞 is encountered as おそれ, apprehension or risk. The linked &恐れ (おそれ) article teaches the usual noun and explicitly recognizes 虞 as a rare spelling. For a risk that something may happen, start with ordinary kana おそれがある. The radical 虍 is the upper-left frame.",
           "Find a tiger-shaped frame over an 呉-like lower block and imagine worrying about what is underneath. This is a shape memory aid, not the historical sound account.",
           "- Selecting おそれ for recognition does not recommend the rare spelling 虞 for every use of the noun. 虞 writes all of おそれ, with no trailing kana.\n- @虜 means captive, @呉 names Wu/China, and @虎 a tiger. Similar parts do not give them the risk meaning.\n- @恐 and @怖 overlap fear; @危 and @険 danger; @慮, @憂, @悩 and @煩 concern or worry. Their Japanese words are not unrestricted substitutes.\n- The remaining verbal readings below are source-only lookup data. This lesson does not invent 虞-written verbs from ordinary words with those pronunciations.",
           {"グ": ("Recognition-only here: 虞美人草 (ぐびじんそう), common poppy, illustrates グ. The complete pinned dictionary word is verified; it is not a new support article or a risk expression.", ["1245270"]),
            "おもんぱか.る": ("Source-only metadata: preserved from the frozen character dictionary; no verified word written with 虞 is supplied here. Do not infer this spelling from 慮る.", ["1553100"]),
            "はか.る": ("Source-only metadata: preserved from the frozen character dictionary; no verified word written with 虞 is supplied here.", ["1600650", "1600660"]),
            "うれ.える": ("Source-only metadata: preserved from the frozen character dictionary; no verified word written with 虞 is supplied here. The ordinary 憂える family is separate.", ["1588580"]),
            "あざむ.く": ("Source-only metadata: preserved from the frozen character dictionary; no verified word written with 虞 is supplied here. Do not infer it from 欺く.", ["1225420"]),
            "あやま.る": ("Source-only metadata: preserved from the frozen character dictionary; no verified word written with 虞 is supplied here. Do not infer it from 誤る.", ["1271300"]),
            "のぞ.む": ("Source-only metadata: preserved from the frozen character dictionary; no verified word written with 虞 is supplied here. Do not infer it from 望む.", ["1519630"]),
            "たの.しむ": ("Source-only metadata: preserved from the frozen character dictionary; no verified word written with 虞 is supplied here. Do not infer it from 楽しむ.", ["1207270"])}),
    "蛮": ("barbaric; rough", ["変", "恋", "虫"], ["虐", "粗", "荒", "暴"],
           {"バン": ["野蛮", "蛮勇"]},
           "蛮 concerns rough or barbaric behavior in &野蛮 (やばん) and foolhardiness in &蛮勇 (ばんゆう). Its historical outsider labels are derogatory, not neutral descriptions of a culture. The radical 虫 is the lower part.",
           "Compare the shared-looking tops of 蛮, 変 and 恋, then find 虫 at the bottom of 蛮. The shape distinguishes the characters without implying that any people are insects.",
           "- @変 concerns change, @恋 romantic longing, and @虫 insects. The bottom of each character is different.\n- @粗 and @荒 overlap roughness, @暴 violence, and @虐 cruelty. A broad English comparison does not make every compound interchangeable.\n- 南蛮 (なんばん) has several historical and modern senses. A food name containing it is not a rule for interpreting every use of 蛮.",
           {"えびす": ("Recognition-only here: Kanjipedia lists 蛮 (えびす), a historical derogatory outsider label. It is not the Ebisu deity, and the separate 夷/戎 dictionary family is not evidence for a new 蛮 practice word.", ["1156020", "1250500"])}),
    "衡": ("balance; weigh", ["衛", "街", "術"], ["均", "平", "量", "称"],
           {"コウ": ["均衡", "平衡"]},
           "衡 concerns balancing or weighing. &均衡 (きんこう) and &平衡 (へいこう) both express balance or equilibrium. The indexing radical 行 is split between the left and right sides.",
           "See the two outer sides of 行 as a frame around a balanced central block. The fish-like outline in the middle is only a modern shape comparison.",
           "- @衛 concerns guarding, @街 a street or town, and @術 technique. Their shared outer frame does not give them the same meaning.\n- @均 and @平 overlap evenness; @量 and @称 include weighing or measuring associations. These are direct comparisons, not a rule that all their compounds mean equilibrium.\n- Kanjipedia additionally lists はかり, はかる and くびき outside the standard-use table. They do not alter the frozen empty kun list.", {}),
    "衰": ("wane; weaken", ["日", "中", "口"], ["弱", "耗", "減", "朽", "枯"],
           {"スイ": ["衰退"], "おとろ.える": ["衰える"]},
           "衰 concerns losing strength or vigor. &衰える (おとろえる) is an intransitive verb, and &衰退 (すいたい) a decline noun that also takes する. The radical 衣 is embedded in the outer strokes.",
           "Find the extra horizontal stroke across the central box-like part, then the spreading lower strokes. That line helps distinguish weakening 衰 from sorrowful 哀.",
           "- @哀 concerns sorrow or pity, @衣 clothing and @裏 the reverse side. @表, outward surface or front, has another similar spreading lower outline but a different upper part. The historical garment origin does not make clothing the meaning of modern 衰える.\n- For smaller shape comparisons, @日 (sun/day) has a line inside its box, @中 (middle) a crossing vertical, and @口 (mouth) an empty box. In 衰, notice the central box and the horizontal stroke extending beyond it; these comparisons are not claims about its historical components.\n- @弱 overlaps weakness; @耗, @減, @朽 and @枯 overlap loss or deterioration in appropriate contexts. They are not interchangeable verbs for every decline.\n- Kanjipedia also gives outside-table サイ. It is not added to the frozen スイ list.", {}),
    "衷": ("inner feelings; sincerity", ["哀", "表", "喪"], ["中", "内", "心", "真", "忠", "懇"],
           {"チュウ": ["折衷", "衷心"]},
           "衷 concerns an inner or middle position and sincere inner feelings. &折衷 (せっちゅう) is compromise or blending; &衷心 (ちゅうしん) names one's innermost feelings. The radical 衣 is arranged around the central 中 shape.",
           "Find 中 inside the outer clothing-like strokes and imagine what is held inside. This memory aid stays separate from the sourced historical formation.",
           "- @哀 is sorrow, @表 an outward surface or chart, and @喪 mourning or loss. Compare their middle and lower shapes.\n- @中 and @内 overlap middle/inside; @心 the heart or mind; @真, @忠 and @懇 sincerity or faithfulness. These broad labels require care, not automatic word substitution.\n- The primary sourced stroke count is nine. The frozen source's additional ten-stroke annotation is not silently discarded or used to change the modern stroke file.\n- Kanjipedia additionally lists うち, こころ and まこと; the frozen kun list remains empty.", {}),
    "褐": ("dark brown; coarse clothing", ["渇", "掲", "喝"], ["茶", "衣", "布"],
           {"カツ": ["褐色"]},
           "褐 has a dark-brown sense and an older coarse-clothing sense. &褐色 (かっしょく) teaches the brown color word. The radical 衣 appears as the left-hand 衤, not the similar 礻.",
           "Find the clothing side 衤 and the 日-like top of the right-hand block; imagine a brown garment. This is a modern mnemonic, not a historical color derivation.",
           "- @渇 concerns thirst, @掲 displaying or publishing, and @喝 a shout or rebuke. Their left sides distinguish them from 褐.\n- @茶 has a brown-color use as well as tea; @衣 and @布 overlap the garment or cloth branch. Do not infer that every cloth is brown.\n- 褐色 also writes a separate dark-indigo word, かちいろ, with additional dictionary readings かついろ and かちんいろ. These are not brown-color readings to substitute freely; the word article explains the distinction.\n- Kanjipedia calls カチ an older on reading in that color word and additionally lists ぬのこ for coarse clothing. Neither is silently added to the frozen metadata. The modern thirteen strokes remain the writing target.", {}),
}
