"""B197 author draft definitions; pending inspection and independent review."""
from b197_words import words

BASE = "0b071ffdd2aba7170dcf147d99d1d7ecdf17d482"
MEMBERS = list("酷醸采銘鋳鋼錠錦錬錯")
REUSES = {
    "ひどい": dict(spelling="酷い", entryId="1602060", senses=[1, 2, 3, 4], senseNumber=1,
                  recognitionOnly=False, supportGloss="awful; severe; cruel"),
    "めいめい": dict(spelling="銘々", entryId="1532810", senses=[1], senseNumber=1,
                    recognitionOnly=False, supportGloss="each; individually"),
}
COMMON_EXTRA = {"銘": ["めいめい"]}
SUPPORT_SENSES, ADDITIONAL_IDS, SUPPORT_SPELLINGS, ROW_DISPLAY, PRIORITY_EXCEPTIONS = {}, {}, {}, {}, {}
ROW_NOTES = {
    ("酷", "ひど.い"): "The existing article keeps its usual kana headword ひどい; in 酷い, 酷 writes ひど and い remains kana",
    ("醸", "かも.す"): "醸し is the connecting form of 醸す: 醸 writes かも and し remains kana",
    ("鋳", "い.る"): "鋳 writes い; る is the verb ending. This is not the unrelated existence verb いる",
}
WORD_EXTRA_FORMS = {
    "残酷": ["過酷"], "醸造": ["発酵"], "醸し出す": ["醸す"],
    "喝采": ["采", "拍手"], "感銘": ["印象", "感動"],
    "鋳造": ["鋳物", "鋳型"], "鋳る": ["鋳物", "鋳型"],
    "鋼": ["鋼", "鉄", "炭素"], "錠剤": ["錠"], "施錠": ["鍵", "錠前"],
    "錦": ["錦秋"], "精錬": ["精練", "製錬"], "錬金術": ["錬金術師"],
    "錯覚": ["幻覚"], "錯誤": ["試行錯誤"],
}
CARD_EXTRA_FORMS = {
    "酷": ["酷い", "酷しい", "残酷"], "醸": ["醸す"],
    "采": ["采", "採る", "彩り", "采配"],
    "銘": ["銘", "銘々"], "鋳": ["鋳る", "鋳物", "鋳型"],
    "鋼": ["鋼", "鉄"], "錠": ["錠", "鍵"], "錦": ["錦秋"],
    "錬": ["錬る", "練る", "精練"], "錯": ["錯る"],
}
ORIGINS = {
    "酷": ("phonetic-compound", "告",
           "Kanjipedia describes @酉, a wine-vessel element, with an older form of @告 as the sound element. "
           "Its account starts with strong-tasting wine and extends to severity. "
           "The left-hand indexing radical is 酉 (no. 164), not the look-alike 西."),
    "醸": ("phonetic-compound", None,
           "Kanjipedia describes the older form 釀 as @酉 with 襄 as its sound element, expressing wine-making. "
           "It identifies the present 醸 as a simplified variant. "
           "The left-hand 酉 (no. 164) is the wine-vessel radical; the right side is not a literal recipe for brewing."),
    "采": ("compound", None,
           "Kanjipedia describes a hand above a tree: 爪 with @木, showing fruit being gathered. "
           "The hand-like top now appears as 爫. KANJIDIC2 indexes 采 under 釆 (no. 165); "
           "that indexing label is not a claim that the visible character consists of a separate 釆 component."),
    "銘": ("phonetic-compound", "名",
           "Kanjipedia describes @金, metal, with @名 as the sound element, expressing the recording of achievements. "
           "金 (no. 167) appears on the left. The modern idea of a name engraved on metal is also a useful memory cue, "
           "but the source identifies 名 as a sound element."),
    "鋳": ("phonetic-compound", None,
           "Kanjipedia describes the older 鑄 as @金 with 壽 as the sound element. "
           "Its meaning concerns pouring molten metal into a mold. 鋳 is the simplified form; "
           "金 (no. 167) remains on the left."),
    "鋼": ("phonetic-compound", "岡",
           "Kanjipedia describes @金, metal, with 岡 as the sound element, expressing strong, worked iron. "
           "金 (no. 167) appears on the left. The sound element 岡 is not a claim that steel is literally a metal hill."),
    "錠": ("phonetic-compound", "定",
           "Kanjipedia describes @金 with @定 as the sound element and gives an older ritual-vessel meaning. "
           "The familiar lock and tablet uses are learned through their words. 金 (no. 167) appears on the left; "
           "a modern 'metal held fixed' story is a mnemonic, not that historical account."),
    "錦": ("phonetic-compound", "金",
           "Kanjipedia gives a combined meaning-and-sound account: 帛, silk, with @金, associated with shining "
           "and supplying sound. It describes richly colored silk. The indexing radical 金 (no. 167) appears on the left, "
           "but 錦 does not name a metal."),
    "錬": ("phonetic-compound", None,
           "Kanjipedia describes the older 鍊 as @金 with 柬 as the sound element, expressing working or refining metal. "
           "錬 is its simplified form, with 金 (no. 167) on the left. "
           "Do not explain the origin by translating the modern right-hand 東 as 'east'."),
    "錯": ("phonetic-compound", "昔",
           "Kanjipedia describes @金 with @昔 as the sound element. Its account starts from metal plating, "
           "extends to mixing, and then to other meanings such as going wrong. "
           "金 (no. 167) appears on the left; 'old metal makes mistakes' would only be a mnemonic."),
}
cards = {
    "酷": ("cruel; severe; unjust", ["酪", "配", "酵"], ["惨", "虐", "厳", "非"],
           {"コク": ["残酷"], "ひど.い": ["ひどい"]},
           "酷 expresses cruelty or severity, and can also mean excessive or extreme. "
           "&残酷 (ざんこく) means cruel or brutal. 酷い (ひどい), taught in the existing &ひどい article, "
           "is often written in kana and can mean awful or severe.",
           "Picture a warning beside a vessel: its contents are far too strong. This recalls the severity meaning.",
           "- @酪, @配 and @酵 share 酉 on the left but have different right-hand parts and meanings. 酷 has 告 on the right.\n"
           "- @惨 and @虐 overlap in cruelty; @厳 in severity; @非 can express wrongness. These are meaning comparisons, not safe opposing definitions.\n"
           "- Kanjipedia also lists きびしい, むごい and はなはだしい. JMdict recognizes 酷い as むごい too, "
           "and 酷しい (きびしい) as a rare spelling of &厳しい. That does not invalidate the verified ひどい reading taught here.",
           {}),
    "醸": ("brew; bring about", ["酢", "配", "酪"], ["酵", "造", "作", "生", "起", "成"],
           {"ジョウ": ["醸造"], "かも.す": ["醸し出す"]},
           "醸 means brewing or bringing something about. &醸造 (じょうぞう) concerns production through fermentation. "
           "&醸し出す (かもしだす) means creating an atmosphere or feeling.",
           "Picture a carefully tended drink in 酉 gradually developing its flavor: brewing takes time.",
           "- @酢, @配 and @酪 share 酉 but have shorter, different right-hand parts.\n"
           "- @酵 concerns fermentation, and @造 and @作 concern making. @生, @起 and @成 have bringing-about "
           "or becoming uses. 醸 is especially useful for brewing and for an effect that is brought about.\n"
           "- 醸す (かもす) becomes 醸し before 出す. This change is verb grammar: the kanji still writes かも, "
           "not the whole かもし. The selected linked compound teaches that connection.",
           {}),
    "采": ("gather; color; appearance", ["受", "番", "果"],
           ["採", "彩", "形", "姿", "様", "取", "集", "収", "拾", "摘", "色", "容", "屯"],
           {"サイ": ["喝采"]},
           "采 has gathering, color and appearance senses, as well as a dice sense. "
           "&喝采 (かっさい), cheers or applause, is the useful practice word here. "
           "Its established meaning cannot be read off as 'gather a shout'.",
           "See a hand reaching down toward a tree to gather colorful fruit. The color is a memory aid, not proof of the word 喝采's history.",
           "- @受 also has a hand-like top but a different lower half. @番 has a top stroke and 米-like part over 田; "
           "@果 has 田 above 木. Compare the whole shape, not just the presence of 木.\n"
           "- @採 adds 扌 and means picking or adopting; @彩 adds 彡 and concerns color. They share サイ with 采, "
           "so they are comparisons rather than wrong reading answers.\n"
           "- @取, @集, @収, @拾, @摘 and @屯 overlap with taking or gathering. @形, @姿, @様 and @容 concern form "
           "or appearance, while @色 and @彩 concern color. These links do not make all the characters interchangeable.\n"
           "- Kanjipedia also lists すがた and うね outside the standard-use table. The full frozen readings below remain separate from this card's サイ practice.",
           {"と.る": ("Kanjipedia recognizes 采る (とる), take or gather, outside the standard-use reading table. "
                       "No qualifying word article is selected for this spelling. The familiar 採る (とる), pick or adopt, uses @採 instead.", ["1599160"]),
            "いろどり": ("Kanjipedia gives いろどり, coloring or pattern. The ordinary word 彩り (いろどり) uses @彩; "
                         "the pinned JMdict family does not list 采 as its spelling. This is a recognition reading, not practice through an invented 采 word.", ["1294390"])}),
    "銘": ("inscription; artisan's signature", ["鉛", "銀", "鉢"],
           ["刻", "彫", "印", "記", "署", "名", "録"],
           {"メイ": ["感銘"]},
           "銘 concerns an inscription or a maker's engraved name. In &感銘 (かんめい), a deep impression, "
           "the image is something engraved on the heart. The existing &めいめい article also explains 銘々 (めいめい), each or individually.",
           "Picture a maker's name, 名, engraved on a metal object beside 金.",
           "- @鉛, @銀 and @鉢 share 金 on the left but have different right-hand parts. 銘 has 名 on the right.\n"
           "- @刻 and @彫 concern carving or engraving; @印 is a mark, @記 and @録 concern recording, "
           "@署 includes signing, and @名 means a name. Their meanings overlap parts of 銘's uses.\n"
           "- 銘々 is normally written めいめい in the existing article. Learn that word as 'each', not 'two inscriptions'. "
           "The repeated mark 々 repeats 銘 and its メイ reading.\n"
           "- Kanjipedia also lists ミョウ and しるす outside the standard-use table. This card practices メイ.",
           {}),
    "鋳": ("cast; mint metal", ["鉛", "銀", "鉢"], ["造", "型"],
           {"チュウ": ["鋳造"], "い.る": ["鋳る"]},
           "鋳 means casting metal by pouring it into a mold, including minting coins. "
           "&鋳造 (ちゅうぞう) names the process; &鋳る (いる) is the verb.",
           "Picture molten metal beside 金 flowing into the small spaces of the right-hand shape.",
           "- @鉛, @銀 and @鉢 share the metal radical but have different right-hand parts. 鋳 has the compressed right side inherited from 鑄.\n"
           "- @造 means making more generally; @型 names a mold or form rather than the act of casting. "
           "Keep these related ideas separate when reading a manufacturing sentence.\n"
           "- In 鋳物 (いもの), a cast-metal object, and 鋳型 (いがた), a mold, the い belongs to the native casting word. "
           "It is not evidence that the frozen on-reading イ is used there.",
           {"イ": ("KANJIDIC2 retains イ as an on-reading. The verified 鋳る (いる) example teaches kun い.る, "
                    "not this separate source row; no on-reading イ example is selected.", []),
            "シュ": ("KANJIDIC2 and Kanjipedia also list シュ. It is not practiced here; the linked casting compound 鋳造 uses チュウ.", []),
            "シュウ": ("KANJIDIC2 also retains シュウ. No verified useful example is selected for it in this batch. "
                       "This lack of a selected example is not a claim that the source reading is invalid.", [])}),
    "鋼": ("steel", ["銅", "銀", "鉢"], ["鉄"],
           {"コウ": ["鉄鋼"], "はがね": ["鋼"]},
           "鋼 means steel. The standalone word &鋼 is はがね; &鉄鋼 (てっこう) means iron and steel together.",
           "Picture strong metal behind the frame-like 岡 on the right. Use the enclosure shape to remember which 金 character means steel.",
           "- @銅, @銀 and @鉢 also have 金 on the left. 鋼 has 岡 on the right, with an enclosing frame.\n"
           "- @鉄 usually means iron, but the word 鉄 (てつ) can also mean steel. It is not a safe opposite meaning answer for 鋼.\n"
           "- JMdict also records こう for the standalone 鋼 and restricts that reading to this spelling. "
           "The word card teaches はがね; the linked 鉄鋼 supplies コウ for reading practice.",
           {}),
    "錠": ("lock; medicinal tablet", ["銀", "鉢", "針"], ["薬"],
           {"ジョウ": ["錠剤", "施錠"]},
           "錠 has two useful meanings: a lock and a medicinal tablet. &施錠 (せじょう) means locking, "
           "while &錠剤 (じょうざい) means a tablet or pill. 錠 also counts tablets.",
           "Picture a lock holding metal firmly in place. The same written character also labels a compact medicine tablet; learn both word contexts.",
           "- @銀, @鉢 and @針 share 金 on the left. 錠 has 定 on the right.\n"
           "- @薬 is medicine generally; 錠 identifies the solid-tablet form in the medicine use, not every medicine.\n"
           "- 錠 (じょう) is a lock. &鍵 (かぎ) usually means a key but can also mean a lock, so the two words are not strictly separated by their English labels.\n"
           "- Kanjipedia also lists テイ outside the standard-use table. The frozen metadata and this card's practice use ジョウ.",
           {}),
    "錦": ("brocade; richly patterned silk", ["銅", "鉛", "銀"], ["織", "絹", "布", "彩"],
           {"にしき": ["錦"]},
           "錦 is brocade, a richly patterned silk fabric. &錦 (にしき) is the standalone word. "
           "The character also suggests beauty or splendor in figurative uses.",
           "Picture shining threads woven through the white-and-cloth shape on the right.",
           "- @銅, @鉛 and @銀 share 金 on the left, but their right-hand parts differ. In 錦 the right side is 帛, "
           "a silk element; do not conclude that the whole character names a metal.\n"
           "- @織 concerns weaving or fabric, @絹 is silk and @布 is cloth more generally; @彩 concerns rich color. "
           "錦 is more specific than cloth in general.\n"
           "- The practice word is にしき. The on-reading キン remains visible below with a sourced recognition example rather than an untagged new word article.",
           {"キン": ("錦秋 (きんしゅう) describes autumn with foliage as beautiful as brocade. "
                      "Kanjipedia and JMdict attest this word; its pinned spelling has no qualifying priority tag, so it remains recognition-only here.", ["2596390"])}),
    "錬": ("refine metal; train", ["録", "針", "鉢"], ["練", "精", "研", "磨"],
           {"レン": ["精錬", "錬金術"]},
           "錬 concerns refining or working metal, and also training skills or the body. "
           "&精錬 (せいれん) includes metal refining; &錬金術 (れんきんじゅつ) means alchemy.",
           "Picture metal beside 金 being worked repeatedly until it improves. The repeated effort also recalls training.",
           "- @録, @針 and @鉢 share 金 but have different right-hand parts. 錬 has a 東-like right side.\n"
           "- @練 has 糸 rather than 金 and also means practicing or refining. @精, @研 and @磨 have refining "
           "or polishing senses. Do not turn the metal and thread components into a rule that forbids every overlap.\n"
           "- 精錬 and 精練 are different spellings to learn in context: metal refining uses 精錬, while 精練 concerns "
           "fiber treatment or training. The linked 精錬 article explains the dictionary's sense restrictions.",
           {"ね.る": ("錬る (ねる) means to temper steel in JMdict entry 2841479. The broader 練る family also "
                       "lists 錬る as a rare spelling. Neither gives this spelling a qualifying priority tag, so no new 錬る practice article is selected.", ["2841479", "1559140"])}),
    "錯": ("mixed up; mistaken", ["銅", "銀", "鉛"], ["誤", "違", "混", "交", "雑", "乱", "紛"],
           {"サク": ["錯覚", "錯誤"]},
           "錯 concerns mixing or getting something wrong. &錯覚 (さっかく) is an illusion or mistaken impression; "
           "&錯誤 (さくご) is an error or mistake.",
           "Picture old metal pieces, 昔 beside 金, getting mixed up in a box. This is a memory aid, not the character's history.",
           "- @銅, @銀 and @鉛 share 金 on the left; 錯 has 昔 on the right. @借 and @惜 have different left-hand components.\n"
           "- @誤 and @違 concern error or difference; @混, @交 and @雑 concern mixing; @乱 and @紛 concern disorder "
           "or confusion. These overlaps do not make every compound interchangeable.\n"
           "- 錯覚 changes サク + カク to さっかく, with small っ. 錯誤 remains さくご.\n"
           "- Kanjipedia also gives ソ, まじる, あやまる and おく outside the standard-use table. "
           "JMdict lists 錯る (こする) as a rare spelling of &擦る; it is not the model spelling for rubbing here.",
           {"シャク": ("KANJIDIC2 also retains シャク. No verified useful シャク word is selected in this batch; "
                        "the linked practice words use サク, with the regular sound change in 錯覚.", [])}),
}
