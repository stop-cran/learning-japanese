"""Private B200 kanji and mapping definitions; not independently reviewed."""
from b200_words import words

BASE = "07b940e6fa74080a213b242ed3933f0698a1aae4"
MEMBERS = list("韻須頑頒頻顧餓駆駒騎")
REUSES = {
    "しきりに": {
        "entryId": "1005480", "senses": [1], "senseNumber": 1,
        "spelling": "頻りに", "recognitionOnly": False,
        "supportGloss": "frequently; repeatedly (usually written in kana)",
    },
    "飢える": {
        "entryId": "1224080", "senses": [1, 2], "senseNumber": 1,
        "spelling": "餓える", "recognitionOnly": True,
        "supportGloss": "starve; hunger for (alternate spelling)",
    },
}
COMMON_EXTRA = {"餓": ["飢える"]}
SUPPORT_SENSES, ADDITIONAL_IDS, SUPPORT_SPELLINGS, ROW_DISPLAY, PRIORITY_EXCEPTIONS = {}, {}, {}, {}, {}
ROW_NOTES = {
    ("須", "ス"): "The primary word reading is ひっす; the article also identifies the dictionary alternatives",
    ("頑", "かたく.な"): "頑 writes かたく; な is kana. Before a noun, another な is needed",
    ("頻", "しき.りに"): "頻 writes しき; りに remains kana. The usual spelling is kana",
    ("駆", "か.ける"): "This running verb is ichidan; 駆 writes か and ける remains kana",
    ("駆", "か.る"): "This urging verb is godan; 駆 writes か and る remains kana",
}
WORD_EXTRA_FORMS = {
    "韻": ["韻を踏む"],
    "必須": ["必須"],
    "頑な": ["頑な"],
    "頒布": ["配布"],
    "顧みる": ["省みる"],
    "飢餓": ["餓死"],
    "駆ける": ["翔る", "駈ける"],
    "駆る": ["駆られる", "駈る", "促す"],
    "駒": ["独楽", "齣"],
}
CARD_EXTRA_FORMS = {
    "韻": ["韻", "余韻", "韻律", "音韻"],
    "須": ["必須", "須く", "須らく", "すべし", "髭", "鬚", "髯", "待つ", "用いる", "求める", "須臾"],
    "頑": ["頑固", "頑な", "頑丈", "頑張る"],
    "頒": ["頒布", "分かつ", "分ける", "頒つ"],
    "頻": ["頻繁", "頻りに", "頻度", "頻く頻く"],
    "顧": ["顧客", "顧みる", "顧問", "省みる"],
    "餓": ["飢餓", "飢える", "餓死"],
    "駆": ["駆使", "駆ける", "駆る", "翔る", "追い掛ける"],
    "駒": ["駒", "駒鳥", "独楽", "齣"],
    "騎": ["騎士", "騎手", "騎", "一騎"],
}
ORIGINS = {
    "韻": ("phonetic-compound", "員",
           "Kanjipedia describes @音, sound, with @員 as the sound element. "
           "音 is also the left-hand radical (no. 180). The formation account does not mean “a member making noise.”"),
    "須": ("compound", None,
           "Kanjipedia gives a meaning-based combination of 頁, a head, and 彡, hair or a beard. "
           "It calls 須 the original graph of 鬚 and treats the requesting or needing uses as borrowings. "
           "This is not a phonetic-compound account. 頁 on the right is the radical (no. 181), not a literal page in this explanation."),
    "頑": ("phonetic-compound", "元",
           "Kanjipedia describes 頁, a head, with @元 as the sound element. "
           "頁 on the right is the radical (no. 181). The character is not a picture of a stubborn person's behavior."),
    "頒": ("phonetic-compound", "分",
           "Kanjipedia describes 頁 with @分 as the sound element. Its account starts from an older large-head sense "
           "and treats the distribution use as borrowed. 頁 on the right is the radical (no. 181). "
           "“Dividing pages” is a modern mnemonic, not that origin."),
    "頻": ("compound", None,
           "Kanjipedia gives a meaning-based account involving 頁, a head, and an older river-crossing shape, "
           "linked with frowning. The frequent or repeated sense is borrowed in that account. "
           "The modern left side looks like @歩; it is not identified here as a phonetic. "
           "頁 on the right is the radical (no. 181)."),
    "顧": ("phonetic-compound", "雇",
           "Kanjipedia describes 頁, a head, with a historical form of @雇 as the sound element. "
           "The head association fits turning to look back, but does not make “employing a head” an etymology. "
           "頁 on the right is the radical (no. 181)."),
    "餓": ("phonetic-compound", "我",
           "Kanjipedia describes @食, food, with @我 as the sound element. "
           "The canonical radical 食 (no. 184) appears as the compressed left-side food form. "
           "The character does not mean “I eat” by adding modern word meanings."),
    "駆": ("phonetic-compound", "區",
           "Kanjipedia analyzes the older 驅 as @馬 with 區 as the sound element. "
           "Modern 駆 uses the shortened @区 shape on the right. "
           "馬 on the left is the radical (no. 187); the old formation does not restrict every modern 駆 word to horses."),
    "駒": ("phonetic-compound", "句",
           "Kanjipedia describes @馬 with @句 as the sound element. 馬 on the left is the radical (no. 187). "
           "The horse sense belongs to that account; a board-game piece is not historically explained by “horse plus sentence.”"),
    "騎": ("phonetic-compound", "奇",
           "Kanjipedia describes @馬 with @奇 as the sound element. "
           "馬 on the left is the radical (no. 187). This is a riding character, not a statement that horses are strange."),
}
cards = {
    "韻": ("rhyme; resonance", ["意", "暗", "章"], ["音", "響", "声", "調", "趣", "詩"],
           {"イン": ["韻", "余韻"]},
           "韻 concerns rhyme, resonance or a lingering quality. &韻 (いん) is rhyme; "
           "&余韻 (よいん) can be a lingering sound or impression. It also has literary charm and technical sound-analysis uses.",
           "Picture a sound from 音 continuing around the boxed strokes of 員. This is a memory aid for resonance.",
           "- @意, @暗 and @章 also contain stacked sound-like or boxed shapes. 韻 has 音 on the left and the full @員 on the right.\n"
           "- @音, @響 and @声 overlap in sound; @調 in tone, and @趣 in charm or atmosphere. "
           "@詩 concerns poetry, but not every poem uses rhyme.\n"
           "- 韻律 (いんりつ) concerns metre, rhythm or prosody. 音韻 (おんいん) concerns speech sounds. "
           "The technical “rime” use of 韻 is explained in the linked word article.\n"
           "- Kanjipedia also lists ひびき and おもむき outside standard-use readings. The frozen metadata and selected practice here contain イン only.",
           {}),
    "須": ("need; must", ["順", "形", "頂"], ["必", "要", "需", "求", "用", "待", "毛"],
           {"ス": ["必須"]},
           "須 is useful in &必須 (ひっす), indispensable or required. "
           "Its broader dictionary history includes needing, requesting, using, waiting and a beard.",
           "Notice the three 彡 strokes beside the head radical 頁. Imagine beard hairs beside a face.",
           "- @順 has 川 on the left; 須 has 彡. @形 puts 彡 on the right, and @頂 has 丁 on the left.\n"
           "- @必, @要 and @需 overlap in necessity; @求 in requesting, @用 in using and @待 in waiting. "
           "These comparisons do not license replacing their ordinary word spellings with 須.\n"
           "- The older beard association concerns facial hair. @毛 is a broader hair character; "
           "do not infer that every modern 須 compound is about a beard.\n"
           "- The selected ス occurs in ひっす. The table's other readings remain documented, "
           "not presented as freely interchangeable readings of 必須.",
           {
               "シュ": ("必須 also has the dictionary reading ひっしゅ. The separate word 須臾 (しゅゆ) means a brief moment. "
                        "Practice here uses ひっす; retaining シュ does not make that alternative wrong.", ["1487540", "2835322"]),
               "すべから.く": ("すべからく, also written 須く or 須らく, normally pairs with べし or べき for “ought to.” "
                                "It is usually written in kana. The pinned dictionary labels the “all; entirely” use non-standard. "
                                "The metadata dot is retained; the two written forms have different kana splits.", ["2008440"]),
               "すべし": ("The frozen source lists すべし for obligation. The verified kana expression すべし means “should do; must do.” "
                          "That entry does not establish an ordinary spelling 須し; no such writing model is invented here.", ["2146380"]),
               "ひげ": ("The frozen source lists ひげ, beard. Kanjipedia connects 須 historically with 鬚. "
                        "The verified beard word is written 髭, 鬚 or 髯 in its dictionary family; "
                        "this recognition note does not replace those spellings with 須.", ["1601810"]),
               "まつ": ("Kanjipedia also records ま.つ, waiting. The frozen spelling まつ is preserved here. "
                        "Ordinary 待つ (まつ), “wait,” does not establish the spelling 須つ; no selected practice example uses it.", ["1410590"]),
               "もち.いる": ("Kanjipedia records もち.いる, using. Ordinary 用いる (もちいる), “use,” is not proof of a spelling 須いる. "
                             "The source reading is retained without manufacturing a word example.", ["1546210"]),
               "もと.める": ("Kanjipedia records もと.める, seeking or requesting. Ordinary 求める (もとめる) "
                             "does not establish the spelling 須める. This reading is for recognition here.", ["1229350"]),
           }),
    "頑": ("stubborn; sturdy", ["頂", "頒", "須"], ["固", "堅", "硬", "強", "剛", "壮", "健", "鈍", "愚", "迷"],
           {"ガン": ["頑固"], "かたく.な": ["頑な"]},
           "頑 is useful for stubbornness, as in &頑固 (がんこ) and &頑な (かたくな). "
           "It also has sturdy or strong and dull or foolish dictionary senses; a compound chooses which is relevant.",
           "Imagine the 元-shaped left part remaining firmly beside the head radical, refusing to move.",
           "- @頂, @頒 and @須 share 頁 on the right but have different left sides. 頑 uses @元.\n"
           "- @固, @堅 and @硬 overlap in firmness or obstinacy; @強, @剛, @壮 and @健 in strength or robustness. "
           "@鈍, @愚 and @迷 connect with dullness or foolishness, not a judgment about every stubborn person.\n"
           "- 頑丈 (がんじょう) means sturdy or strongly built; it is a recognition example here, not a new article. "
           "頑張る (がんばる), “persist; do one's best,” is an established whole word; "
           "do not derive its history merely by adding today's character glosses.\n"
           "- 頑な is a な-adjective. Before a noun, 頑なな態度 (かたくななたいど) has an extra linking な. "
           "The final な in the headword is already part of かたくな.",
           {}),
    "頒": ("distribute widely", ["須", "頂", "額"], ["分", "配", "賦", "布", "散", "割", "裂", "別"],
           {"ハン": ["頒布"]},
           "頒 concerns distributing or spreading something widely. &頒布 (はんぷ) teaches distribution or circulation. "
           "Character dictionaries also record a mottled or grey-haired branch, separate from that useful modern word.",
           "Imagine @分 dividing a stack into portions for distribution. This is a modern mnemonic, not the historical head-based account.",
           "- @須, @頂 and @額 also have 頁 on the right; 頒 has @分 on the left.\n"
           "- @分, @配, @賦 and @布 overlap in sharing or distribution; @散 in scattering, "
           "and @割, @裂 and @別 in dividing or separating. These words need not describe the same method of distribution.\n"
           "- Kanjipedia also lists し.く and まだら for recognition. The selected on reading is ハン, "
           "as in はんぷ; 布 supplies ぷ in that word.",
           {
               "わ.かつ": ("The 分かつ (わかつ) family explicitly notes 頒つ for its sharing or distributing sense. "
                           "In 頒つ, the character writes わか and つ remains kana; do not invent 頒かつ from the metadata dot. "
                           "A separate archaic 頒つ entry reads あかつ. Recognition only.", ["1502920", "2760620"]),
               "わ.ける": ("頒ける (わける) is marked search-only in the 分ける family: it helps dictionary lookup, "
                           "rather than serving as this card's writing model. The entry specifically notes it for selling. "
                           "Do not replace every ordinary 分ける with 頒ける.", ["1503000"]),
           }),
    "頻": ("frequent; repeated", ["頂", "頭", "順"], ["繁", "再", "復", "繰", "続", "数", "多"],
           {"ヒン": ["頻繁"], "しき.りに": ["しきりに"]},
           "頻 concerns repeated or frequent occurrence. &頻繁 (ひんぱん) means frequent; "
           "頻りに, usually written &しきりに, can mean repeatedly or incessantly.",
           "Use the 歩-like left side to imagine footsteps happening over and over. This is a modern mnemonic only.",
           "- @頂, @頭 and @順 share 頁 on the right but lack 頻's 歩-like left side.\n"
           "- @繁 and @多 have frequent or abundant uses; @再, @復 and @繰 concern repetition, "
           "and @続 concerns continuation. @数 also has a しばしば frequency reading. "
           "These overlaps do not make a single repetition and frequent repetition identical in every sentence.\n"
           "- 頻度 (ひんど) names frequency. 頻繁 does not by itself specify an exact number or interval.\n"
           "- Kanjipedia additionally records ビン and しき.る. The archaic frequency word 頻く頻く (しくしく) "
           "is not the crying or pain word taught in the separate &しくしく article.",
           {}),
    "顧": ("look back; care for", ["頂", "順", "額"], ["省", "見", "観", "思", "慮", "念", "察", "望"],
           {"コ": ["顧客"], "かえり.みる": ["顧みる"]},
           "顧 concerns looking back or taking something into consideration. "
           "&顧みる (かえりみる) illustrates the verb; &顧客 (こきゃく) is a customer or client.",
           "Picture a head turning to look back toward the 雇-shaped left side.",
           "- @頂, @順 and @額 share the right-hand 頁 but have different left parts. "
           "@雇 supplies the left-hand shape in 顧.\n"
           "- @見 and @観 concern looking; @省, @思, @慮 and @念 overlap in reflection or consideration. "
           "@察 and @望 also have looking or attending uses. Choose the whole word rather than a fixed English compartment.\n"
           "- 省みる (かえりみる) favors self-examination, but 顧みる can also look back on one's own conduct. "
           "The two spellings are not separated by an absolute past-versus-self rule.\n"
           "- 顧問 (こもん) is an adviser. The consideration or care association is useful, "
           "but 顧 alone is not a noun meaning “customer” or “adviser.”",
           {}),
    "餓": ("starve; hunger", ["飯", "飲", "館"], ["飢", "渇", "欲"],
           {"ガ": ["飢餓"]},
           "餓 concerns hunger or starvation. &飢餓 (きが) teaches the noun for hunger or starvation; "
           "餓死 (がし) specifically means death from starvation.",
           "Imagine wanting food beside the 我-shaped right side. This is a memory picture, not an “I eat” derivation.",
           "- @飯, @飲 and @館 share the left-side food radical but have different right sides. 餓 has @我.\n"
           "- @飢 overlaps directly in hunger. @渇 concerns thirst and can extend to strong longing; "
           "@欲 concerns desire. The figurative uses do not make food, drink and every desire identical.\n"
           "- The &飢える article teaches うえる and identifies the alternate spelling 餓える. "
           "These spellings belong to the same word family, not separately conjugated verbs.\n"
           "- Being outside the official standard-use reading table is not itself a claim that a reading is invalid or rare.",
           {
               "う.える": ("餓える (うえる), “starve; hunger for,” is an unflagged alternate spelling in the "
                          "&飢える family. 餓 writes う and える remains kana. "
                          "Recognize it through the existing article; this card selects ガ for practice. "
                          "The alternate spelling has no priority tag of its own in the pinned source.", ["1224080"]),
           }),
    "駆": ("run; drive onward", ["駐", "験", "駄"], ["走", "奔", "疾", "追", "逐", "促", "催", "進", "励", "使", "操", "動"],
           {"ク": ["駆使"], "か.ける": ["駆ける"], "か.る": ["駆る"]},
           "駆 concerns running, driving or urging something onward. "
           "&駆ける (かける) means run or dash; &駆る (かる) means urge on or drive at speed. "
           "&駆使 (くし) means making full use of something.",
           "Picture a horse running past the 区-shaped right side. Treat this as a modern reminder, not the old sound element's literal meaning.",
           "- @駐, @験 and @駄 share 馬 on the left but have different right sides. 駆 has the open 区 shape.\n"
           "- @走, @奔 and @疾 overlap in running; @追 and @逐 in pursuit or driving away. "
           "@促, @催 and @励 concern urging, @進 advancing, and @使, @操 and @動 using, operating or setting in motion.\n"
           "- 駆ける is ichidan: 駆けて (かけて). 駆る is godan: 駆って (かって). "
           "Their shared first sound does not make their conjugations interchangeable.\n"
           "- Kanjipedia additionally records お.う. The existing &追い掛ける (おいかける) article already "
           "notes rare 追い駆ける; that alternate spelling is not a new word identity here.",
           {}),
    "駒": ("colt; game piece", ["駐", "拘", "釣"], ["馬", "子", "片", "橋"],
           {"こま": ["駒"]},
           "駒 concerns a young horse or horse, and a small piece. The useful word &駒 (こま) names a board-game piece "
           "or a stringed instrument's bridge; its horse sense is older or literary.",
           "Notice 句 beside the horse radical and picture a small horse-shaped game piece. "
           "The picture is only a reminder: not every 駒 has that shape.",
           "- @駐 has 主 on the right. @拘 and @釣 have different left radicals and similar hooked right-hand outlines; "
           "only 駒 combines 馬 with the full @句 shape.\n"
           "- @馬 overlaps in the horse sense. @子 relates to a young animal and @片 to a piece. "
           "@橋 is a bridge comparison, but an instrument's 駒 is not a road crossing.\n"
           "- 駒鳥 (こまどり) is the name of the Japanese robin. A horse association in the spelling is not a biological classification.\n"
           "- In games, 駒 is not restricted to a knight or another horse-associated piece. "
           "See the word article for the separate こま spellings 独楽 and 齣.",
           {
               "ク": ("Kanjipedia records ク outside standard-use readings. The verified game-piece word is 駒 (こま), "
                       "not a ク example. This batch keeps ク for recognition without manufacturing a compound.", []),
           }),
    "騎": ("ride horseback; mounted rider", ["駐", "験", "駄"], ["乗", "兵", "軍", "士"],
           {"キ": ["騎手", "騎士"]},
           "騎 concerns riding a horse or a mounted person. &騎手 (きしゅ) is a horse rider or jockey; "
           "&騎士 (きし) is a knight or mounted warrior.",
           "Picture a rider beside the horse radical, using the 奇-shaped right side as the distinguishing outline.",
           "- @駐, @験 and @駄 share 馬 on the left but have different right sides. 騎 uses @奇. "
           "@崎 also contains 奇 but has 山 on the left.\n"
           "- @乗 is broader riding or mounting. @兵, @軍 and @士 concern soldiers or military roles; "
           "騎 adds a mounted-rider association rather than identifying every soldier.\n"
           "- 騎 can be a counter for mounted people: 一騎 (いっき), one mounted rider. "
           "It does not replace the ordinary counter for every animal.\n"
           "- Kanjipedia additionally records の.る. The selected reading here is キ, "
           "with the whole-word contrast きし versus きしゅ.",
           {}),
}
