"""Private B200 support-word drafts; independent review remains pending."""
from b195_words import word


words = dict([
word("韻", "いん", "1170930", [1, 2], "rhyme", "kango", "noun, poetry, language",
     ["詩", "音", "響き"],
     "韻 is rhyme: matching or similar sounds repeated at chosen points in verse. "
     "The expression 韻を踏む (いんをふむ) means to rhyme, not literally to step on a sound.",
     "この詩では、行の終わりに韻を踏んでいる。", "このしでは、ぎょうのおわりにいんをふんでいる。",
     "This poem rhymes at the ends of its lines.",
     "The single character @韻 is read with its on reading イン. There are no separate words to combine. "
     "In &余韻 (よいん), the same character concerns a sound or impression that lingers.",
     "&詩 (し) is a poem or poetry; 韻 identifies a sound pattern. Not every poem uses rhyme. "
     "&音 (おと) is sound more generally, while &響き (ひびき) can concern resonance or the impression a sound gives.",
     "Rhyme need not occur only at line endings; the example specifies that position. "
     "In Chinese phonology, 韻 also names the part of a syllable after its initial consonant, or a class based on it. "
     "English often spells that technical term “rime.” This is a separate technical use, not a rule that Japanese poems must rhyme."),
word("余韻", "よいん", "1543930", [1, 2, 3], "lingering sound; lasting impression", "kango", "noun, sound, impression",
     ["音", "響き", "印象", "感じ", "感想", "思い出", "記憶"],
     "余韻 is sound that continues after its source stops, or the impression that remains after an experience. "
     "It can also describe what a literary work suggests without stating it fully.",
     "演奏が終わっても、ホールに余韻が残っていた。", "えんそうがおわっても、ホールによいんがのこっていた。",
     "Even after the performance ended, its sound lingered in the hall.",
     "@余 (ヨ), remaining, modifies @韻 (イン), sound or resonance here: what remains after the main sound. "
     "Read よいん, keeping the い rather than changing the word to よん.",
     "&響き (ひびき) can mean resonance or an impression, without requiring the source to have ended. "
     "&印象 (いんしょう) is an impression more generally. The meanings overlap, but 余韻 brings its lingering quality into focus.",
     "映画の余韻に浸る (えいがのよいんにひたる) means to savour the lingering impression of a film. "
     "This is not a sound still physically audible from the film. "
     "The dictionary's figurative “aftertaste” does not require food or a taste in the mouth."),
word("必須", "ひっす", "1487540", [1], "indispensable; required", "kango", "noun, na-adjective, requirements",
     ["必要", "要る", "肝心", "重要", "大切", "大事"],
     "必須 means indispensable or required, not merely desirable. Use Nが必須です to say that something is required. "
     "Before a noun, both 必須の and 必須な are attested, as in 必須の条件 (ひっすのじょうけん), “an essential condition.”",
     "この仕事では英語が必須です。", "このしごとではえいごがひっすです。",
     "English is essential for this job.",
     "@必 (ヒツ), necessity, and @須 (ス), needing or having to, reinforce the requirement. "
     "ヒツ + ス becomes ひっす, with a small っ. The selected reading is not ひつす.",
     "&必要 (ひつよう) also means necessary; &肝心 (かんじん) highlights what is crucial. "
     "&重要 (じゅうよう) means important, which does not by itself make something a requirement.",
     "A requirement depends on the situation: the example concerns this job, not every job. "
     "Dictionaries also recognize ひっしゅ and ひっすう for 必須. This article selects ひっす; "
     "it does not declare the alternatives incorrect or assign every 須 compound the same pronunciation."),
word("頑固", "がんこ", "1217680", [1], "stubborn; persistent", "kango", "noun, na-adjective, attitude",
     ["頑な", "しつこい", "固い", "堅い", "硬い", "くどい", "ねちねち", "粘る", "飽くまで", "継続"],
     "頑固 describes someone stubborn or unwilling to change their mind. It also describes things that resist removal or treatment, "
     "such as persistent dirt or an illness. Use 頑固な before a noun.",
     "祖父は頑固で、なかなか考えを変えない。", "そふはがんこで、なかなかかんがえをかえない。",
     "My grandfather is stubborn and does not readily change his mind.",
     "@頑 (ガン), stubbornness, and @固 (コ), firmness, reinforce resistance to change. "
     "Read がんこ; the word is not read by joining the native readings of the two characters.",
     "&頑な (かたくな) also describes a stubborn attitude. &しつこい can describe persistent insistence, "
     "but it also has unrelated food uses. Neither comparison supplies a universal one-word substitute.",
     "頑固な汚れ (がんこなよごれ) means stubborn dirt. The adjective therefore does not apply only to people. "
     "It can sound critical, although context may present someone's firmness positively; do not treat it as unconditional praise."),
word("頑な", "かたくな", "1217650", [1], "obstinate; unyielding", "wago", "na-adjective, attitude",
     ["頑固", "しつこい", "固い", "堅い", "硬い", "ねちねち", "粘る", "飽くまで"],
     "頑な describes a person or attitude that will not yield or change. "
     "It is a な-adjective: 頑なな態度 (かたくななたいど), “an obstinate attitude.” "
     "The two consecutive な sounds are intentional.",
     "彼は提案を頑なに拒んだ。", "かれはていあんをかたくなにこばんだ。",
     "He stubbornly rejected the proposal.",
     "@頑 writes かたく, with な in kana. That な is part of the word かたくな. "
     "A further な links the adjective to a noun; に makes the adverbial form 頑なに, “stubbornly.”",
     "&頑固 (がんこ) overlaps in stubbornness. 頑固 also readily describes stubborn dirt; "
     "the example here concerns someone's refusal to change their position, not a material's hardness.",
     "The dictionary also records the spelling 頑 for the whole word かたくな. "
     "This article keeps 頑な. Do not remove its lexical な when forming 頑なに or mistake that spelling "
     "for a complete noun-modifying form before 態度."),
word("頒布", "はんぷ", "1482000", [1], "distribution; circulation", "kango", "noun, suru-verb, distribution",
     ["配る", "分ける", "普及", "分布", "循環"],
     "頒布 is distributing things or materials widely, such as copies of a booklet. "
     "With 頒布する, the items distributed take を.",
     "会場で小冊子を無料で頒布した。", "かいじょうでしょうさっしをむりょうではんぷした。",
     "We distributed booklets free of charge at the venue.",
     "@頒 (ハン) and @布 (フ) both have spreading or distribution associations. "
     "The established reading is はんぷ, with ぷ for 布 here, not はんふ. "
     "This p-sound change is not ordinary rendaku, which involves voicing.",
     "&配る (くばる) is the straightforward verb “distribute; hand out.” 配布 (はいふ) is another distribution noun. "
     "&分ける (わける) can mean sharing things out; 頒布 brings their wider distribution into focus.",
     "無料で in the example explicitly says “free of charge.” Do not infer the price from 頒布 alone "
     "or impose an absolute free-versus-paid distinction between 頒布 and 配布. "
     "The word names distribution, not the act of printing the material."),
word("頻繁", "ひんぱん", "1491050", [1], "frequent; repeated", "kango", "na-adjective, frequency",
     ["しきりに", "しばしば", "たびたび", "よく", "盛ん", "絶えず", "多い", "常に", "いつも", "始終",
      "再三", "年中", "いつでも", "ちょこちょこ", "ずっと"],
     "頻繁 describes something happening often. Use 頻繁な before a noun and 頻繁に before a verb. "
     "It gives no fixed number of times or exact interval.",
     "この道は車が頻繁に通る。", "このみちはくるまがひんぱんにとおる。",
     "Cars pass along this road frequently.",
     "@頻 (ヒン), repeated occurrence, and @繁 (ハン), abundance or frequency, reinforce the idea of happening often. "
     "The complete reading is ひんぱん: 繁 appears as ぱん, not はん. "
     "Do not call this p-sound change ordinary rendaku.",
     "&しばしば, &たびたび and the frequency use of &よく overlap in “often.” "
     "&しきりに can also describe repeated or insistent activity. "
     "Keep the adjective's attachment: 頻繁に行く (ひんぱんにいく), “go frequently.”",
     "Frequent events can have gaps between them. The dictionary also allows an incessant or continual reading, "
     "so do not claim that 頻繁 always requires pauses or that it always excludes &絶えず (たえず). "
     "Which emphasis fits depends on the event and context."),
word("顧客", "こきゃく", "1578540", [1], "customer; client", "kango", "noun, business",
     ["客", "旦那"],
     "顧客 is a customer, client or patron, often discussed from the business's point of view. "
     "It can suggest an established customer relationship, but does not guarantee a particular number of purchases.",
     "顧客の意見を聞くことが大切だ。", "こきゃくのいけんをきくことがたいせつだ。",
     "It is important to listen to customers' opinions.",
     "@顧 (コ), care or attention, combines with @客 (キャク), a customer or guest. "
     "The combination helps recall a customer relationship; it is not a historical proof that every customer is a returning one.",
     "&客 (きゃく) is broader: it can also mean a guest at home or another visitor. "
     "顧客 focuses on the customer or client role, rather than every kind of guest.",
     "The dictionary also recognizes こかく. This article keeps the priority-marked こきゃく. "
     "The spelling alone does not tell you whether the customer is a person or an organization, "
     "or whether the writer is speaking respectfully to that customer."),
word("顧みる", "かえりみる", "1267870", [1, 2, 3], "look back; take into consideration", "wago", "verb, ichidan, transitive",
     ["考える", "反省", "見直す", "心配", "見る", "思う", "注意", "思い出す",
      "考慮", "検討", "論ずる", "汲む", "気を付ける", "論じる", "酌む", "かまう"],
     "顧みる means looking back at something, physically or in memory. It also means considering or paying attention to something; "
     "that last use often occurs in negative expressions. The thing considered or looked back at takes を.",
     "過去を顧みると、失敗から学んだことが多い。", "かこをかえりみると、しっぱいからまなんだことがおおい。",
     "Looking back on the past, I see that I learned a lot from my mistakes.",
     "@顧 writes かえり, with みる in kana. This is an ichidan verb: 顧みます, 顧みて and 顧みない. "
     "For conjugation, the stem is かえりみ-, not just the portion written by the kanji.",
     "省みる (かえりみる) focuses on examining oneself or one's conduct; &反省 (はんせい) also concerns self-reflection. "
     "This is a spelling and usage tendency, not a ban on 顧みる referring to one's own past actions. "
     "&考える (かんがえる) is broader thinking or consideration.",
     "危険を顧みず進んだ (きけんをかえりみずすすんだ) means “advanced without regard for the danger.” "
     "顧みず is negative; it does not say that the person carefully assessed the danger. "
     "A physical use, 後ろを顧みる (うしろをかえりみる), means looking behind oneself."),
word("飢餓", "きが", "1224090", [1], "starvation; hunger", "kango", "noun, food, deprivation",
     ["飢える", "飢饉", "ぺこぺこ"],
     "飢餓 is hunger or starvation caused by a lack of food. It names the condition, not necessarily a person's death.",
     "食料不足で、多くの人が飢餓に苦しんでいる。", "しょくりょうぶそくで、おおくのひとがきがにくるしんでいる。",
     "Many people are suffering from hunger because of food shortages.",
     "@飢 (キ) and @餓 (ガ) both concern hunger and reinforce the same broad meaning. "
     "Read きが, with two short vowels.",
     "&飢える (うえる) is the verb “starve; hunger for.” &飢饉 (ききん) names a famine or a chronic shortage. "
     "A famine can cause 飢餓; the words overlap, but describe the situation from different angles.",
     "This is stronger and more formal than an ordinary lunchtime complaint about being hungry. "
     "餓死 (がし) means death from starvation, which 飢餓 alone does not assert. "
     "The rare spelling 饑餓 belongs to the same dictionary family; it is not the writing model here."),
word("駆使", "くし", "1244850", [1, 2], "make full use of", "kango", "noun, suru-verb, transitive, skills",
     ["使う", "活用", "利用", "用いる", "扱う", "駆る", "使用", "実用", "用"],
     "駆使する means making full or skilful use of something, such as knowledge, language or a technique. "
     "What is used takes を. The noun 駆使 names that use.",
     "最新の技術を駆使して問題を解決した。", "さいしんのぎじゅつをくししてもんだいをかいけつした。",
     "We solved the problem by making full use of the latest technology.",
     "@駆 (ク), driving or urging on, combines with @使 (シ), using. "
     "The whole word has both a driving-someone-hard sense and the effective-use sense illustrated here. Read くし.",
     "&使う (つかう) is the general verb “use”; &活用 (かつよう) emphasizes putting something to good use. "
     "&利用 (りよう) can also mean using a resource. 駆使 highlights active command of what is used, not mere possession of it.",
     "The dictionary also records working someone hard or driving them on. "
     "With people as its object, 駆使する can therefore sound exploitative rather than complimentary. "
     "The effective-use sense does not make every use of the word a criticism."),
word("駆ける", "かける", "1244720", [1, 2], "run; dash", "wago", "verb, ichidan, intransitive, movement",
     ["走る", "疾走", "急ぐ"],
     "駆ける means to run or dash, and can describe galloping on horseback. "
     "The running use taught here is an intransitive ichidan verb.",
     "子供たちが野原を駆けている。", "こどもたちがのはらをかけている。",
     "The children are running across the field.",
     "@駆 writes か, with ける in kana. Forms include 駆けます, 駆けて, 駆けた and 駆けない. "
     "The related-looking &駆る (かる) is godan: 駆って and 駆らない, not these ichidan forms.",
     "&走る (はしる) is the general running verb; &疾走 (しっそう) is a sprint or dash. "
     "&急ぐ (いそぐ) means hurrying and need not involve running. Their meanings overlap in some situations, not every construction.",
     "In 野原を駆ける, を marks the area crossed, not an object acted on. "
     "The dictionary separately lists a godan かける family usually written 翔る for flying, with a rare running use of 駆ける. "
     "Do not mix that separate conjugation with the ichidan verb taught here. 駈ける is another spelling in this article's family."),
word("駆る", "かる", "1244840", [1, 2], "urge on; drive at speed", "wago", "verb, godan, transitive, movement",
     ["励ます", "追う", "運転", "動かす", "ドライブ", "呼び掛ける", "激励", "催促"],
     "駆る means urging something onward or impelling it. It can also describe driving a vehicle at speed. "
     "It is transitive: the animal or vehicle being driven takes を.",
     "彼は馬を駆って丘へ向かった。", "かれはうまをかっておかへむかった。",
     "He urged his horse toward the hill.",
     "@駆 writes か, with る in kana. This is godan: 駆ります, 駆って, 駆った and 駆らない. "
     "Do not use the ichidan endings of &駆ける (かける), “run; dash.”",
     "促す (うながす) can also mean urging someone on; &運転 (うんてん) is ordinary driving or operation. "
     "駆る has an energetic or driven quality, rather than naming every instance of sitting behind a steering wheel.",
     "好奇心に駆られて、箱を開けた (こうきしんにかられて、はこをあけた) means "
     "“Driven by curiosity, I opened the box.” Here 駆られる is passive and に marks the motivating feeling. "
     "It does not describe driving a car. 駈る is another dictionary spelling."),
word("駒", "こま", "1244930", [1, 3], "board-game piece; instrument bridge", "wago", "noun, games, music",
     ["馬", "橋"],
     "駒 is a piece in shogi, chess or another board game. It also names the bridge of a stringed instrument: "
     "the small support that holds the strings above the instrument's body.",
     "将棋の駒を並べた。", "しょうぎのこまをならべた。",
     "I arranged the shogi pieces.",
     "The single character @駒 writes the whole word こま. There is no kana ending to separate. "
     "The horse association helps with another, older horse or foal sense; it does not limit the game-piece meaning to horse-shaped pieces.",
     "&将棋 (しょうぎ) is the game; 駒 is a piece used in it. "
     "&馬 (うま) is the everyday horse word. Dictionaries mark the horse sense of 駒 as older or literary. "
     "An instrument's bridge is a different object from a road bridge, &橋 (はし).",
     "駒 can refer to any piece, not just a chess knight or one particular shogi piece. "
     "The same pronunciation こま is also written 独楽 for a spinning top and 齣 for a film or comic frame. "
     "Those are separate dictionary words, not interchangeable spellings of every 駒."),
word("騎手", "きしゅ", "1224140", [1], "jockey; horse rider", "kango", "noun, people, riding",
     ["騎士"],
     "騎手 is a person riding a horse. In horse racing it means a jockey, the rider rather than the horse.",
     "騎手が馬に乗った。", "きしゅがうまにのった。",
     "The rider mounted the horse.",
     "@騎 (キ), riding a horse, modifies @手 (シュ), a person carrying out an activity here. "
     "手 does not mean only the rider's hand. Read きしゅ, with a small ゅ.",
     "&騎士 (きし) concerns a knight or mounted warrior, not the sporting role of a jockey. "
     "A mounted warrior is also a rider, so these labels are not mutually exclusive descriptions of a person.",
     "The dictionary's broader rider sense is not restricted to professional horse racing. "
     "In the example, 騎手 is the person acting and 馬に identifies what is mounted. "
     "Do not translate every rider of a bicycle or a bus as 騎手."),
word("騎士", "きし", "1224110", [1, 2], "knight; mounted warrior", "kango", "noun, people, history",
     ["兵士", "武士", "侍", "兵隊"],
     "騎士 names a medieval knight, especially in European history. It can also mean a mounted warrior or samurai. "
     "This article focuses on those historical senses.",
     "中世の騎士について本で読んだ。", "ちゅうせいのきしについてほんでよんだ。",
     "I read about medieval knights in a book.",
     "@騎 (キ), riding, modifies @士 (シ), a warrior or person of a particular role: a mounted warrior. "
     "Read きし, not きしゅ, the reading of &騎手.",
     "&兵士 (へいし) is a soldier more generally. &武士 (ぶし) and &侍 (さむらい) concern Japanese warriors. "
     "They overlap with the mounted-warrior sense, but not every soldier or samurai is a knight.",
     "The word names a role or historical status, so a sentence can discuss a 騎士 even when that person is not currently on horseback. "
     "騎手 highlights horse riding or a jockey's role; it does not by itself say that the rider belongs to a warrior class."),
])
