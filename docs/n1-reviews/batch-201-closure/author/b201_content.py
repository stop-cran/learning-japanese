"""Private B201 definitions for the final five frozen Joyo rows."""
from b201_words import words

BASE = "20a0dc460f0ec0c8fcc42fc3c99fa2508023edc3"
MEMBERS = list("騰髄魂麗麻")
REUSES = {
    "上がる": {
        "entryId": "1352290", "senses": [6], "senseNumber": 6,
        "spelling": "騰がる", "recognitionOnly": True,
        "supportGloss": "rise in price (rare spelling; recognition only)",
    },
    "御霊": {
        "entryId": "1694870", "senses": [1, 2], "senseNumber": 1,
        "spelling": "御魂", "recognitionOnly": False,
        "supportGloss": "revered spirit (alternate spelling; not the Christian sense)",
    },
    "きれい": {
        "entryId": "1591900", "senses": [1], "senseNumber": 1,
        "spelling": "綺麗", "recognitionOnly": False,
        "supportGloss": "beautiful (usually kana)",
        "mappedKanji": ["麗"], "unavailableAliasConstituents": ["綺"],
    },
}
COMMON_EXTRA = {"騰": ["上がる"]}
SUPPORT_SENSES = {("魂", "御霊"): [1]}
SUPPORT_SPELLINGS = {("御", "御霊"): "御霊"}
ADDITIONAL_IDS, ROW_DISPLAY, PRIORITY_EXCEPTIONS = {}, {}, {}
ROW_NOTES = {
    ("騰", "トウ"): "沸騰 is ふっとう: フツ becomes ふっ before トウ",
    ("魂", "たましい"): "魂 writes the whole native word たましい",
    ("魂", "たま"): "In 御魂, 御 supplies the respectful み and 魂 supplies たま",
    ("麗", "レイ"): "In 綺麗, 麗 supplies レイ; the existing article keeps its kana identity きれい",
    ("麻", "あさ"): "麻 writes the whole native word あさ",
}
WORD_EXTRA_FORMS = {
    "高騰": ["高騰"],
    "沸騰": ["沸騰"],
    "骨髄": ["骨髄"],
    "真髄": ["神髄"],
    "魂": ["魂", "御魂"],
    "霊魂": ["霊魂"],
    "麻": ["麻"],
    "麻酔": ["麻酔"],
}
CARD_EXTRA_FORMS = {
    "騰": ["高騰", "沸騰", "上がる", "上げる", "のぼる"],
    "髄": ["骨髄", "真髄", "髄", "なずき"],
    "魂": ["魂", "霊魂", "御霊", "御魂"],
    "麗": ["綺麗", "麗しい", "麗らか", "麗ら"],
    "麻": ["麻", "麻酔", "麻雀", "麻婆"],
}
ORIGINS = {
    "騰": (
        "phonetic-compound", None,
        "Kanjipedia describes @馬 with a historical sound element, relating an older チン sound to トウ. "
        "That source shows the sound element as images, not a simple modern 月 meaning. "
        "馬 is the indexing radical (no. 187); the moon-like shape on the left is not an explanation of the word's meaning.",
    ),
    "髄": (
        "phonetic-compound", "遀",
        "Kanjipedia analyzes the older 髓 as @骨 with 遀 (スイ) as the sound element. "
        "Modern 髄 is the simplified form. 骨 on the left is the radical (no. 188). "
        "The modern resemblance to @随 does not replace that historical account.",
    ),
    "魂": (
        "phonetic-compound", "云",
        "Kanjipedia describes @鬼 with 云 as the sound element, relating ウン to コン. "
        "鬼 on the right is the radical (no. 194). "
        "云 supplies sound in this account, not a literal statement that a soul speaks.",
    ),
    "麗": (
        "phonetic-compound", "丽",
        "Kanjipedia gives a meaning-and-sound account: @鹿 with 丽, associated with 'two' and the sound レイ. "
        "It connects two deer moving together with joining and then beauty. "
        "鹿 at the bottom is the radical (no. 198). This is the cited account, not an antlers-only pictograph story.",
    ),
    "麻": (
        "compound", None,
        "Kanjipedia gives a meaning-based combination of the shelter form 广 and hemp-stalk forms. "
        "Its account concerns stripping fibres beneath a shelter. "
        "The indexing radical is the whole 麻 (no. 200), not 广.",
    ),
}
cards = {
    "騰": (
        "rise; soar", ["謄", "藤", "勝"], ["上", "昇", "登", "揚"],
        {"トウ": ["高騰", "沸騰"]},
        "騰 concerns rising or soaring. &高騰 (こうとう) is a sharp rise, usually in prices; "
        "&沸騰 (ふっとう) means boiling and also has excitement and soaring-price uses.",
        "Picture the 馬 horse springing upward to remember a rise or surge.",
        "- @謄, @藤 and @勝 have similar crowded shapes. 騰 includes 馬; 謄 has 言 in the corresponding lower area. "
        "藤 has a grass top and a different lower block.\n"
        "- @上, @昇 and @登 overlap in upward movement; @揚 also concerns raising. Their word spellings are not freely interchangeable.\n"
        "- The source preserves あが.る, but the verified writing 騰がる uses 騰 for あ and leaves がる in kana. "
        "Do not generate a spelling just by removing the metadata dot.\n"
        "- 騰げる (あげる) is a search-only form in the price-raising sense of &上げる. "
        "That does not make it an alternative for every use of 上げる.",
        {
            "あが.る": (
                "騰がる (あがる), rise in price: a rare spelling in the &上がる family. "
                "The linked article retains ordinary 上がる; this spelling is for recognition, not practice here.",
                ["1352290"],
            ),
            "のぼ.る": (
                "[騰る](https://www.kanjipedia.jp/kotoba/0005250500) (のぼる), rise high, is listed by Kanjipedia. "
                "The ordinary のぼる family does not list 騰 as an unrestricted substitute for 上る, 登る or 昇る.",
                ["1352570"],
            ),
        },
    ),
    "髄": (
        "marrow; essence", ["随", "遺", "滑"], ["心", "精", "粋", "核"],
        {"ズイ": ["骨髄", "真髄"]},
        "髄 concerns marrow or an essential inner part. &骨髄 (こつずい) is bone marrow; "
        "&真髄 (しんずい) is an essence or essential core. Dictionaries also give plant pith and central nervous tissue.",
        "Follow the winding shape beside 骨 inward to the marrow and then imagine an idea's inner core.",
        "- @随 has 阝 rather than 骨 on the left. @滑 has 氵 on the left and 骨 on the right; "
        "@遺 has an enclosing movement shape but no 骨 radical.\n"
        "- The older form 髓 has 23 strokes; modern 髄 has 19. Do not mix the two stroke counts.\n"
        "- The frozen reading list has ズイ only. The archaic なずき entry can be written 脳 or 髄, "
        "but it is not the ordinary のう word in &脳 and is not selected here.\n"
        "- @心, @精, @粋 and @核 have overlapping heart, essence or core meanings, "
        "but their uses differ from physical marrow.",
        {},
    ),
    "魂": (
        "soul; spirit", ["鬼", "塊", "魅"], ["霊", "心", "精", "神", "気"],
        {"コン": ["霊魂"], "たましい": ["魂"], "たま": ["御霊"]},
        "魂 concerns a soul or spirit and also inner feeling, drive or vitality. "
        "&魂 (たましい) is the native word; &霊魂 (れいこん) foregrounds the soul as a belief or philosophical concept.",
        "Picture the cloud-like 云 drifting beside 鬼 to remember an unseen spirit.",
        "- @鬼 stands alone; @塊 puts 土 beside 鬼, and @魅 adds 未. 魂 has 云 beside 鬼.\n"
        "- @霊, @心, @精, @神 and @気 overlap in spirit or inner-life meanings. "
        "魂 need not mean a visible ghost or a deity.\n"
        "- The reading たま occurs in 御魂 (みたま), an alternate spelling of &御霊. "
        "The Christian Holy Spirit sense of that dictionary family is restricted to 御霊.\n"
        "- Kanjipedia places たま outside the standard-use reading table. That is not by itself a rare or invalid label.\n"
        "- A separate 魂 (こん) dictionary entry concerns a traditional soul or energy concept. "
        "Do not assume it has every use of the native word たましい.",
        {},
    ),
    "麗": (
        "beautiful; lovely", ["鹿", "慶", "薦"], ["美", "艶", "雅", "華"],
        {"レイ": ["きれい"]},
        "麗 concerns beauty, loveliness and fair or gentle qualities. "
        "It supplies レイ in 綺麗 (きれい), covered by the existing &きれい article.",
        "Use the repeated top shapes over 鹿 as a balanced pattern to remember beauty.",
        "- @鹿 lacks the paired top shapes of 麗. @慶 and @薦 are other crowded shelter-like shapes; inspect the full outline.\n"
        "- @美, @艶, @雅 and @華 overlap in beauty, elegance or splendor, not in every compound or reading.\n"
        "- 麗しい and 麗らか remain useful recognition words in the reading table. No qualifying priority tag was found for these "
        "spellings in the pinned dictionary; that alone does not make the words rare.\n"
        "- Kanjipedia also lists リ and other readings outside the standard-use table. "
        "The frozen metadata and selected practice here remain separate from that larger dictionary list.",
        {
            "うるわ.しい": (
                "麗しい (うるわしい), beautiful or admirable, including appearance and relationships. "
                "A verified unflagged word, but without a qualifying spelling-priority tag in this snapshot; "
                "recognition only here, not a claim of rarity.",
                ["1557920"],
            ),
            "うら.らか": (
                "麗らか (うららか), bright, fine or cheerful; usually written うららか. "
                "This spelling has no qualifying priority tag in the snapshot. "
                "Kanjipedia also places the reading outside the standard-use table.",
                ["2036250"],
            ),
        },
    ),
    "麻": (
        "hemp; numbness", ["床", "磨", "木"], [],
        {"マ": ["麻酔"], "あさ": ["麻"]},
        "麻 names hemp and a broader fibre or textile category, and also concerns numbness. "
        "&麻 (あさ) teaches the plant and material uses; &麻酔 (ますい) means anesthesia.",
        "Picture fibres drying beneath a shelter; connect the numbness use with 麻酔.",
        "- @床 has 木 under 广, whereas 麻 has the paired stalk-like lower shapes. "
        "@磨 adds 石 below 麻, and @摩 adds 手. @木 has a single tree shape without the shelter.\n"
        "- In a textile context, 麻 is not guaranteed to identify hemp rather than linen or another 麻 fibre. "
        "The category is not limited to fibres from plant stems.\n"
        "- Kanjipedia also lists バ and しび.れる; broader lexical dictionaries include older お and そ. "
        "These do not replace the frozen metadata or add practice questions here.\n"
        "- The long マー in Chinese-origin words is not evidence that every 麻 compound uses that sound. "
        "The ordinary medical compound 麻酔 has short マ.",
        {
            "マア": (
                "Recognize the long マー in 麻雀 (マージャン), mahjong, and 麻婆 (マーボー), mapo-style food. "
                "The frozen source writes マア. 麻婆 has a qualifying spec2 tag, but this batch "
                "keeps the borrowing-related reading for recognition rather than adding that word as a practice article.",
                ["1524370", "2871629"],
            ),
        },
    ),
}
