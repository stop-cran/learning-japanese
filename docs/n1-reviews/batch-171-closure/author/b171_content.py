from urllib.parse import quote

JOYO = "https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/pdf/joyokanjihyo_20101130.pdf"


def W(s):
    return "https://www.weblio.jp/content/" + quote(s)


cards = [
    ("戒", "警戒", "けいかい", "1252310", "カイ", "guard against; admonish", "械成戦", "警慎禁律注守懲訓備衛護"),
    ("戯", "戯曲", "ぎきょく", "1225010", "ギ", "play; jest; drama", "虚戦成", "遊劇娯興楽演笑奏弾幕芸"),
    ("扉", "扉", "とびら", "1483380", "とびら", "door; title page", "非悲俳", "戸門窓関開閉隣"),
    ("扶", "扶養", "ふよう", "1496990", "フ", "help; support", "夫技失", "助援支養補佐救護丞賛"),
    ("抄", "抄本", "しょうほん", "1349540", "ショウ", "excerpt; extract", "手木水", "抜略写録要訳選粋抽択"),
    ("把", "把握", "はあく", "1470910", "ハ", "grasp; bundle", "色拝抗", "握持取束捕執抱括柄"),
    ("抑", "抑制", "よくせい", "1547290", "ヨク", "restrain; hold down", "仰迎柳", "圧押制止縛禁防節"),
    ("披", "披露", "ひろう", "1483490", "ヒ", "open; reveal", "被波彼", "示発表展開現告顕露呈宣掲爆剖"),
    ("抹", "抹茶", "まっちゃ", "1525220", "マツ", "rub out; powder", "手木土", "消削除擦塗粉殺末摩磨"),
    ("露", "暴露", "ばくろ", "1601280", "ロ", "dew; expose", "路霧雪", "顕裸呈浴披滴"),
]

EXTRA_MAP = {"露": [("披露", "ひろう", "1483490", "ロウ")]}
EXC = {}

# Gloss, type, tags, exclusions, senses, meaning, examples, formation, comparison, usage.
words = {
    "警戒": (
        "vigilance; being on guard", "kango", "noun, suru-verb, safety",
        ["用心", "注意", "警告", "警備", "予防", "油断", "気を付ける", "慎重"], "1",
        "警戒 is staying alert against possible danger or trouble. It is a noun and a する-verb. "
        "A person can 警戒する without a stated object; with を, the object is the person or thing regarded warily.",
        "大雨の予報が出ているので、川の近くの住民は警戒している。 "
        "(おおあめのよほうがでているので、かわのちかくのじゅうみんはけいかいしている。) "
        "— With heavy rain forecast, residents near the river are on alert.",
        "その猫は知らない人を警戒して、なかなか近づかない。 "
        "(そのねこはしらないひとをけいかいして、なかなかちかづかない。) "
        "— That cat is wary of strangers and is reluctant to approach them.",
        "@警 (けい) and @戒 (かい) both contribute caution or being on guard. Their related meanings reinforce one another. "
        "The reading is ケイ + カイ, with no change in sound.",
        "&注意 (ちゅうい) is attention or caution more generally, and can also mean a warning or reprimand. "
        "&警備 (けいび) is guarding or security work. 警戒 focuses on alertness against a possible threat; "
        "that alertness can be part of 警備.",
        "The cat example shows that 警戒 need not be an official warning or an organized security operation. "
        "It can be wariness toward a particular person. 警戒心 (けいかいしん) is a feeling of wariness.",
    ),
    "戯曲": (
        "play (drama); script", "kango", "noun, literature",
        ["演劇", "劇", "芝居", "ドラマ", "小説", "物語", "文学", "作品", "原稿", "劇場", "舞台", "悲劇", "作家"], "1",
        "戯曲 is a play as a written dramatic work: a script intended for theatrical performance, or literature in that form. "
        "A 戯曲 can be read as well as staged. The word does not mean the theatre building.",
        "この作家は、小説だけでなく戯曲も書いている。 "
        "(このさっかは、しょうせつだけでなくぎきょくもかいている。) "
        "— This writer writes plays as well as novels.",
        "学生たちは、有名な戯曲を自分たちで上演した。 "
        "(がくせいたちは、ゆうめいなぎきょくをじぶんたちでじょうえんした。) "
        "— The students staged a well-known play themselves.",
        f"@戯 (ぎ) contributes drama or theatrical play. @曲 (きょく) here has the sense of a script, "
        f"not its familiar musical-piece meaning: [Digital Daijisen, 曲]({W('曲')}) explicitly lists 戯曲 under that sense. "
        "Read ギ + キョク.",
        "&演劇 (えんげき) concerns theatre as a performed art and can also name a dramatic play. "
        "戯曲 directs attention to the dramatic work or text. This is a useful focus distinction, "
        "not a rule that 戯曲 cannot be performed.",
        "上演する (じょうえんする), in the second example, means to stage or perform a play. "
        "Writing a 戯曲 does not guarantee that it has been staged. This article teaches the Japanese "
        "play/script sense, not JMdict's separate Chinese-opera sense.",
    ),
    "扉": (
        "door; title page", "wago", "noun, home",
        ["ドア", "戸", "門", "玄関", "入口", "出入口", "ページ", "題名", "表紙", "戸棚", "窓"], "1–2",
        "扉 is a door or door panel. It also names a book's title page, where the title and other identifying "
        "information appear. The surrounding words tell you whether it is a physical door or part of a book.",
        "会議室の扉を静かに閉めた。 "
        "(かいぎしつのとびらをしずかにしめた。) — I quietly closed the meeting-room door.",
        "本の扉に、作者のサインがあった。 "
        "(ほんのとびらに、さくしゃのサインがあった。) — The author's signature was on the book's title page.",
        "The single character @扉 writes the whole native word とびら. This is a kun reading, "
        "not the on reading ヒ found in compounds. No kana ending is left outside the character.",
        "&戸 (と) and &ドア also name doors. 扉 can describe a door panel, including one of a pair of doors. "
        "In a book, distinguish 扉 from &表紙 (ひょうし), the cover: a title page is inside the book.",
        "本の扉 in the second example is not a door attached to a book. "
        "Learn that established title-page sense separately from the physical door sense. "
        "門扉 (もんぴ), meaning the doors of a gate, uses a sound-changed form of the on reading ヒ.",
    ),
    "扶養": (
        "supporting dependents", "kango", "noun, suru-verb, family",
        ["世話", "援助", "支える", "育てる", "面倒", "助ける", "育児", "生活"], "1",
        "扶養 is providing the support someone needs to live, especially a dependent family member. "
        "It is a noun and a transitive する-verb. In 人を扶養する, を marks the person being supported.",
        "彼は働きながら、年老いた母を扶養している。 "
        "(かれははたらきながら、としおいたははをふようしている。) "
        "— He works while supporting his elderly mother.",
        "彼には扶養家族が三人いる。 "
        "(かれにはふようかぞくがさんにんいる。) — He has three dependents.",
        "@扶 (ふ) contributes help or support; @養 (よう) contributes sustaining or providing for someone. "
        "The related meanings reinforce supporting a person's livelihood. Read フ + ヨウ.",
        "&援助 (えんじょ) is aid or assistance more broadly, including financial help. "
        "扶養 focuses on maintaining the life of a person who depends on that support, "
        "rather than any helpful act or donation.",
        "扶養家族 (ふようかぞく), in the second example, means one's dependents. "
        "扶養 is useful in family, employment and administrative contexts. "
        "The word alone does not establish whether someone meets a particular tax or insurance scheme's eligibility rules.",
    ),
    "抄本": (
        "excerpt; abridged copy", "kango", "noun, documents",
        ["写す", "複写", "コピー", "要旨", "あらすじ", "記録", "原稿", "要点"], "1",
        "抄本 is a copy or compilation of selected parts of a longer text. It can be an abridgment or a book of selections. "
        "The useful core is that material has been extracted rather than the whole original reproduced.",
        "市役所で戸籍抄本を一通取ってきた。 "
        "(しやくしょでこせきしょうほんをいっつうとってきた。) "
        "— I obtained a certified extract of the family register at city hall.",
        "これは長い物語の一部だけを書き写した抄本だ。 "
        "(これはながいものがたりのいちぶだけをかきうつしたしょうほんだ。) "
        "— This is an extract made by copying only part of a long story.",
        "@抄 (しょう) contributes selecting and copying out passages; @本 (ほん) names the text or copy. "
        "The first part describes what kind of text it is. Read ショウ + ホン; the long しょう matters.",
        "謄本 (とうほん) is a transcript or certified copy; in the familiar family-register pair, "
        "戸籍謄本 (こせきとうほん) is a copy of the full register, while 戸籍抄本 (こせきしょうほん) extracts part of it. "
        "要約 (ようやく), a summary, need not copy the original wording.",
        "Use 抄本 for an extracted or abridged text, not automatically for any short explanation. "
        "戸籍抄本 in the first example is a particular administrative document; check the requesting office's "
        "current requirements rather than assuming any excerpt will suffice.",
    ),
    "把握": (
        "grasp; understanding", "kango", "noun, suru-verb, thinking",
        ["理解", "分かる", "掴む", "握る", "心得る", "捕える", "押さえる", "握手"], "1",
        "把握 is a firm grasp of something, particularly understanding a situation, its details or its meaning. "
        "It can also concern a physical grip or control. 把握する takes the thing grasped or understood with を.",
        "まず、現場の状況を正確に把握する必要がある。 "
        "(まず、げんばのじょうきょうをせいかくにはあくするひつようがある。) "
        "— First, we need to get an accurate grasp of the situation on site.",
        "新しい部長は、部下一人一人の仕事をよく把握している。 "
        "(あたらしいぶちょうは、ぶかひとりひとりのしごとをよくはあくしている。) "
        "— The new department head has a good grasp of each subordinate's work.",
        "@把 (は) and @握 (あく) both contribute grasping or holding. The related meanings reinforce one another. "
        "Read ハ + アク as はあく: keep both adjacent あ-vowel beats.",
        "&理解 (りかい) is understanding or comprehension and overlaps with 把握. "
        "把握 readily describes getting a clear grasp of the facts or state of affairs; "
        "that does not make the words strict opposites or interchangeable in every phrase.",
        "The examples use the abstract grasp sense, not literal hand movements. "
        "把握している describes an existing understanding; 把握する can describe obtaining it. "
        "Neither form by itself guarantees that the understanding is correct.",
    ),
    "抑制": (
        "restraint; control", "kango", "noun, suru-verb, behavior",
        ["制限", "我慢", "こらえる", "防止", "調節", "管理", "支配", "ブレーキ", "限度", "押さえる"], "1",
        "抑制 is holding something back or keeping it under control. It can describe curbing growth or activity, "
        "or restraining an emotion or impulse. With 抑制する, を marks what is restrained.",
        "政府は物価の上昇を抑制するための対策を発表した。 "
        "(せいふはぶっかのじょうしょうをよくせいするためのたいさくをはっぴょうした。) "
        "— The government announced measures to curb rising prices.",
        "彼女は感情を抑制して、冷静に話し続けた。 "
        "(かのじょはかんじょうをよくせいして、れいせいにはなしつづけた。) "
        "— She restrained her emotions and continued speaking calmly.",
        "@抑 (よく) contributes holding back, and @制 (せい) regulating or controlling. "
        "These related ideas reinforce restraint. Read ヨク + セイ.",
        "&制限 (せいげん) sets or concerns a limit, such as a maximum number of people. "
        "抑制 emphasizes checking or restraining something's activity or expression. "
        "A limit can be a means of restraint, so the two concepts can overlap.",
        "抑制 does not necessarily mean eliminating something completely. "
        "In the first example, the aim is to curb a rise, not to stop all price changes. "
        "The sentence reports the aim of the measures, not proof that they succeeded.",
    ),
    "披露": (
        "presenting; showing; announcement", "kango", "noun, suru-verb, communication",
        ["発表", "公表", "紹介", "見せる", "示す", "演技", "演奏", "発揮", "宣伝", "現す", "表す", "暴露"], "1",
        "披露 is showing, presenting or making something known to others. It may involve a skill, performance, "
        "new object or announcement. 披露する takes what is shown with を.",
        "結婚式で、友人たちが歌を披露した。 "
        "(けっこんしきで、ゆうじんたちがうたをひろうした。) "
        "— At the wedding, friends performed a song.",
        "新しい製品は、来月の展示会で披露される予定だ。 "
        "(あたらしいせいひんは、らいげつのてんじかいでひろうされるよていだ。) "
        "— The new product is scheduled to be unveiled at next month's exhibition.",
        "@披 (ひ) contributes opening or revealing; @露 (ろう) contributes making something visible. "
        "The related meanings reinforce presenting something openly. Read ヒ + ロウ, not ひろ.",
        "&発表 (はっぴょう) overlaps in announcing or presenting something. "
        "&暴露 (ばくろ) focuses on exposing what was hidden, often a secret or wrongdoing. "
        "披露 is not inherently an accusation or an unwelcome disclosure.",
        "The wedding performance shows that 披露 need not be a spoken announcement. "
        "披露宴 (ひろうえん) is a reception, especially a wedding reception. "
        "Do not confuse 披露 with 疲労 (ひろう), fatigue: they have the same reading but different meanings.",
    ),
    "抹茶": (
        "matcha; powdered green tea", "kango", "noun, drinks",
        ["茶", "お茶", "紅茶", "粉", "緑", "喫茶店"], "1",
        "抹茶 is matcha: finely ground green tea, and the drink made from it. "
        "It is used in the tea ceremony and also as a flavoring in food.",
        "京都のお店で、抹茶と和菓子を楽しんだ。 "
        "(きょうとのおみせで、まっちゃとわがしをたのしんだ。) "
        "— At a shop in Kyoto, I enjoyed matcha and Japanese sweets.",
        "最近は、抹茶味のアイスやケーキも人気がある。 "
        "(さいきんは、まっちゃあじのアイスやケーキもにんきがある。) "
        "— Matcha-flavored ice cream and cakes are also popular these days.",
        f"@抹 contributes grinding into powder in this word; [Digital Daijisen, 抹]({W('抹')}) "
        "lists 抹茶 under that sense. @茶 means tea. The first part describes the form of the tea. "
        "マツ + チャ becomes まっちゃ, with a small っ before ちゃ; it is not read まつちゃ.",
        "&茶 (ちゃ) is tea more broadly. &紅茶 (こうちゃ) is black tea, a different category. "
        "These are related drinks, not opposites. The powder sense here does not turn 抹茶 "
        "into a general word for every powdered drink.",
        "抹茶味 (まっちゃあじ) means matcha flavor; in the second example it describes the ice cream and cakes, "
        "not a cup of tea served alongside them. Keep the written form 抹茶 and its sound change together.",
    ),
    "暴露": (
        "disclosure; exposure", "kango", "noun, suru-verb, information",
        ["発表", "公表", "現す", "表す", "発見", "秘密", "隠す", "披露"], "1",
        "暴露 is exposing or disclosing something that was hidden, often a secret or wrongdoing. "
        "With 暴露する, を can mark what someone reveals. The word also has physical exposure uses, "
        "so it is not limited to scandals.",
        "元社員が、会社の不正を週刊誌に暴露した。 "
        "(もとしゃいんが、かいしゃのふせいをしゅうかんしにばくろした。) "
        "— A former employee revealed the company's wrongdoing to a weekly magazine.",
        "その本には、有名な政治家の秘密が暴露されている。 "
        "(そのほんには、ゆうめいなせいじかのひみつがばくろされている。) "
        "— Secrets about a well-known politician are exposed in that book.",
        "@暴 (ばく) here contributes exposing or laying bare, not simply violence. "
        "@露 (ろ) also contributes revealing or exposing. These related meanings reinforce one another. "
        "Read バク + ロ; 暴 uses バク rather than ボウ in this compound.",
        "&披露 (ひろう) is showing or presenting something to others, including a performance. "
        "&発表 (はっぴょう) is announcing or presenting more broadly. "
        "暴露 emphasizes bringing something hidden into the open; this can be unwelcome to the person concerned.",
        "In the first example, に marks the magazine receiving the disclosure; "
        "in the second, 本には identifies where the disclosure appears. "
        "These examples do not establish that an allegation is true. Technical writing also uses "
        "暴露 and the spelling 曝露 for exposure; choose terminology appropriate to the field rather than "
        "assuming the spellings are freely interchangeable in every context.",
    ),
}

# Meaning, modern-shape mnemonic, notes, unselected metadata reading rows.
chars = {
    "戒": (
        "戒 concerns guarding against trouble and warning or admonishing someone. In &警戒 it reinforces vigilance. "
        "The character also appears in words about rules or precepts.",
        "Compare 戒 inside @械 and the 戈 shape shared with @戦. Imagine staying alert around a weapon. "
        "This is a way to remember the modern shape, not an account of its invention.",
        "- @械 means a machine or fetter; @成 means become; @戦 means battle. A shared shape or reading does not give them 戒's meaning.\n"
        "- @警 also concerns warning or being on guard. @守, @衛 and @護 concern guarding or protection; "
        "the English labels overlap, so they are not useful opposing answers to this card.\n"
        "- 戒める is shown in the reading table for recognition; this card's reading quiz practices カイ through 警戒.",
        {"いまし.める": ("戒める いましめる — warn against; admonish; 戒め いましめ — caution or admonition. "
                         "The kanji writes いまし, with める as okurigana in the verb; not selected for the reading quiz.",
                         "1200650 1609250")},
    ),
    "戯": (
        "戯 concerns play, jesting and drama. In &戯曲 it is theatrical play, not a rule that every use of 戯 "
        "describes a joke. &悪戯 is a separate whole-word reading.",
        "The left side resembles the upper/left structure in @虚; the right has 戈, also seen in @戦. "
        "Imagine a mock battle on stage. This is a mnemonic only.",
        "- @虚 means empty or false, @戦 battle, and @成 become. Keep the complete shapes apart.\n"
        "- @遊 concerns play, @劇 drama, and @演 performance. These meanings can overlap with 戯; "
        "a theatrical play need not be amusing.\n"
        "- &悪戯 いたずら is usually written in kana. Do not divide いたずら into individual readings for its two kanji. "
        "Only ギ is selected here; the other metadata readings remain visible for recognition.",
        {
            "ゲ": ("戯作 げさく — writing for amusement; also light literature of the late Edo period. "
                   "JMdict also lists ぎさく. ゲ is outside the standard-use reading list and is not selected here.", "1577840"),
            "たわむ.れる": ("戯れる たわむれる — play or frolic; 戯れ たわむれ — play or jest. "
                          "The verb's kanji writes たわむ; れる is okurigana. Not selected here.", "1224970 1224960"),
            "ざ.れる": ("戯れる ざれる — be playful or joke; a reading outside standard use. "
                       "JMdict's separate archaic refinement sense is restricted to this reading. Not selected here.", "1224970"),
            "じゃ.れる": ("戯れる じゃれる — frisk or play around, especially of a cat or dog; "
                         "usually written じゃれる in kana. The kanji writes じゃ and れる is okurigana. Not selected here.", "2859078"),
        },
    ),
    "扉": (
        "扉 means a door or door panel and, by an established separate use, a book's title page. "
        "The word &扉 とびら illustrates both meanings.",
        "See 戸 above @非. The indexing radical is 戶, the older radical form corresponding to 戸. "
        "Imagine a door with panels below it; this is not a historical derivation.",
        "- @非 means non- or wrong, @悲 sadness, and @俳 relates to haiku or an actor. All have similar interior strokes.\n"
        "- @戸 and @門 also concern doors or gateways. A book's 扉 is its title page, not its cover.\n"
        "- The quiz practices とびら. The on reading ヒ remains in the table, with both a plain ヒ example and a sound-changed one.",
        {"ヒ": ("開扉 かいひ — opening a door; 門扉 もんぴ — doors of a gate, with ヒ becoming ぴ. "
                "Not selected for this card's reading quiz.", "1202900 1536270")},
    ),
    "扶": (
        "扶 contributes helping or supporting someone. In &扶養 it concerns providing the support needed for a person's livelihood.",
        "See 扌, the left-side form of @手, beside @夫. Imagine a hand supporting someone. "
        "The picture is a modern mnemonic, not a claim about historical sound formation.",
        "- @夫 means husband, @技 skill, and @失 loss. 扶 has the hand radical on the left.\n"
        "- @助, @援 and @支 also express help or support; @養 concerns nourishing or raising. "
        "These overlapping meanings are not clean quiz opposites.\n"
        "- フ is selected. 扶ける is a recognized but rare spelling, not the default way to write たすける.",
        {"たす.ける": ("扶ける たすける — help or support; a rarely used spelling of &助ける. "
                       "This kun reading is outside standard use and is not selected here.", "1344410")},
    ),
    "抄": (
        "抄 concerns copying out selected passages or making an extract. &抄本 is a text made from such selections. "
        "Other uses include copying and papermaking; no single English gloss fits every compound.",
        "See 扌, the left-side form of @手, beside @少. Imagine selecting a small amount by hand. "
        "This is a memory aid, not etymology.",
        "- @少 means few or a little, @妙 strange or exquisite, and @秒 a second of time. Notice their different left sides.\n"
        "- Compare @手, hand, @木, tree or wood, and @水, water: 抄 has a left-hand component and a separate 少 on the right, not one of these single shapes.\n"
        "- @抜 and @抽 can also mean extract; @写 concerns copying and @略 abbreviation. "
        "抄本 is not just any short summary.\n"
        "- ショウ is the only frozen metadata reading on this card, and is practiced through 抄本.",
        {},
    ),
    "把": (
        "把 concerns grasping or holding, as in &把握. It also writes a counter for bundles. "
        "Learn the counting use with its pronunciation rather than reading every 把 as ハ.",
        "See 扌, the left-side form of @手, beside the lower shape of @色. "
        "Imagine a hand closing around a bundle. This is a modern mnemonic.",
        "- @色 means color, @拝 bowing in respect, and @抗 opposing or resisting. The right-hand shapes differ.\n"
        "- @握 also means grasp; @束 means bundle, and @持 concerns holding. These overlap with parts of 把's meaning.\n"
        "- ハ is selected through 把握. The bundle counter わ can change to ば or ぱ after a numeral; "
        "the [standard-use table](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/pdf/joyokanjihyo_20101130.pdf#page=124) "
        "notes 一把 ワ, 三把 バ and 十把 パ. ワ is kept in the source metadata's on-reading field, not reclassified here.",
        {"ワ": ("一把 いちわ — one bundle; 把 わ — counter for bundles, with forms ば and ぱ in counting. "
                "Not selected for this card's reading quiz.", "1165640 1607320")},
    ),
    "抑": (
        "抑 concerns holding down, holding back or restraining. &抑制 uses it for curbing activity or controlling an emotion.",
        "See 扌, the left-side form of @手, and compare the right-hand strokes with @仰 and @迎. "
        "Imagine a hand holding something back; this is a memory aid only.",
        "- @仰 means looking up or revering, @迎 welcoming, and @柳 willow. Check the entire character, not just its right side.\n"
        "- @押 writes おさえる too, but the normal spelling 抑える is useful for restraining emotions or keeping things within limits. "
        "The shared pronunciation does not make every use interchangeable.\n"
        "- ヨク is selected; the kun reading is retained with actual words in the reading table.",
        {"おさ.える": ("抑える おさえる — restrain or keep within limits; 抑え おさえ — control or restraint. "
                       "In the verb the kanji writes おさ and える is okurigana. Not selected here.", "2836285 1613650")},
    ),
    "披": (
        "披 concerns opening something or revealing it to view. In &披露 it contributes showing or presenting something to others.",
        "See 扌, the left-side form of @手, beside @皮. Imagine a hand opening a covering. "
        "This is a modern-shape mnemonic, not the character's historical explanation.",
        "- @被 concerns covering or incurring, @波 a wave, and @彼 he or that person. Their left sides distinguish them from 披.\n"
        "- @開 concerns opening and @示 indicating; @露 and @顕 can concern revealing. "
        "The overlap is useful for understanding compounds, not for making them opposing quiz answers.\n"
        "- ヒ is practiced through 披露. 披 by itself is not a general everyday verb for opening a door.",
        {},
    ),
    "抹": (
        "抹 has uses concerning smearing, rubbing out and grinding into powder. &抹茶 uses the powder sense, "
        "not the meaning of erasing something.",
        "See 扌, the left-side form of @手, beside @末. Imagine a hand rubbing something into fine powder. "
        "This is a mnemonic rather than a historical explanation.",
        "- @未 means not yet, @技 skill, and @材 timber or material. Compare their complete shapes with 扌 beside 末. "
        "In 末, the upper horizontal is longer; do not replace it with 未.\n"
        "- @手 is a hand, @木 a tree or wood, and @土 earth or soil. 抹 is not one of these simple shapes: it has 扌 on the left and 末 on the right.\n"
        "- @消 and @除 concern erasing or removing, and @粉 powder. 抹's meaning depends on its word.\n"
        "- The selected マツ is realized as まっ in 抹茶 まっちゃ. The small っ marks the consonant hold before ちゃ.",
        {},
    ),
    "露": (
        "露 means dew and also exposing or making something visible. &暴露 illustrates ロ in disclosure, "
        "and &披露 illustrates ロウ in presenting something to others.",
        "See @雨 above @路. Imagine drops visible along a path. This associates modern shapes and meaning; "
        "it is not a claim about the character's historical construction.",
        "- @路 means a path, @霧 fog, and @雪 snow. Keep dew distinct from fog and snow, even though all relate to water.\n"
        "- @裸 concerns nakedness and @顕 revealing or being evident. The exposure meaning of 露 can overlap with these.\n"
        "- ロ and ロウ are both selected with different linked words. つゆ remains visible in the reading table for recognition; "
        "it is not the reading used in 暴露 or 披露.",
        {"つゆ": ("露 つゆ — dew; 夜露 よつゆ — night dew. JMdict also records やろ for 夜露. "
                  "The native reading つゆ is not selected for this card's quiz.", "1560070 1537230")},
    ),
}
