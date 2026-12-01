from urllib.parse import quote


def W(text):
    return "https://www.weblio.jp/content/" + quote(text)


BASE = "8c66620eba69b477771927fc1e767409a4526a8e"
MEMBERS = list("拐拒拓拘拙拠拳拷挑据")

# Reading, entry, selected senses, title, type, tags, direct exclusions, body.
words = {
    "誘拐": (
        "ゆうかい", "1541930", [1], "kidnapping; abduction", "kango", "noun, suru-verb, news",
        [],
        """## Meaning

誘拐 means kidnapping or abduction. It is a noun and a する-verb. 人を誘拐する describes abducting someone; 人が誘拐される describes someone being abducted.

- 新聞で誘拐事件の記事を読んだ。 (しんぶんでゆうかいじけんのきじをよんだ。) — I read a newspaper article about a kidnapping case.
- 誘拐された子どもは、無事に保護された。 (ゆうかいされたこどもは、ぶじにほごされた。) — The kidnapped child was taken into protective care unharmed.

## How the kanji combine

@誘 (ゆう) contributes luring or enticing, and @拐 (かい) contributes taking someone away by deception. The first element describes a means of bringing about the taking-away expressed by the second. Read ユウ + カイ, with a long vowel in ゆう.

## Synonyms and antonyms

@誘 also appears in &誘う (さそう), which can mean invite or tempt. An ordinary invitation is not 誘拐. The complete compound names an abduction, not merely persuading someone to come along.

## Distinctive meaning

The second example uses the passive 誘拐された: the child is the person taken away, not the person committing the act. This article teaches the ordinary news word; it does not define the legal boundaries between different abduction offences.
""",
    ),
    "拒否": (
        "きょひ", "1232410", [1], "refusal; rejection", "kango", "noun, suru-verb, communication",
        ["拒む", "断る", "否定"],
        """## Meaning

拒否 is refusing or rejecting a request, proposal, demand, or other thing presented for acceptance. It is a noun and a transitive する-verb: the rejected thing takes を.

- 会社はその要求を拒否した。 (かいしゃはそのようきゅうをきょひした。) — The company rejected that demand.
- 彼は質問への回答を拒否した。 (かれはしつもんへのかいとうをきょひした。) — He refused to answer the question.

## How the kanji combine

@拒 (きょ) contributes refusal, and @否 (ひ) contributes a negative answer or denial. Their related meanings reinforce the idea of not accepting something. Read キョ + ヒ; きょ is one contracted sound, not きよ.

## Synonyms and antonyms

&拒む (こばむ) is a native verb for refusing or blocking. &断る (ことわる) also means to turn something down, but has a separate prior-notice or permission-seeking use that 拒否 does not inherit. &否定 (ひてい) concerns denying or negating a claim; rejecting a request does not necessarily mean claiming that it is false.

## Distinctive meaning

回答を拒否する concerns withholding an answer. It is not the same as answering a question with "no." 拒否 describes the refusal; it does not by itself tell us whether the speaker used polite wording.
""",
    ),
    "拒む": (
        "こばむ", "1232360", [1, 2], "refuse; block", "wago", "godan-verb, transitive, communication",
        ["拒否", "断る", "防ぐ", "妨げる", "否定"],
        """## Meaning

拒む means to refuse or firmly reject something. It can also mean to block something from entering or going forward. It is a godan verb: 拒みます (こばみます), 拒まない (こばまない), 拒んで (こばんで).

- 彼女はその申し出を拒んだ。 (かのじょはそのもうしでをこばんだ。) — She rejected that offer.
- 門の前の柵が、人の侵入を拒んでいる。 (もんのまえのさくが、ひとのしんにゅうをこばんでいる。) — The fence in front of the gate blocks people from entering.

## How the kanji combine

@拒 writes こば in the native verb こばむ; む is the written ending, or okurigana. This is not a compound made from the on reading キョ. The ending changes to んだ in 拒んだ, "refused."

## Synonyms and antonyms

&拒否 (きょひ)する also expresses refusal. &断る (ことわる) overlaps in turning down an offer, while 拒む can additionally describe an obstacle blocking entry, as in the fence example.

## Distinctive meaning

Both examples use を, but for different things: 申し出 is the rejected offer; 侵入 is the entry being prevented. The second sentence does not imply that the fence consciously decides to refuse someone.
""",
    ),
    "開拓": (
        "かいたく", "1202830", [1, 2], "developing land; opening new fields", "kango", "noun, suru-verb, development",
        ["開墾", "耕す", "発展", "展開", "発達"],
        """## Meaning

開拓 means opening up or developing previously unused land. It also describes pioneering a new field or opening a new market. It is a noun and a transitive する-verb; the land or field being opened up takes を.

- 人々は荒れ地を開拓し、畑にした。 (ひとびとはあれちをかいたくし、はたけにした。) — People developed the uncultivated land and made it into fields.
- この会社は海外市場を開拓している。 (このかいしゃはかいがいしじょうをかいたくしている。) — This company is opening up overseas markets.

## How the kanji combine

@開 (かい) and @拓 (たく) both contribute opening something up. Their related meanings reinforce one another; the land-clearing sense extends to entering new areas of activity. Read カイ + タク.

## Synonyms and antonyms

&開墾 (かいこん) focuses on bringing land into cultivation. 開拓 also works with a market or field of activity, as the second example shows. &耕す (たがやす) means to till soil; tilling an established field does not necessarily open up new land.

## Distinctive meaning

The "market" in 海外市場 is an area of business, not a physical field being dug up. 開拓 highlights opening up an area that was not previously developed or reached; it is not the ordinary verb for opening a door.
""",
    ),
    "拘束": (
        "こうそく", "1279000", [1], "restraint; restriction of freedom", "kango", "noun, suru-verb, society",
        ["制限", "抑制", "支配", "把握", "ブレーキ"],
        """## Meaning

拘束 means restraining someone or limiting freedom of action. It can describe physical detention, but also restrictions imposed by rules or obligations. It is a noun and a する-verb.

- 警察は容疑者の身柄を拘束した。 (けいさつはようぎしゃのみがらをこうそくした。) — The police took the suspect into custody.
- 厳しい規則に拘束され、自由に行動できない。 (きびしいきそくにこうそくされ、じゆうにこうどうできない。) — Bound by strict rules, I cannot act freely.

## How the kanji combine

@拘 (こう) contributes holding or detaining, and @束 (そく) contributes binding. The related actions reinforce the idea of restricting freedom. The first vowel is long: コウ + ソク gives こうそく.

## Synonyms and antonyms

&制限 (せいげん) means restriction or limitation more broadly, including limits on quantity. &抑制 (よくせい) means holding something in check. 拘束 focuses on a person or activity being bound or not free to move or act.

## Distinctive meaning

拘束される is the passive, "be restrained or bound." The rules example is not a physical arrest. Conversely, describing a suspect's 身柄 (みがら), their person in a custody context, makes the detention sense clear without establishing that the suspect is guilty.
""",
    ),
    "稚拙": (
        "ちせつ", "1421790", [1], "immature; unskillful", "kango", "noun, na-adjective, ability",
        ["幼稚", "幼い", "下手", "苦手"],
        """## Meaning

稚拙 describes work, ideas, or expression that are immature or poorly developed. It is a na-adjective: 稚拙な before a noun, 稚拙だ as a predicate, and 稚拙さ for the quality of being immature or unskillful.

- 昔書いた文章を読むと、表現が稚拙だと感じる。 (むかしかいたぶんしょうをよむと、ひょうげんがちせつだとかんじる。) — When I read what I wrote long ago, I feel that the expression is immature.
- その計画は稚拙で、問題点が多い。 (そのけいかくはちせつで、もんだいてんがおおい。) — That plan is poorly developed and has many problems.

## How the kanji combine

@稚 (ち) contributes immaturity or childishness; @拙 (せつ) contributes lack of skill. Together they describe an immature, unpolished level of execution or thinking. Read チ + セツ without a small っ.

## Synonyms and antonyms

&幼稚 (ようち) overlaps in childishness or immaturity. &下手 (へた) more directly says that someone is bad at a skill. 稚拙 combines the ideas of insufficient maturity and inadequate execution; these are overlapping descriptions, not rigidly separate categories.

## Distinctive meaning

稚拙 is an evaluation of quality, not a neutral statement that something belongs to a child. Applied to another person's work, it can sound strongly critical. The first example applies that criticism to the speaker's own earlier writing.
""",
    ),
    "根拠": (
        "こんきょ", "1290120", [1], "grounds; basis for a claim", "kango", "noun, reasoning",
        ["証拠", "証明", "理由", "基", "基礎", "基準", "地盤", "根"],
        """## Meaning

根拠 is the grounds or basis on which a claim, judgment, or decision rests. Facts, documents, or reasoning can provide that support.

- その判断の根拠を説明してください。 (そのはんだんのこんきょをせつめいしてください。) — Please explain the basis for that judgment.
- この主張には十分な根拠がない。 (このしゅちょうにはじゅうぶんなこんきょがない。) — There are not sufficient grounds for this claim.

## How the kanji combine

@根 (こん) contributes a root or underlying basis; @拠 (きょ) contributes a basis to rely on. Their related meanings reinforce the notion of support. Read コン + キョ: the ending is きょ, not きよ.

## Synonyms and antonyms

&証拠 (しょうこ) is evidence or proof offered to establish a fact. Such evidence can be a 根拠 for a conclusion. &理由 (りゆう) is a reason more generally, including someone's reason for an action; 根拠 directs attention to what supports a judgment or claim.

## Distinctive meaning

This article focuses on support for a claim, not the dictionary's separate base-of-operations or go-game senses. Calling something a 根拠 does not guarantee that it is strong or sufficient: the second example explicitly says that adequate support is lacking.
""",
    ),
    "証拠": (
        "しょうこ", "1351600", [1], "evidence; proof", "kango", "noun, reasoning",
        ["根拠", "証明", "印", "確認"],
        """## Meaning

証拠 is evidence or proof used to establish a fact. It can be a document, an object, testimony, or other information; it is not limited to something you can hold.

- 警察は事件の証拠を集めている。 (けいさつはじけんのしょうこをあつめている。) — The police are gathering evidence in the case.
- このメールは、約束があった証拠になる。 (このメールは、やくそくがあったしょうこになる。) — This email serves as evidence that there was an agreement.

## How the kanji combine

@証 (しょう) contributes evidence or attestation, and @拠 (こ) contributes a basis to rely on. Their meanings reinforce one another. Read ショウ + コ: 拠 uses コ here, not the キョ of &根拠 (こんきょ).

## Synonyms and antonyms

&証明 (しょうめい) concerns proof or the act of establishing something; 証明する means to prove or verify. 根拠 names the grounds for a conclusion, and 証拠 can supply those grounds. The words overlap, but are not interchangeable in every construction.

## Distinctive meaning

証拠 is a noun, not the する-verb for proving something. Use 証拠を示す (しょうこをしめす), "show evidence," or 証明する, "prove." Evidence still needs to be evaluated; the word itself does not guarantee that a claim has been conclusively proved.
""",
    ),
    "拳": (
        "こぶし", "1257740", [1], "fist", "wago", "noun, body",
        ["拳骨", "手"],
        """## Meaning

拳 is a fist: a hand with the fingers curled inward. This article teaches the native noun こぶし.

- 彼女は喜んで拳を突き上げた。 (かのじょはよろこんでこぶしをつきあげた。) — She thrust her fist upward in delight.
- その石は拳ほどの大きさだった。 (そのいしはこぶしほどのおおきさだった。) — That stone was about the size of a fist.

## How the kanji combine

The single character @拳 writes the entire native word こぶし. No part of the reading is left outside the character as kana. Its on readings appear in other words, including &拳銃 (けんじゅう) and &拳骨 (げんこつ).

## Synonyms and antonyms

拳骨 (げんこつ), also written げんこつ or ゲンコツ, also means a clenched fist or the knuckles. 手のひら (てのひら) is the palm of the hand, not another name for a closed fist.

## Distinctive meaning

A raised fist can express celebration, as in the first example; the word does not automatically describe hitting someone. こぶし is not a pronunciation to substitute for ケン in 拳銃. The separate dictionary word 拳 (けん), for a hand game, is not the reading taught by this card.
""",
    ),
    "拳骨": (
        "げんこつ", "1257750", [1], "clenched fist; knuckles", "kango", "noun, body",
        ["拳", "手", "骨"],
        """## Meaning

拳骨 means a clenched fist or its knuckles. JMdict marks this sense as usually written in kana, so recognize げんこつ and ゲンコツ as well as 拳骨.

- そのパンは拳骨ほどの大きさだった。 (そのパンはげんこつほどのおおきさだった。) — That bread roll was about the size of a clenched fist.
- 彼は拳骨で机を軽くたたいた。 (かれはげんこつでつくえをかるくたたいた。) — He tapped the desk lightly with his knuckles.

## How the kanji combine

@拳 (げん) contributes fist, and @骨 (こつ) contributes bone. The first character qualifies the bony hand part named by the second; the established word names the fist or knuckles, not just an isolated bone. Read ゲン + コツ. ゲン is a recorded on reading of 拳, not a rule that every ケン becomes ゲン.

## Synonyms and antonyms

&拳 (こぶし) also means fist. There is substantial overlap; these are not two anatomically separate kinds of fist. &骨 (ほね) is bone more generally and does not by itself mean knuckles.

## Distinctive meaning

In the desk example, 拳骨で marks the part used to tap, while 机を marks the desk being tapped. This article teaches the fist/knuckle sense; the separate cooking use of げんこつ for certain pork bones is not its focus.
""",
    ),
    "拳銃": (
        "けんじゅう", "1257760", [1], "handgun; pistol", "kango", "noun, objects, news",
        ["ピストル", "銃", "鉄砲"],
        """## Meaning

拳銃 means a handgun or pistol. It is a noun, not a general term for every firearm.

- 博物館には古い拳銃が展示されている。 (はくぶつかんにはふるいけんじゅうがてんじされている。) — An old handgun is on display at the museum.
- この記事では、拳銃と小銃を区別している。 (このきじでは、けんじゅうとしょうじゅうをくべつしている。) — This article distinguishes handguns from rifles.

## How the kanji combine

@拳 (けん) contributes fist or hand, qualifying @銃 (じゅう), a gun. The resulting word names the smaller handgun category. Read ケン + ジュウ; じゅう has a long vowel.

## Synonyms and antonyms

&ピストル is the corresponding loanword. &銃 (じゅう) and &鉄砲 (てっぽう) can refer to firearms more generally. 小銃 (しょうじゅう) means rifle; it is not another pronunciation or spelling of 拳銃.

## Distinctive meaning

The name identifies a kind of object. It does not establish who owns it, whether possession is lawful, or how it was used. The examples concern a museum display and terminology, not instructions for operating a weapon.
""",
    ),
    "拷問": (
        "ごうもん", "1285440", [1], "torture", "kango", "noun, suru-verb, society",
        ["苦痛"],
        """## Meaning

拷問 means torture. It is a noun and a する-verb. 拷問を受ける describes being subjected to torture.

- この報告書は拷問の禁止を求めている。 (このほうこくしょはごうもんのきんしをもとめている。) — This report calls for a ban on torture.
- 被害者は、拷問を受けた経験について語った。 (ひがいしゃは、ごうもんをうけたけいけんについてかたった。) — The victim spoke about their experience of being tortured.

## How the kanji combine

@拷 (ごう) contributes beating or inflicting torment, and @問 (もん) contributes questioning. The combination connects mistreatment with questioning; the established word is torture, not ordinary asking. Read ゴウ + モン with a long vowel in ごう.

## Synonyms and antonyms

&苦痛 (くつう) means pain or suffering. It describes an experience, while 拷問 names mistreatment that inflicts severe suffering. A person can experience 苦痛 for many reasons that are not torture.

## Distinctive meaning

In 拷問を受けた, the subject is the person subjected to torture, not its perpetrator. This article uses the literal human-rights and reporting sense, rather than a casual exaggeration for something unpleasant.
""",
    ),
    "挑戦": (
        "ちょうせん", "1428240", [1], "challenge; attempt", "kango", "noun, suru-verb, effort",
        ["挑む", "企てる", "試す", "試験"],
        """## Meaning

挑戦 is taking on a challenge or attempting something demanding. It can concern an opponent, a record, a task, or a new activity. It is a noun and a する-verb; the target of the challenge commonly takes に.

- 来年、初めてマラソンに挑戦する。 (らいねん、はじめてマラソンにちょうせんする。) — Next year I will attempt a marathon for the first time.
- 彼女は世界記録に挑戦した。 (かのじょはせかいきろくにちょうせんした。) — She attempted to break the world record.

## How the kanji combine

@挑 (ちょう) contributes challenging or initiating a contest; @戦 (せん) contributes battle or competition. Their combination makes the contest idea easy to recognize, but the complete word also covers non-combative challenges. Read チョウ + セン with a long vowel in ちょう.

## Synonyms and antonyms

&挑む (いどむ) is a native verb with a closely related challenge or tackle meaning. &試す (ためす) means to try or test something; a simple test need not be presented as a demanding challenge.

## Distinctive meaning

挑戦した says that someone took on the challenge, not that they succeeded. Neither example by itself tells us whether the marathon was completed or the record was broken. Learn 記録に挑戦する as a whole pattern, rather than translating English "challenge" word for word.
""",
    ),
    "挑む": (
        "いどむ", "1428230", [1, 2], "challenge; tackle", "wago", "godan-verb, effort",
        ["挑戦", "企てる", "試す", "試験"],
        """## Meaning

挑む means to challenge an opponent or tackle a difficult target. It is a godan verb: 挑みます (いどみます), 挑まない (いどまない), 挑んだ (いどんだ).

- 若い選手が王者に挑んだ。 (わかいせんしゅがおうじゃにいどんだ。) — A young competitor challenged the champion.
- 研究者たちは難問に挑んでいる。 (けんきゅうしゃたちはなんもんにいどんでいる。) — The researchers are tackling a difficult problem.

## How the kanji combine

@挑 writes いど; む is the written ending, or okurigana. The whole native verb is いどむ. In &挑戦 (ちょうせん), the same character instead uses its on reading チョウ.

## Synonyms and antonyms

挑戦する also describes taking on a challenge. &試す (ためす) is trying or testing something more generally. 挑む presents its target as something to confront or tackle; it need not involve hostility toward a person.

## Distinctive meaning

In these two examples, に marks the opponent or difficult target. A different construction is 戦いを挑む (たたかいをいどむ), "challenge someone to a fight," where を marks the fight being initiated. Do not treat either particle as an exception-free rule for every use of 挑む.
""",
    ),
    "据える": (
        "すえる", "1373480", [1, 2], "set in position; install", "wago", "ichidan-verb, transitive, placement",
        ["置く", "座る", "入れる"],
        """## Meaning

据える means to set something firmly or deliberately in position. It can also mean to install someone in a position. It is an ichidan verb: 据えます (すえます), 据えない (すえない), 据えた (すえた).

- 庭に大きな石を据えた。 (にわにおおきないしをすえた。) — We set a large stone in position in the garden.
- 会社は経験豊かな人を部長に据えた。 (かいしゃはけいけんゆたかなひとをぶちょうにすえた。) — The company installed an experienced person as department head.

## How the kanji combine

@据 writes す in the native verb すえる; える is written in kana. It is not pronounced with the on reading キョ here. The meaning concerns placement or settling into position.

## Synonyms and antonyms

&置く (おく) means put or place more generally. 据える emphasizes setting something into a position rather than simply leaving it somewhere. 据わる (すわる) is intransitive: 首が据わる (くびがすわる) means that a baby's head becomes steady. It is not the ordinary sitting-down verb &座る (すわる).

## Distinctive meaning

In the garden example, 石を is the thing placed and 庭に is its location. In the company example, 人を is the person installed and 部長に is the role. The shared placement idea can therefore concern an object or an appointment, not just furniture.
""",
    ),
}

# Title, proposed distractors, meaning exclusions, curated examples, meaning,
# explicitly modern mnemonic, notes, unselected source readings.
cards = {
    "拐": (
        "kidnap; take away by deception", "招拝把", "誘盗奪偽",
        {"カイ": ["誘拐"]},
        "拐 concerns taking someone or something away by deception. In &誘拐 (ゆうかい), it contributes the abduction part of kidnapping. This is more specific than an ordinary invitation.",
        "The hand key 手 appears as 扌 on the left. On the right, notice a 口-like box above a bent, hooked lower part. Imagine a hand drawing something out of sight around a corner.",
        "Do not confuse &誘拐 with &誘う (さそう), an invitation or enticement. The complete compound names an abduction. Kanjipedia also lists the outside-table kun readings かたる and かどわかす; these are not readings selected for this quiz.",
        {},
    ),
    "拒": (
        "refuse; repel", "把抄抹", "断却否防抗止",
        {"キョ": ["拒否"], "こば.む": ["拒む"]},
        "拒 expresses refusing, rejecting, or keeping something out. &拒否 (きょひ) is refusal or rejection; &拒む (こばむ) can describe both refusing an offer and blocking entry.",
        "手 appears as 扌 on the left, beside the angular shape 巨 on the right. Picture a hand barring a firmly closed, box-like opening.",
        "The right side resembles @巨, but shared shapes are not a guarantee of shared meaning. In 拒む, the written む changes in forms such as 拒んだ (こばんだ), 'refused.' The frozen source also lists ゴ; preserving it does not make it the pronunciation of 拒否.",
        {"ゴ": ("KANJIDIC2 records ゴ. No supporting modern word is verified for it in this batch; retained as source-only and not selected for questions.", [])},
    ),
    "拓": (
        "clear land; open up", "招拍折", "開墾耕広展",
        {"タク": ["開拓"]},
        "拓 concerns opening up or clearing land, as in &開拓 (かいたく). That word also extends to opening up a new market or field of activity.",
        "Find 扌, the side form of 手, beside @石, 'stone.' Imagine hands moving stones aside to open a patch of ground.",
        "拓く (ひらく) is a dictionary spelling for clearing land or opening a way. It is not a replacement for every use of 開く (ひらく), which can also describe opening a door or unfolding something. Digital Daijisen also gives 拓 a separate rubbing/impression sense, illustrated by 拓本 (たくほん), a rubbing taken from an inscription.",
        {"ひら.く": ("拓く ひらく — open a way; clear land (JMdict 2073120). A verified dictionary form, but not a selected quiz example here.", ["2073120"])},
    ),
    "拘": (
        "detain; constrain", "拍把拝", "捕縛囚逮抑制止留束",
        {"コウ": ["拘束"]},
        "拘 concerns holding someone or something back, detaining, or being tied to something. &拘束 (こうそく) can mean physical detention or being bound by a restriction.",
        "The hand key is 扌 on the left. On the right, a hooked enclosure wraps around a 口-like square. Picture a hand keeping a small object inside that enclosure.",
        "The spelling 拘る can also be read こだわる, 'be particular about; insist on,' a word usually written in kana. Do not substitute that reading for コウ in 拘束. For the involvement meaning of かかわる, learn &関わる. That dictionary family also lists 拘る: its fourth sense, 'adhere to; be particular about,' specifically requires this spelling, but that does not restrict 拘る to only the fourth sense.",
        {"かか.わる": ("拘る かかわる — adhere to; be particular about (JMdict 1589880, sense 4). 拘わる is a search-only spelling in that entry. This source reading is explained for recognition, not selected for the quiz.", ["1589880", "1004480"])},
    ),
    "拙": (
        "unskillful; clumsy", "拝抄把", "劣稚幼鈍愚悪",
        {"セツ": ["稚拙"]},
        "拙 concerns lack of skill or poor execution. &稚拙 (ちせつ) adds the idea of immaturity. 拙 can also occur in expressions that modestly refer to the speaker or the speaker's own work.",
        "手 appears as 扌 beside @出. Imagine an inexperienced hand trying to get something out of two stacked compartments.",
        "拙い (つたない) is an i-adjective; 稚拙 is a na-adjective, as in 稚拙な文章 (ちせつなぶんしょう), 'immature writing.' Do not transfer the adjective ending from one word to the other. Kanjipedia additionally records まずい outside the standard-use table.",
        {"つたな.い": ("拙い つたない — unskillful; poor in quality. JMdict 1385260 marks these senses usually written in kana: つたない. Not selected for questions here; that does not make the word invalid or necessarily rare.", ["1385260"])},
    ),
    "拠": (
        "basis; foothold", "投扱抜", "基根由因証依本",
        {"キョ": ["根拠"], "コ": ["証拠"]},
        "拠 concerns a basis to rely on or a position to operate from. &根拠 (こんきょ) supplies grounds for a claim; &証拠 (しょうこ) is evidence or proof.",
        "The left side is 扌, the side form of 手. In the right-hand 処-like part, picture a hand finding a stable place to rest.",
        "Learn キョ in 根拠 and コ in 証拠 as parts of those words, not freely interchangeable pronunciations. 拠る (よる) is recorded in dictionaries, but the corresponding word is usually written よる; the kanji spelling alone is not a universal guide to which sense is intended.",
        {"よ.る": ("拠る よる — be based at a place (JMdict 1168660, sense 4). The entry marks 拠る a rarely used kanji form and the word usually kana. Not selected for questions here.", ["1168660"])},
    ),
    "拳": (
        "fist", "挙奉奏", "手",
        {"ケン": ["拳銃"], "ゲン": ["拳骨"], "こぶし": ["拳"]},
        "拳 is a fist, a hand with its fingers curled inward. The native noun &拳 is こぶし. Compounds include &拳銃 (けんじゅう), handgun, and &拳骨 (げんこつ), clenched fist or knuckles.",
        "Find the full 手 shape at the bottom, rather than a narrow 扌 at the left. Imagine the spreading upper strokes folding down over that hand to form a fist.",
        "All three recorded readings have linked examples here. ゲン in 拳骨 is outside the standard-use table but is verified in that word; it is not a general sound-change rule. &拳骨 is usually written げんこつ or ゲンコツ. Compare @挙, @奉 and @奏 by their entire upper and lower shapes.",
        {},
    ),
    "拷": (
        "torture; beat", "指拾持", "打撃",
        {"ゴウ": ["拷問"]},
        "拷 concerns beating or inflicting torment. &拷問 (ごうもん) means torture; the whole word must not be reduced to ordinary questioning.",
        "The hand key 手 appears as 扌 beside the 考 shape. Remember the left-hand strokes to distinguish it from @考 on its own; this visual reminder does not explain the character's history.",
        "The reading in 拷問 is ゴウ, with a long vowel. Kanjipedia also records コウ and うつ outside the standard-use table; they are recognition evidence, not readings selected for this quiz. @考 is therefore useful for comparing shape, not as a source of a supposedly impossible コウ reading.",
        {},
    ),
    "挑": (
        "challenge; provoke", "把抹拝", "争戦競攻誘試促",
        {"チョウ": ["挑戦"], "いど.む": ["挑む"]},
        "挑 concerns challenging or initiating action toward an opponent or a difficult target. &挑戦 (ちょうせん) is taking on a challenge, and &挑む (いどむ) is to challenge or tackle.",
        "手 appears as 扌 beside @兆. Picture a hand reaching toward the two spreading sides of the right-hand shape, ready to take on a difficult task.",
        "The target commonly takes に: 難問に挑む (なんもんにいどむ), 'tackle a difficult problem.' 挑んだ (いどんだ) is the past form, not いどむだ. The same 兆 shape occurs in @桃 and @逃, but that shared appearance does not give the words the same meaning.",
        {},
    ),
    "据": (
        "set in place; install", "拝抄持", "置設座居",
        {"す.える": ["据える"]},
        "据 concerns setting something in place or becoming firmly settled. &据える (すえる) places something or installs someone in a position; 据わる (すわる) describes something becoming stable or fixed.",
        "Find 扌, the side form of 手, next to @居. Imagine a hand placing something firmly inside the shelter-like right-hand shape.",
        "据える is transitive, as in 石を据える (いしをすえる), 'set a stone in position.' 据わる is intransitive: 首が据わる (くびがすわる) describes a baby's head becoming steady. Distinguish this from &座る (すわる), sitting down. The excluded readings remain in the source metadata; they are not being declared incorrect.",
        {
            "キョ": ("拮据 きっきょ — work hard; toil (JMdict 1869190 and Digital Daijisen). JMdict marks this sense archaic. Not a selected support word here; キョ is not selected for questions.", ["1869190"]),
            "す.わる": ("据わる すわる — become steady or fixed (JMdict 2868912); for example, 首が据わる くびがすわる (2743450), a baby's head becomes steady. Explained here, not selected for questions.", ["2868912", "2743450"]),
        },
    ),
}

WEBLIO_WORDS = {"稚拙", "拒む", "拘束", "拳", "拳骨", "挑む", "据える"}
ADDITIONAL_IDS = {
    "拳": ["2255310", "1580300"],
    "拳銃": ["1348260"],
    "据える": ["2868912", "2743450"],
}
