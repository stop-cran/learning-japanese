"""Off-runtime B188 definitions; independent review and delivery remain pending."""
BASE = "a26b5a1ca664a251ac3af8e13f4674388526ef18"
MEMBERS = list("肺胆胎胞胴脅脚腸膜舗")
WEBLIO_WORDS = set()
ADDITIONAL_FORMS = {
    "recognition": ["胎む", "孕む", "舗く", "膜", "胴", "脚気", "胞子"],
    "comparisons": ["勇ましい", "身", "腰", "旅", "原稿", "商店", "皮膚", "残念", "しょんぼり", "種子", "散歩"],
}
ADDITIONAL_IDS = {
    "肺": ["1472880"],
    "大胆": ["1539730", "1539660", "1361110"],
    "落胆": ["1320170", "1003170"],
    "胞子": ["1295740"],
    "胴": ["1454030", "1454050", "1409140", "2830705"],
    "脅す": ["1578070", "1578075", "1156220"],
    "脅かす": ["1578070", "1238070", "1156220"],
    "脚本": ["1412760", "1225010"],
    "行脚": ["2864722"],
    "腸": ["2863260", "2863261"],
    "店舗": ["1514050"],
    "舗装": ["1497020"],
}
REUSES = {
    "肝": {"spelling": "胆", "entryId": "1214630", "senses": [2],
          "senseNumber": 2, "rare": False, "recognitionOnly": False,
          "supportGloss": "courage; nerve"},
    "おどかす": {"spelling": "脅かす", "entryId": "1578070", "senses": [1, 2],
               "senseNumber": 1, "rare": False, "recognitionOnly": False},
    "足": {"spelling": "脚", "entryId": "1404630", "senses": [2],
          "senseNumber": 2, "rare": False, "recognitionOnly": False,
          "supportGloss": "leg; supporting leg"},
}
COMMON_EXTRA = {}
SUPPORT_SPELLINGS = {}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("胆", "きも"): "The linked 肝 article separately explains 胆 in the courage sense; its primary spelling stays 肝.",
    ("胞", "ホウ"): "胞 supplies ほう in the linked 胞子 example.",
    ("脅", "おびや.かす"): "脅 writes おびや; かす remains kana.",
    ("脅", "おど.す"): "脅 writes おど; す remains kana.",
    ("脅", "おど.かす"): "脅 writes おど; かす remains kana. The linked kana-headed article teaches おどかす.",
    ("脚", "キャ"): "In 行脚, 行 is あん and 脚 is ぎゃ, the voiced form of キャ. Learn the complete あんぎゃ.",
    ("舗", "ホ"): "舗 is ぽ in 店舗, てんぽ, and ほ in 舗装, ほそう.",
}
CARD_EXTRA_FORMS = {
    "肺": ["肺臓"], "胆": ["胆", "肝"], "胎": ["胎む", "胎"],
    "胞": ["胞衣", "同胞", "細胞"], "胴": ["胴"], "脅": ["脅える"],
    "脚": ["脚"], "腸": ["腸"], "膜": ["膜"], "舗": ["舗く", "老舗"],
}
WORD_EXTRA_FORMS = {
    "肺": ["肺臓", "胸", "はい"], "肺炎": ["病気"],
    "胎児": ["赤ちゃん"], "胎盤": ["胎内"], "胞子": ["種子"],
    "脅威": ["脅迫"], "脚本": ["台本"], "行脚": ["散歩"],
    "腸": ["大腸", "小腸"], "店舗": ["商店"], "舗装": ["敷く"],
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "肺": ("はい", "1472870", [1], "lung", "kango", "noun, body", [], """
## Meaning

肺 is a lung, the organ used in breathing. The Japanese noun does not change form to distinguish one lung from both lungs.

- 肺に空気が入る。 (はいにくうきがはいる。) — Air enters the lungs.
- 医師が肺の状態を調べた。 (いしがはいのじょうたいをしらべた。) — The doctor examined the condition of the lungs.

## How the kanji combine

The single @肺 names the organ with its on reading ハイ. Keep the two sounds はい; the identical pronunciation of the response はい, "yes," does not make it the same word.

## Synonyms and antonyms

肺臓 (はいぞう) also names the lungs. &肺炎 (はいえん) is pneumonia, not another name for a healthy lung. The organ has no useful direct antonym.

## Distinctive meaning

肺 concerns the organ, whereas 胸 (むね) can refer to the chest area. A word naming an organ or a symptom is not by itself a diagnosis. Learn the noun in an actual phrase, such as 肺の状態, "the condition of the lungs."
"""),
    "肺炎": ("はいえん", "1472880", [1], "pneumonia", "kango", "noun, health", [], """
## Meaning

肺炎 is pneumonia. It is the name of an illness, not a verb meaning to cough.

- 祖父は肺炎で入院した。 (そふははいえんでにゅういんした。) — My grandfather was hospitalized with pneumonia.
- 医師は肺炎について説明した。 (いしははいえんについてせつめいした。) — The doctor explained pneumonia.

In the first sentence, で gives the reason for hospitalization; について in the second means "about."

## How the kanji combine

@肺 identifies the lungs, and @炎 contributes inflammation. This organ-plus-inflammation combination names the illness: ハイ + エン, はいえん.

## Synonyms and antonyms

&肺 (はい) names the organ. 病気 (びょうき), illness, is a broader category; it does not specifically identify pneumonia.

## Distinctive meaning

Use 肺炎 for the named condition, not as a general translation of a cough or chest discomfort. These examples teach the word and its grammar, not how to diagnose or treat an illness.
"""),
    "大胆": ("だいたん", "1414500", [1], "bold; daring", "kango",
            "noun, na-adjective, decisions", ["勇敢", "勇ましい", "勇気"], """
## Meaning

大胆 describes boldness or daring. It is a な-adjective: 大胆な計画 (だいたんなけいかく), "a bold plan." 大胆に describes doing something boldly.

- 彼女は大胆な案を出した。 (かのじょはだいたんなあんをだした。) — She proposed a bold idea.
- 彼は大胆に自分の意見を述べた。 (かれはだいたんにじぶんのいけんをのべた。) — He stated his opinion boldly.

## How the kanji combine

@大 contributes largeness, and @胆 the figurative courage or nerve sense. As a meaning aid, think "great nerve," not an enlarged organ: ダイ + タン, だいたん.

## Synonyms and antonyms

&勇敢 (ゆうかん) emphasizes courage in facing difficulty or danger. &慎重 (しんちょう) emphasizes care and consideration. A bold proposal can still be carefully prepared; these are not mutually exclusive personality labels.

## Distinctive meaning

大胆 can praise an imaginative or courageous action, but it does not guarantee that the action is sensible or successful. Explain what is bold in the particular situation rather than treating it as automatic praise.
"""),
    "落胆": ("らくたん", "1548820", [1], "disappointment; discouragement", "kango",
            "noun, suru-verb, intransitive, feelings", ["失望", "がっかり", "残念", "しょんぼり"], """
## Meaning

落胆 is disappointment or discouragement. 落胆する describes becoming discouraged; the person experiencing it can take が, and the disappointing result can take に.

- 試験の結果に落胆した。 (しけんのけっかにらくたんした。) — I was disappointed by the examination result.
- 彼女は落胆した様子だった。 (かのじょはらくたんしたようすだった。) — She looked discouraged.

## How the kanji combine

@落 contributes falling or losing ground, and @胆 courage or spirit. The combination suggests one's spirits sinking, not an organ physically falling: ラク + タン, らくたん.

## Synonyms and antonyms

&失望 (しつぼう) also names disappointment when expectations fail. &がっかり with する is a conversational way to describe being let down.

## Distinctive meaning

落胆 does not necessarily mean lasting despair or giving up. It reports a reaction to a setback. 落胆させる is the different, causative construction "disappoint someone"; the affected person then takes を.
"""),
    "胎児": ("たいじ", "1410980", [1], "fetus; unborn child", "kango",
            "noun, pregnancy", [], """
## Meaning

胎児 is a fetus or unborn child. It is useful when discussing development during pregnancy.

- 胎児の成長について学んだ。 (たいじのせいちょうについてまなんだ。) — I learned about fetal growth.
- 医師が胎児の状態を説明した。 (いしがたいじのじょうたいをせつめいした。) — The doctor explained the fetus's condition.

## How the kanji combine

@胎 supplies the womb or prenatal association, and @児 means a child. The first character qualifies the second: タイ + ジ, たいじ.

## Synonyms and antonyms

赤ちゃん (あかちゃん), baby, is a familiar everyday expression. 胎児 specifically identifies the prenatal stage. &胎盤 (たいばん), the placenta, is a different thing, not the child.

## Distinctive meaning

Do not use 胎児 as a general replacement for "baby" after birth. The word identifies a developmental context, but does not by itself state a precise age, condition or medical conclusion.
"""),
    "胎盤": ("たいばん", "1411020", [1], "placenta", "kango",
            "noun, pregnancy", [], """
## Meaning

胎盤 is the placenta, an organ associated with pregnancy and supporting the developing fetus.

- 授業で胎盤の働きを学んだ。 (じゅぎょうでたいばんのはたらきをまなんだ。) — We learned about the placenta's function in class.
- 医師は胎盤の位置を確認した。 (いしはたいばんのいちをかくにんした。) — The doctor checked the placenta's position.

## How the kanji combine

@胎 gives the pregnancy association, and @盤 contributes a disc or flat structure. This is a qualifying combination: タイ + バン, たいばん. Learn the established organ name rather than translating it as an ordinary board.

## Synonyms and antonyms

&胎児 (たいじ) is the fetus, not the placenta. 胎内 (たいない) refers to the inside of the womb; it is not another name for this organ.

## Distinctive meaning

The word names an organ, not pregnancy itself. The examples describe discussing its function and position; they are vocabulary examples, not medical guidance.
"""),
    "胞子": ("ほうし", "1517730", [1], "spore", "kango", "noun, biology", [], """
## Meaning

胞子 is a spore, a term used in biology, including discussions of fungi and ferns.

- 胞子を顕微鏡で観察した。 (ほうしをけんびきょうでかんさつした。) — I observed spores through a microscope.
- この写真には胞子が写っている。 (このしゃしんにはほうしがうつっている。) — Spores are visible in this photograph.

## How the kanji combine

@胞 contributes the cell association, and @子 a small reproductive unit rather than a human child. Read ホウ + シ, ほうし. Keep the long ほう.

## Synonyms and antonyms

細胞 (さいぼう; also さいほう) is the broader cell term. 種子 (しゅし), seed, is a related reproductive term but not a general substitute for spore.

## Distinctive meaning

Learn 胞子 as the established biological word. The characters do not provide a rule for calling every seed or tiny particle 胞子, and an English translation should retain the distinction between a spore and a seed.
"""),
    "胴": ("どう", "1454010", [1, 3], "torso; instrument body", "kango",
           "noun, body, instruments", ["胴体", "体", "身体", "身", "腹", "腰"], """
## Meaning

胴 names the torso or central body, in contrast with the head and limbs. Depending on context it can focus on the body's middle or waist. It also names the body of an instrument or the hull of a ship.

- 胴にひもを巻いた。 (どうにひもをまいた。) — I wrapped a cord around the torso.
- この太鼓の胴は木でできている。 (このたいこのどうはきでできている。) — This drum's body is made of wood.

## How the kanji combine

The single @胴 writes the on reading ドウ. Its central-body sense carries over from a person to certain objects. This is not the question word どう, "how."

## Synonyms and antonyms

&胴体 (どうたい) overlaps in torso and central body. &体 (からだ) can refer to the whole body and also has a trunk sense; the overlap is real, not a rigid distinction between two noninterchangeable labels.

## Distinctive meaning

胴 is useful when the central part matters. It is not a general substitute for every use of English "body," such as an organization. JMdict also records the kendo body protector and its associated strike; those are not the uses of the two examples here.
"""),
    "胴体": ("どうたい", "1454050", [1, 2], "torso; fuselage", "kango",
            "noun, body, transport", ["体", "身体", "身"], """
## Meaning

胴体 is the torso or trunk of a body. For an aircraft it is the fuselage, the main body rather than the wings; the word can also refer to a ship's hull.

- 胴体をゆっくり回した。 (どうたいをゆっくりまわした。) — I slowly rotated my torso.
- 飛行機の胴体に文字が書かれている。 (ひこうきのどうたいにもじがかかれている。) — Letters are written on the aircraft's fuselage.

## How the kanji combine

@胴 identifies the trunk or central section, and @体 contributes body. The second character reinforces the body sense while 胴 focuses it: ドウ + タイ, どうたい.

## Synonyms and antonyms

&胴 (どう) overlaps closely. &体 (からだ) is useful for the body more generally, although it too can refer to the trunk in context. A head or wing is a contrasting part, not an antonym.

## Distinctive meaning

The relevant kind of body comes from context: a person, aircraft or ship. 胴体 does not automatically include all attached parts, nor does it mean every possible organization or object called a "body" in English.
"""),
    "脅威": ("きょうい", "1238090", [1], "threat; menace", "kango",
            "noun, suru-verb, danger", ["威嚇", "脅す", "脅かす", "おどかす", "危険"], """
## Meaning

脅威 is a threat or menace. Something can be a 脅威 without deliberately frightening anyone.

- この病気は人々の健康にとって脅威だ。 (このびょうきはひとびとのけんこうにとってきょういだ。) — This illness is a threat to people's health.
- その選手の速さを脅威に感じた。 (そのせんしゅのはやさをきょういにかんじた。) — I found that athlete's speed threatening.

The second sentence evaluates the athlete as a formidable competitor, not as someone committing a threat.

## How the kanji combine

@脅 contributes threatening, and @威 intimidating force. These related associations reinforce the idea of menace: キョウ + イ, きょうい.

## Synonyms and antonyms

&威嚇 (いかく) emphasizes intimidating through a display of force. 脅迫 (きょうはく) concerns threatening or coercing someone. Their uses overlap, but an illness can be a 脅威 without having an intention.

## Distinctive meaning

The noun patterns 脅威だ and 脅威を感じる are useful starting points. JMdict also records a する-verb use; teaching these noun patterns does not establish a rule that 脅威 can never take する.
"""),
    "脅す": ("おどす", "1238070", [1], "threaten; intimidate", "wago",
            "verb, godan, transitive", ["おどかす", "脅かす", "威嚇", "驚かす"], """
## Meaning

脅す means to threaten or intimidate someone, including frightening them into doing something. The affected person takes を.

- 相手を大声で脅した。 (あいてをおおごえでおどした。) — They threatened the other person in a loud voice.
- 彼は秘密を話すように脅された。 (かれはひみつをはなすようにおどされた。) — He was threatened into revealing the secret.

脅された is passive: the person experiences the threat. The active godan forms include 脅します, 脅して and 脅さない.

## How the kanji combine

@脅 writes おど, followed by the kana ending す. This is one native verb, not a two-character compound.

## Synonyms and antonyms

&おどかす, also written 脅かす, overlaps in threatening and can also mean startling. &脅かす (おびやかす) is a separate verb that can describe intimidation or endangering something.

## Distinctive meaning

Do not confuse a threat with every helpful warning. Context determines whether someone is trying to frighten or compel another person. The dictionary's alternate spellings 威す and 嚇す are rare spellings; 脅す is the spelling taught here.
"""),
    "脅かす": ("おびやかす", "1578075", [1, 2], "intimidate; endanger", "wago",
              "verb, godan, transitive", ["おどかす", "威嚇", "驚かす"], """
## Meaning

This article teaches 脅かす as おびやかす: to intimidate or frighten, and to endanger or jeopardize.

- その行為は人々の安全を脅かす。 (そのこういはひとびとのあんぜんをおびやかす。) — That action endangers people's safety.
- この病気は患者の命を脅かす。 (このびょうきはかんじゃのいのちをおびやかす。) — This illness threatens the patient's life.

It is a transitive godan verb: 脅かします (おびやかします), 脅かして (おびやかして), 脅かさない (おびやかさない).

## How the kanji combine

@脅 writes おびや; the following かす is kana. The same written form also represents &おどかす, for which 脅 writes おど. Do not assign the whole おびやかす or おどかす to the kanji alone.

## Synonyms and antonyms

&脅す (おどす) and &おどかす overlap in threatening or frightening. The おびやかす entry also explicitly covers putting peace or safety at risk.

## Distinctive meaning

The examples teach endangering; the dictionary also records intimidating or frightening. That overlap does not establish a rule that おびやかす can only concern abstract things. Learn the reading and intended sense together. A printed 脅かす without context does not identify just one pronunciation.
"""),
    "脚本": ("きゃくほん", "1226880", [1], "script; screenplay", "kango",
            "noun, performance, writing", ["戯曲", "原稿"], """
## Meaning

脚本 is a script for a performance, such as a film or play. It can include dialogue and directions for action or staging.

- 映画の脚本を書いている。 (えいがのきゃくほんをかいている。) — I am writing a screenplay.
- 俳優たちは撮影の前に脚本を読んだ。 (はいゆうたちはさつえいのまえにきゃくほんをよんだ。) — The actors read the script before filming.

## How the kanji combine

@脚 has supporting-base associations as well as a leg sense, and @本 can name a written text. Think of a text supporting the performance as a meaning aid, not a verified historical derivation. Read キャク + ホン, きゃくほん; this is not a literal book about legs.

## Synonyms and antonyms

台本 (だいほん) is a closely related script word. &戯曲 (ぎきょく) concerns a dramatic work or play as a text. These are overlapping categories, not an absolute division in which one is only written and another only performed.

## Distinctive meaning

脚本 is not every kind of manuscript or written document. Here the purpose is performance. Writing or reading a script does not imply that the work has already been filmed or staged.
"""),
    "行脚": ("あんぎゃ", "1281900", [1, 2], "pilgrimage; walking tour", "kango",
            "noun, suru-verb, intransitive, travel", ["旅行", "旅"], """
## Meaning

行脚 names a walking pilgrimage, especially a monk's journey for religious practice, or a walking tour through different places.

- 僧は各地を行脚した。 (そうはかくちをあんぎゃした。) — The monk made a pilgrimage through various places.
- 彼は徒歩で各地を行脚した。 (かれはとほでかくちをあんぎゃした。) — He toured various places on foot.

行脚する is intransitive. The を in 各地を marks the places traversed, not an object that is made to travel.

## How the kanji combine

@行 contributes going or traveling, and @脚 feet or legs. Together they suggest travel on foot. 行 supplies アン; 脚's キャ is voiced to ギャ: あんぎゃ. Do not read this word こうきゃく.

## Synonyms and antonyms

&旅行 (りょこう) is broader travel and does not specify walking or pilgrimage. 散歩 (さんぽ) is a walk or stroll; learn 行脚 in its touring or pilgrimage setting rather than replacing every occurrence of "walk."

## Distinctive meaning

These examples teach the dictionary's pilgrimage and walking-tour senses. The word's religious association does not make every use religious. Learn the full established reading, including small ゃ and voiced ぎ.
"""),
    "腸": ("ちょう", "1428960", [1], "intestines", "kango", "noun, body", [], """
## Meaning

腸 (ちょう) means the intestines.

- 腸の働きについて学んだ。 (ちょうのはたらきについてまなんだ。) — I learned about how the intestines work.
- 医師が腸の状態を調べた。 (いしがちょうのじょうたいをしらべた。) — The doctor examined the condition of the intestines.

## How the kanji combine

The single @腸 names the intestines with its on reading チョウ. Keep the long vowel: ちょう.

## Synonyms and antonyms

大腸 (だいちょう) and 小腸 (しょうちょう) name the large and small intestines. &胃腸 (いちょう) refers to the stomach and intestines together.

## Distinctive meaning

The spelling 腸 can also represent native はらわた and わた, words for entrails or guts that JMdict marks usually written in kana. They are separate lexical entries, not errors to replace with ちょう. This article's examples use the anatomical on-reading noun.
"""),
    "胃腸": ("いちょう", "1158610", [1], "stomach and intestines", "kango",
            "noun, body", ["胃", "腸"], """
## Meaning

胃腸 refers to the stomach and intestines, or the gastrointestinal tract.

- 胃腸の調子が悪い。 (いちょうのちょうしがわるい。) — My stomach and bowels are out of sorts.
- この本で胃腸の働きを学べる。 (このほんでいちょうのはたらきをまなべる。) — You can learn about how the stomach and intestines work in this book.

## How the kanji combine

@胃 names the stomach and @腸 the intestines. This is a coordinating combination of two related organs: イ + チョウ, いちょう.

## Synonyms and antonyms

&胃 (い) identifies the stomach organ; &腸 (ちょう) identifies the intestines. 胃腸 groups them together rather than naming a third organ.

## Distinctive meaning

The first example reports discomfort without diagnosing a particular condition. Keep いちょう together as one word; an English translation may use "stomach" broadly even though the Japanese compound includes both organs.
"""),
    "膜": ("まく", "1524850", [1], "membrane; thin film", "kango",
           "noun, coverings", ["皮", "皮膚"], """
## Meaning

膜 is a membrane or thin film covering or separating something.

- 牛乳の表面に薄い膜ができた。 (ぎゅうにゅうのひょうめんにうすいまくができた。) — A thin film formed on the milk's surface.
- この膜はとても薄い。 (このまくはとてもうすい。) — This membrane is very thin.

## How the kanji combine

The single @膜 writes the on reading マク. Its thin-covering sense is useful both for body structures and for layers on other materials.

## Synonyms and antonyms

&皮 (かわ), skin or outer covering, can overlap in a covering context. &鼓膜 (こまく), eardrum, names a particular membrane.

## Distinctive meaning

English "film" here is a physical layer, not a movie. 膜 does not tell you what a layer is made of or whether it is harmful. Let the surrounding words identify the particular membrane or material.
"""),
    "鼓膜": ("こまく", "1268050", [1], "eardrum", "kango",
            "noun, body", [], """
## Meaning

鼓膜 is the eardrum, a membrane in the ear.

- 医師が鼓膜を調べた。 (いしがこまくをしらべた。) — The doctor examined the eardrum.
- 鼓膜の仕組みについて学んだ。 (こまくのしくみについてまなんだ。) — I learned about how the eardrum works.

## How the kanji combine

@鼓 contributes a drum association, and @膜 a membrane. The combination names a drum-like membrane: コ + マク, こまく. Keep the short こ.

## Synonyms and antonyms

&耳 (みみ) is the ear as a whole; 鼓膜 names one part. &膜 (まく) is the broader membrane word.

## Distinctive meaning

The word does not mean a musical drum or the whole ear. In the first example, を marks the structure being examined. These are vocabulary examples, not instructions for examining an ear.
"""),
    "店舗": ("てんぽ", "1440800", [1], "shop; store premises", "kango",
            "noun, commerce, buildings", ["店", "商店"], """
## Meaning

店舗 is a shop or store, often with attention to the place or premises where business is conducted.

- 駅前に新しい店舗が開いた。 (えきまえにあたらしいてんぽがひらいた。) — A new store opened in front of the station.
- 店舗の入り口で待っている。 (てんぽのいりぐちでまっている。) — I am waiting at the store's entrance.

## How the kanji combine

@店 and @舗 both have shop associations. Their related meanings reinforce the established shop noun: テン + ホ, with 舗 pronounced ぽ after ん in てんぽ.

## Synonyms and antonyms

&店 (みせ) is the familiar everyday shop word. 商店 (しょうてん) also names a shop. These overlap; 店舗 is not a different kind of building that could never be called 店.

## Distinctive meaning

店舗 is useful in descriptions of store locations and premises. It does not by itself identify a particular branch or head office, and it does not name a shop employee.
"""),
    "舗装": ("ほそう", "1514070", [1], "paving; road surfacing", "kango",
            "noun, suru-verb, transitive, construction", [], """
## Meaning

舗装 is paving or surfacing, such as laying a road surface. 舗装する is transitive: the surface being paved takes を.

- 道路をアスファルトで舗装した。 (どうろをアスファルトでほそうした。) — They paved the road with asphalt.
- この道はまだ舗装されていない。 (このみちはまだほそうされていない。) — This road has not been paved yet.

The second sentence is passive and describes the resulting state.

## How the kanji combine

@舗 contributes laying material over a surface, and @装 outfitting or covering. Together they name providing the surface covering: ホ + ソウ, ほそう. 舗's shop sense is not the one used here.

## Synonyms and antonyms

&道路 (どうろ) names a road, not the work of surfacing it. 敷く (しく), to lay or spread something out, is broader and does not automatically mean road paving.

## Distinctive meaning

舗装 does not specify asphalt by itself; the first example supplies that material with で. It also does not tell you when the work happened or certify the condition of the surface.
"""),
}

# title, distractors, direct exclusions, selected examples, meaning, mnemonic,
# notes, source-only rows (display explanation and complete-family ids)
cards = {
    "肺": ("lung", ["市", "布", "姉"], ["臓"],
           {"ハイ": ["肺", "肺炎"]},
           "肺 names the lung. &肺 (はい) is the organ; &肺炎 (はいえん) is pneumonia. The radical 肉 appears as the 月-shaped part on the left.",
           "Find the flesh-shaped left side and the tall stroke crossing the right-hand bar and frame. Imagine air filling a lung beside that frame. This is a modern-shape memory cue, not a historical analysis.",
           "- @市 means city/market, @布 cloth/spread, and @姉 elder sister. Similar bar-and-frame outlines do not make them lung words; compare the upper strokes carefully.\n- @臓 concerns internal organs more generally. It is not a safe competing meaning for a card naming a particular internal organ.\n- Frozen metadata records ハイ and no kun reading. Do not treat the homophone はい, yes, as a lung example.", {}),
    "胆": ("gallbladder; courage", ["但", "旦", "担"], ["肝", "勇", "敢", "心"],
           {"タン": ["大胆", "落胆"], "きも": ["肝"]},
           "胆 concerns the gallbladder and figurative courage or nerve. &大胆 (だいたん) is bold or daring; &落胆 (らくたん) is disappointment or discouragement. The 肉 radical has the 月-shaped form on the left.",
           "See the flesh-shaped left side beside 旦, a sun over a line. Imagine finding the nerve to face a new day. This is a memory aid, not a derivation of the character or an anatomical claim.",
           "- The linked &肝 (きも) article preserves 肝 as its primary spelling and separately explains 胆 in the courage sense. Dictionary spellings are not a rule for replacing every 肝 in a fixed expression.\n- Kanjipedia also lists トウ outside the standard-use table. Frozen metadata retains タン and きも; the extra source reading is not added to practice here.\n- @但 means however/only, @旦 dawn, and @担 carry/bear. @肝, @勇 and @敢 overlap in courage; @心 overlaps in inner spirit. These are direct comparisons, not exclusive English meanings.", {}),
    "胎": ("womb; fetus", ["治", "始", "台"], ["胞", "妊", "娠", "児", "子"],
           {"タイ": ["胎児", "胎盤"]},
           "胎 concerns the womb, pregnancy and the developing child. &胎児 (たいじ) is a fetus; &胎盤 (たいばん) is the placenta, not the child. The indexing radical 肉 appears as 月 on the left.",
           "Find the flesh-shaped left side beside 台 and imagine a platform supporting development before birth. This is a mnemonic for the modern shape, not an etymology.",
           "- @治, governing/healing, and @始, beginning, have different left sides. @台 is a stand or platform, not the pregnancy word.\n- @妊 and @娠 also concern pregnancy; @児 and @子 concern a child. @胞 shares a womb association. The overlap is real even when the compounds differ.\n- Kanjipedia additionally records 胎む (はらむ), carrying a child. JMdict marks this spelling rare and the word usually written in kana. That source reading is not in this card's frozen kun list, which stays empty.", {}),
    "胞": ("cell; womb", ["抱", "泡", "包"], ["膜"],
           {"ホウ": ["胞子"]},
           "胞 occurs in words about cells and also has a womb association. 細胞 (さいぼう; also さいほう) is a cell; &胞子 (ほうし) is a spore. Practice uses the linked 胞子 example. The radical 肉 appears as 月 on the left.",
           "Find the flesh-shaped left side beside 包. Picture a small enclosed unit. This is a modern-shape memory image, not a historical explanation of either character.",
           "- @抱 means hold/embrace, @泡 a bubble, and @包 wrap. Their shared 包-shaped part is not proof of the same word or meaning.\n- In 細胞 (さいぼう), 胞 is voiced to ぼう; the dictionary also records さいほう. Both are recognized readings, not an unrestricted rule for changing any ほう to ぼう.\n- Kanjipedia also lists はら. 同胞 (どうほう; also どうぼう) can mean compatriots or brethren; the special whole-word reading はらから is not divided into invented readings for 同 and 胞.\n- 胞衣 (えな), afterbirth, also has a whole-word reading. These recognition notes do not add a kun reading to the frozen empty list.\n- @胎 overlaps in the womb association; @膜 in a membrane or covering association.", {}),
    "胴": ("torso; body of an object", ["銅", "洞", "同"], ["体", "身", "幹", "腹", "腰"],
           {"ドウ": ["胴", "胴体"]},
           "胴 is the torso or central body, including the body of certain instruments or a ship's hull. &胴 (どう) and &胴体 (どうたい) overlap. The radical 肉 appears as 月 at the left.",
           "See the flesh-shaped left side beside 同 and imagine the central body holding the surrounding parts together. This is a modern-shape mnemonic, not etymology.",
           "- @銅 means copper, @洞 a cave or cavity, and @同 sameness. Sharing ドウ does not make them alternate spellings of 胴.\n- @体 and @身 overlap in body, @幹 in trunk, and @腹 and @腰 in the body's middle. English body and trunk need context.\n- Kanjipedia also records トウ outside the standard-use table. Frozen metadata and practice here retain ドウ.\n- The historical large-intestine account in the character source does not replace the present-day torso and object-body meanings.", {}),
    "脅": ("threaten; endanger", ["協", "努", "務"], ["威", "嚇", "恐", "怖", "圧", "迫", "危"],
           {"キョウ": ["脅威"], "おびや.かす": ["脅かす"], "おど.す": ["脅す"], "おど.かす": ["おどかす"]},
           "脅 concerns threatening, frightening and endangering. &脅威 (きょうい) is a threat; the native verbs distinguish readings and constructions, not perfectly separate meanings. The 肉 radical is the lower 月-shaped part.",
           "Find three 力 shapes above the flesh-shaped lower part. Imagine an imposing display of force. This is a memory picture, not an account of the character's original formation.",
           "- 脅かす can be おどかす or おびやかす. The kana-headed &おどかす article and &脅かす (おびやかす) article explain both; neither pronunciation makes the other invalid.\n- Kanjipedia also records 脅える (おびえる), a spelling in the 怯える family. It is outside this frozen reading set, not a new selected example.\n- @協 means cooperate, @努 strive, and @務 duty or work. These are shape comparisons, not threatening synonyms.\n- @威 and @嚇 overlap in intimidation, @恐 and @怖 in fear, @圧 and @迫 in coercive pressure, and @危 in danger. Do not turn the different English labels into absolute semantic boundaries.", {}),
    "脚": ("leg; supporting foot", ["却", "卵", "印"], ["足", "肢", "支", "基"],
           {"キャク": ["脚本"], "キャ": ["行脚"], "あし": ["足"]},
           "脚 names a leg or something functioning as a supporting foot. It also has foothold or standing associations. &脚本 (きゃくほん) is a script; &行脚 (あんぎゃ) is a walking pilgrimage or tour. The 肉 radical appears as 月 on the left.",
           "Find the flesh-shaped left side beside 却. Picture a leg planted beside the right-hand shape. This is a modern-shape mnemonic, not a historical reconstruction.",
           "- @足 (あし) can mean foot or leg. 脚 (あし) is also used for legs and supports; do not impose a strict English foot-versus-leg spelling rule. The linked &足 article explains the overlap.\n- 脚 also counts chairs, as in 二脚 (にきゃく). The kun あし and on キャク are different uses, not competing corrections to one another.\n- @肢 overlaps in a limb; @支 and @基 in support or a base. @却, reject/withdraw, @卵, egg, and @印, mark/seal, are shape comparisons rather than synonyms.\n- Read 脚本 as きゃくほん and 行脚 as あんぎゃ. A valid reading in another word is not a license to substitute it freely.",
           {"カク": ("Source-only here: 脚気 (かっけ), beriberi. カク + ケ contracts to かっけ in this established word. The complete pinned family has no qualifying support-spelling priority tag, so no new word article or practice item is supplied; lack of that tag is not a rarity judgment.", ["1226820"])}),
    "腸": ("intestines; entrails", ["陽", "場", "揚"], ["臓", "腹", "肝"],
           {"チョウ": ["腸", "胃腸"]},
           "腸 concerns the intestines or entrails. &腸 (ちょう) names the intestines; &胃腸 (いちょう) groups the stomach and intestines. The radical 肉 appears as 月 on the left.",
           "Find the flesh-shaped left side beside the sun-like top and sweeping lower strokes on the right. Imagine a winding digestive passage. This is a memory aid, not an etymological explanation.",
           "- はらわた and わた are real native words for entrails or guts, not mistakes for ちょう. JMdict marks them usually written in kana; they remain recognition rows here.\n- The はらわた entry also includes a gourd's fibrous inner pulp and figurative heart/spirit. Those are lexical branches of that native word, not the default translation of every anatomical 腸.\n- @陽 means sunshine/positive, @場 a place, and @揚 raise/lift. The shared right side does not make them intestine words.\n- @臓 refers to internal organs, @腹 the belly, and @肝 has an innards use in its native word. Keep the specific organ and broader inner-body expressions distinct without making their English glosses exclusive.",
           {"はらわた": ("Source-only here: 腸 (はらわた), intestines or entrails; usually written in kana. The complete family has no qualifying support-spelling priority tag, so it remains a recognition example rather than a new support article.", ["2863260"]),
            "わた": ("Source-only here: 腸 (わた), entrails or guts; usually written in kana. The complete family has no qualifying support-spelling priority tag. This does not make わた a general replacement for the anatomical on reading ちょう.", ["2863261"])}),
    "膜": ("membrane; thin film", ["月", "日", "大"], ["皮"],
           {"マク": ["膜", "鼓膜"]},
           "膜 names a membrane or thin layer. &膜 (まく) can be a film on a surface; &鼓膜 (こまく) is the eardrum. The radical 肉 appears as 月 on the left.",
           "Find the flesh-shaped left side beside 莫 and imagine a thin covering separating two layers. This is a modern-shape memory cue, not a historical derivation.",
           "- @月, moon/month, @日, sun/day, and @大, big/large, provide component-based shape comparisons. Find the 日- and 大-shaped parts within 莫, but remember that the left 月-shaped part of 膜 is the flesh radical, not a claim about the moon.\n- @皮 overlaps in skin or covering; @胞 in a sac-like covering. These are direct comparisons, not interchangeable translations in every biological term.\n- Kanjipedia also lists バク outside the standard-use table. The frozen metadata retains マク only.\n- English film here is a physical layer, not a movie. The character alone does not identify the material.", {}),
    "舗": ("shop; pave", ["古", "金", "博"], ["店", "敷", "布"],
           {"ホ": ["店舗", "舗装"]},
           "舗 has shop and paving or spreading senses. &店舗 (てんぽ) is a shop or store premises; &舗装 (ほそう) is paving. Learn the word's branch rather than forcing one English gloss into both.",
           "See @舎 on the left and 甫 on the right. Imagine laying out the front of a shop. This is a modern-shape mnemonic, not the historical development of 舗.",
           "- The frozen KANJIDIC indexing radical is @人, no. 9, visible at the top of the left block. Kanjipedia instead groups 舗 under 舌, no. 135. Dictionary indexing systems can differ; this card preserves the frozen metadata rather than replacing it silently.\n- Kanjipedia also lists フ, みせ and し.く. Its separate 舗く (しく) entry describes laying material out over a surface. These source readings are not added to the frozen metadata or practice set.\n- @古, old, shares a 十-over-口 arrangement with part of the left block; @金, gold/money, has a broad roof and stacked inner strokes; @博, broad knowledge/doctor/expo, has a similar right-hand frame with extra lower strokes. These are partial-shape comparisons, not the same complete character.\n- @店 overlaps in shop; @敷 and @布 in laying or spreading. @補 means supplement, @捕 catch, and @浦 bay or inlet.\n- 店舗 is てんぽ, not てんほ. 舗装 is ほそう. The whole-word 老舗 (しにせ), long-established shop, does not create an unrestricted reading せ for 舗.", {}),
}
