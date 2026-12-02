"""Off-runtime B181 author draft; evidence and review gates precede publication."""
BASE = "60795245245cf283cf625778ad43284dde89904d"
MEMBERS = list("爽牲犠狩猛猟猶獄獲珠")
WEBLIO_WORDS = set()

ADDITIONAL_FORMS = {
    "readings": ["爽やか", "犠牲", "生贄", "狩る", "猟", "猟る", "猟り", "獲る", "珠", "珠盤"],
    "comparisons": ["犠牲者", "天国", "刑務所", "酷暑", "残暑", "狩人", "執行猶予"],
}
ADDITIONAL_IDS = {
    "犠牲": ["1830690"],
    "狩場": ["1328710", "1328740"],
    "猟師": ["1233010"],
    "獲物": ["1588760", "2854609"],
    "真珠": ["1240530"],
    "珠算": ["1596700"],
}
REUSES = {
    "さわやか": {"spelling": "爽やか", "entryId": "1399520", "senses": [1, 2]},
    "尚": {"spelling": "猶", "entryId": "1349300", "senses": [1, 2, 3], "senseNumber": 1},
    "得る": {"spelling": "獲る", "entryId": "1588760", "senses": [1], "senseNumber": 1},
    "玉": {"spelling": "珠", "entryId": "1240530", "senses": [10], "senseNumber": 10},
    "算盤": {"spelling": "珠盤", "entryId": "1596700", "senses": [1], "senseNumber": 1, "rare": True},
}
COMMON_EXTRA = {"猶": ["尚"], "珠": ["玉", "算盤"]}
SUPPORT_SPELLINGS = {("狩", "狩場"): "狩り場"}
ROW_NOTES = {
    ("狩", "か.る"): "The linked article also explains 狩る (かる), the verb 'hunt': 狩 writes か and る is the ending.",
    ("狩", "か.り"): "In the attested spelling 狩り場 and its first part 狩り, 狩 writes か and り remains kana. The alternative 狩場 writes the whole かり with 狩.",
    ("狩", "-が.り"): "Here the suffix -狩り is がり: 狩 writes が and り remains kana.",
    ("獲", "え.る"): "獲 writes え in 獲る (える) and 獲物 (えもの); the linked 得る article qualifies the alternate spelling.",
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "爽快": ("そうかい", "1399530", [1], "refreshing; exhilarating", "kango",
             "na-adjective, noun, feelings", ["さわやか", "さっぱり", "すっきり", "快適"], """
## Meaning

爽快 describes a refreshing, invigorating or exhilarating feeling. It is a な-adjective as well as a noun.

- 運動の後は爽快な気分だ。 (うんどうのあとはそうかいなきぶんだ。) — I feel refreshed after exercising.
- 山頂で風に吹かれて、とても爽快だった。 (さんちょうでかぜにふかれて、とてもそうかいだった。) — Feeling the breeze on the summit was very refreshing.

Use 爽快な before a noun, as in 爽快な気分. The feeling is pleasant; the word does not merely mean that something was newly made.

## How the kanji combine

@爽 supplies the refreshing association, and @快 a pleasant or agreeable feeling. The related meanings reinforce each other: ソウ + カイ, そうかい.

## Synonyms and antonyms

&さわやか overlaps in being refreshing or pleasant. &すっきり and &さっぱり can describe feeling refreshed or relieved. &快適 concerns comfort and pleasant conditions; an exhilarating feeling and comfortable surroundings are not identical.

## Distinctive meaning

Learn the whole description, not a rule that 爽快 always concerns cool weather or that it must follow exercise. The examples describe how the speaker feels, not a medical effect or an objective temperature.
"""),
    "犠牲": ("ぎせい", "1225450", [1, 2, 3], "sacrifice; victim", "kango",
             "noun, cost, consequences", [], """
## Meaning

犠牲 means a sacrifice: something valuable given up or lost for another purpose. In reporting, it can also refer to victims or casualties; it has a religious offering sense as well.

- 休日を犠牲にして、準備を手伝った。 (きゅうじつをぎせいにして、じゅんびをてつだった。) — I gave up my day off to help with the preparations.
- 成功のために何もかも犠牲にする必要はない。 (せいこうのためになにもかもぎせいにするひつようはない。) — You do not need to sacrifice everything for success.

Xを犠牲にする means to sacrifice X; Xが犠牲になる presents X as what is sacrificed or becomes a victim. Not every sacrifice is voluntary.

## How the kanji combine

@犠 and @牲 both have an offering or sacrificial-animal association. They reinforce a shared idea; do not divide them into a fixed 'action' part and a fixed 'victim' part. The ordinary compound reading here is ギ + セイ.

## Synonyms and antonyms

犠牲者 (ぎせいしゃ) explicitly names a victim or casualty. 生贄 (いけにえ) concerns a living sacrifice and can extend to a victim or scapegoat. These overlap in particular senses, not in every sentence about a day off.

## Distinctive meaning

The dictionaries also recognize 犠牲 read **いけにえ** as a whole-word spelling in a separate family. That does not assign いけ to 犠 and にえ to 牲. This article uses ぎせい; context and the intended word matter when reading the written compound.
"""),
    "狩場": ("かりば", "1697540", [1], "hunting ground", "wago",
             "noun, outdoors, place", [], """
## Meaning

狩場 is a hunting ground: a place where hunting takes place. 狩り場 is another spelling of the same word, with the same reading かりば.

- 昔、この山は領主の狩場だった。 (むかし、このやまはりょうしゅのかりばだった。) — Long ago, this mountain was the lord's hunting ground.
- 資料には当時の狩場の位置が示されている。 (しりょうにはとうじのかりばのいちがしめされている。) — The document shows the location of the hunting ground at that time.

The first example identifies the mountain's former use; the second identifies a location shown in a document. Neither sentence grants present-day permission to hunt there.

## How the kanji combine

@狩 supplies hunting and @場 a place. In 狩場, 狩 writes the whole かり and 場 writes ば. In the alternate spelling 狩り場, 狩 writes か and the following り remains kana. The extra written kana does not change the whole word's pronunciation.

The first part is the noun 狩り (かり), hunting. Its related verb is 狩る (かる), 'hunt': 狩 writes か and る is the ending. It is a transitive godan verb: 獣を狩る (けものをかる), 'hunt animals'; 狩ります, 狩った, 狩らない. The noun 狩り is not the verb's dictionary form.

## Synonyms and antonyms

&狩猟 (しゅりょう) names hunting game, the activity rather than the place. &猟師 (りょうし) is the hunter. A hunting ground, a hunter and the hunting activity are related but are not the same thing.

## Distinctive meaning

When -狩り is a compound ending, it is normally pronounced がり. It can concern gathering, picking or viewing, not only hunting animals: &潮干狩り (しおひがり) is gathering shellfish at low tide. That suffix's pronunciation does not change the initial かり in 狩場 into がり.

The noun family also has suffix uses for hunting down or rounding up people, and rare 猟 as a spelling of かり. Learn each complete expression rather than treating those spellings or uses as interchangeable everywhere.

Spelling and allocation: [Digital Daijisen, 狩（り）場](https://www.weblio.jp/content/%E7%8B%A9%E5%A0%B4?edc=SGKDJ); [Kanjipedia, 狩る](https://www.kanjipedia.jp/kotoba/0003056500).
"""),
    "狩猟": ("しゅりょう", "1328760", [1], "hunting game", "kango",
             "noun, suru-verb, outdoors", [], """
## Meaning

狩猟 means hunting wild animals or birds. Here English 'game' means animals hunted, not a sport's rules or a video game.

- 彼は狩猟の歴史を研究している。 (かれはしゅりょうのれきしをけんきゅうしている。) — He studies the history of hunting.
- この地域では狩猟が禁止されている。 (このちいきではしゅりょうがきんしされている。) — Hunting is prohibited in this area.

It is a noun and can take する. The second sentence reports a restriction in its stated setting; the word itself does not identify a particular law or country.

## How the kanji combine

@狩 and @猟 both contribute hunting. Their related meanings reinforce one another: シュ + リョウ, しゅりょう. Preserve the final long vowel; it is not しゅりょ.

## Synonyms and antonyms

狩り (かり) overlaps in the hunting sense. &狩場 (かりば) is the hunting ground. &猟師 (りょうし) names the hunter, not the activity. &漁師 (りょうし) instead names a fisherman.

## Distinctive meaning

狩猟 concerns hunting, whereas the ending -狩り also appears in expressions such as &潮干狩り, shellfish gathering at low tide. Similar characters and overlapping hunting meanings do not make all of those complete words interchangeable.
"""),
    "潮干狩り": ("しおひがり", "1594090", [1], "shellfish gathering at low tide", "wago",
               "noun, outdoors, coast", [], """
## Meaning

潮干狩り is gathering shellfish, especially clams, on the shore at low tide.

- 日曜日に家族で潮干狩りに行きました。 (にちようびにかぞくでしおひがりにいきました。) — On Sunday I went shellfish gathering with my family.
- この海岸では春に潮干狩りを楽しむ人が多い。 (このかいがんでははるにしおひがりをたのしむひとがおおい。) — At this beach, many people enjoy gathering shellfish in spring.

潮干狩りに行く uses に for the outing's purpose. The word names the activity, not the shellfish themselves.

## How the kanji combine

@潮 supplies しお, 'tide'; @干 supplies ひ, the ebbing association. Together 潮干 (しおひ) concerns the low tide. @狩り is the gathering-outing ending, pronounced がり here: 狩 writes が and り remains kana.

Read the complete word しおひがり. The final part is not the independent noun かり with an unchanged initial consonant.

## Synonyms and antonyms

The &狩場 article explains the related verb 狩る, noun 狩り and wider -狩り endings. &干潟 (ひがた) names a tidal flat: a place, not the shellfish-gathering activity.

## Distinctive meaning

Despite the hunting character, this word does not mean hunting wild mammals. Nor does it mean every kind of fishing. The low-tide shore activity is part of the established word's meaning; the two examples do not establish that it is permitted at every beach.
"""),
    "猛暑": ("もうしょ", "1534050", [1], "intense summer heat", "kango",
             "noun, weather", ["暑い", "熱"], """
## Meaning

猛暑 is severe summer heat, often translated 'intense heat' or 'a heat wave.' It is a noun, not an adjective ending in い.

- 今年の夏は猛暑が続いている。 (ことしのなつはもうしょがつづいている。) — The intense heat has continued this summer.
- 猛暑のため、屋外のイベントが中止になった。 (もうしょのため、おくがいのいべんとがちゅうしになった。) — The outdoor event was canceled because of the intense heat.

猛暑が続く describes continuing heat; 猛暑のため gives it as the reason for an event.

## How the kanji combine

@猛 contributes fierceness or intensity and @暑 summer or weather heat. 猛 strengthens the degree of 暑: モウ + ショ, もうしょ.

## Synonyms and antonyms

&暑い (あつい) is the broadly useful adjective for hot weather. 酷暑 (こくしょ) also means intense heat. 残暑 (ざんしょ) instead concerns lingering late-summer heat; it does not itself impose the same degree of intensity.

## Distinctive meaning

猛暑 concerns weather, not a person's fever. The broader &熱 (ねつ) can name heat or fever, depending on context. Learn the noun phrase rather than transferring English 'hot' to every hot object, illness or emotional state.
"""),
    "猛烈": ("もうれつ", "1534100", [1, 2], "intense; fierce", "kango",
             "na-adjective, adverb, intensity",
             ["強烈", "激しい", "強い", "強力", "力強い", "きつい", "乱暴", "荒い",
              "物凄い", "甚だしい", "とても", "非常に", "極", "大層", "うんと", "ド",
              "大変", "非常", "大いに", "実に", "凄い"], """
## Meaning

猛烈 describes a fierce or intense degree: force, activity or opposition can be 猛烈. It is a な-adjective, with an additional colloquial intensifying use meaning 'very' or 'extremely.'

- 猛烈な風が吹いていた。 (もうれつなかぜがふいていた。) — A fierce wind was blowing.
- 彼はその提案に猛烈に反対した。 (かれはそのていあんにもうれつにはんたいした。) — He vehemently opposed that proposal.

Use 猛烈な before a noun and 猛烈に with a predicate. Intense opposition does not by itself mean physical violence.

## How the kanji combine

@猛 contributes fierceness or force and @烈 intensity. Their related meanings reinforce each other: モウ + レツ. Keep the long vowel in もう.

## Synonyms and antonyms

&強烈 (きょうれつ) and &激しい (はげしい) overlap in intensity. &強い (つよい) is the broader adjective 'strong.' &とても and &非常に overlap with the degree use, but their attachment and tone are not identical to every 猛烈 expression.

## Distinctive meaning

The English glosses include fierce, severe and strong as well as very/extremely. Do not define the word only as 'violent,' or assume that a positive achievement cannot involve intense effort. The complete phrase determines whether the speaker describes force, vigorous activity or an emphatic degree.
"""),
    "猟師": ("りょうし", "1554450", [1], "game hunter", "kango",
             "noun, occupation, outdoors", [], """
## Meaning

猟師 names a hunter of wild animals or birds. It identifies the person, not the activity or the prey.

- その猟師は山の地形に詳しい。 (そのりょうしはやまのちけいにくわしい。) — That hunter knows the mountain terrain well.
- 若い猟師から山の話を聞いた。 (わかいりょうしからやまのはなしをきいた。) — I heard stories about the mountains from a young hunter.

## How the kanji combine

@猟 supplies hunting and @師 a person engaged in a skilled activity. 猟 specifies the kind of practitioner: リョウ + シ, りょうし. 師 does not mean that this person must teach a class.

## Synonyms and antonyms

&狩猟 (しゅりょう) is the hunting activity. 狩人 (かりゅうど) also means a hunter. &漁師 has exactly the same pronunciation, りょうし, but names a fisherman.

## Distinctive meaning

The written first character separates 猟師 from 漁師; hearing りょうし alone may require context. Their different meanings do not make their shared pronunciation incorrect. In ordinary usage, distinguish hunting game from catching fish rather than treating the two spellings as interchangeable.
"""),
    "猶予": ("ゆうよ", "1541740", [1, 2, 3], "deferment; grace period", "kango",
             "noun, suru-verb, time, decisions",
             ["延期", "延長", "見送り", "見送る", "余裕", "ためらう", "ぐずぐず", "うじうじ"], """
## Meaning

猶予 concerns putting something off or allowing extra time before it must be done. It can name a grace period. Another use concerns hesitation or delaying a decision.

- 支払いに一週間の猶予をもらった。 (しはらいにいっしゅうかんのゆうよをもらった。) — I was given a week's grace to make the payment.
- もう猶予はない。 (もうゆうよはない。) — There is no more time to delay.

猶予する can mean to defer something, with the deferred action taking を. The hesitation use does not require that object pattern.

## How the kanji combine

@猶 has a hesitation sense. @予 also has a hesitation sense in this word, recorded separately from its familiar 'beforehand' use. These related meanings reinforce each other; do not read 猶予 literally as 'still beforehand.' The on readings are ユウ + ヨ.

## Synonyms and antonyms

&延期 (えんき) overlaps with postponement, and &延長 (えんちょう) with extending time. &余裕 (よゆう) is leeway or spare capacity more broadly; 猶予 does not mean emotional composure. &ためらう directly means to hesitate.

## Distinctive meaning

The noun does not guarantee a precise deadline or a favorable decision. In legal contexts it can abbreviate 執行猶予 (しっこうゆうよ), a suspended sentence. That specialized use is not the meaning of every request for more time.

Component evidence: [Kanjipedia, 予, sense A3](https://www.kanjipedia.jp/kanji/0006906300); [猶予](https://www.kanjipedia.jp/kotoba/0006873400).
"""),
    "監獄": ("かんごく", "1213620", [1], "prison; jail", "kango",
             "noun, institution", [], """
## Meaning

監獄 is a prison or jail: a place of confinement.

- この建物は昔、監獄として使われていた。 (このたてものはむかし、かんごくとしてつかわれていた。) — This building was formerly used as a prison.
- 博物館には昔の監獄の模型がある。 (はくぶつかんにはむかしのかんごくのもけいがある。) — The museum has a model of an old prison.

として marks the building's role in the first example. Neither sentence says that it is still operating as a prison.

## How the kanji combine

@監 has a prison-place sense as well as its familiar overseeing sense. @獄 also means prison here. The related place meanings reinforce each other; the word does not name a prison supervisor. Read カン + ゴク, かんごく.

## Synonyms and antonyms

刑務所 (けいむしょ) is another important word for a prison. &囚人 (しゅうじん) names a prisoner or captive, not the institution.

## Distinctive meaning

Distinguish a place, the person confined there and the act of confinement. &幽閉 (ゆうへい) concerns confinement or imprisonment, especially being shut away; it is not simply another name for a prison building.
"""),
    "地獄": ("じごく", "1421090", [1, 2, 3, 4], "hell; misery", "kango",
             "noun, religion, figurative", [], """
## Meaning

地獄 means hell in religious contexts and can figuratively describe extreme misery or a nightmarish experience. The dictionary includes both Buddhist and Christian uses, not just one tradition.

- この絵は地獄を描いている。 (このえはじごくをえがいている。) — This painting depicts hell.
- あの混雑はまるで地獄だった。 (あのこんざつはまるでじごくだった。) — That crowding was like hell.

まるで…だった in the second example makes an emphatic comparison. The speaker is not claiming to have visited a literal religious realm.

## How the kanji combine

@地 supplies the ground/earth association and @獄 the prison association: ジ + ゴク. 'An earth-prison' can help remember the written combination, but the established meaning is hell, not every prison building or patch of ground.

## Synonyms and antonyms

天国 (てんごく), heaven or paradise, provides a familiar contrast. &監獄 (かんごく) is a prison, not an interchangeable word for hell.

## Distinctive meaning

Figurative 地獄 is strong language. The dictionary also records geothermal places where steam rises from hot ground or springs. That additional use does not turn every hot spring into a place of punishment; context determines the intended sense.
"""),
    "獲得": ("かくとく", "1205750", [1], "acquisition; winning", "kango",
             "noun, suru-verb, achievement", ["得る", "取る"], """
## Meaning

獲得 is acquiring or winning something. As 獲得する it is transitive: the thing obtained takes を.

- 選手は大会で金メダルを獲得した。 (せんしゅはたいかいできんメダルをかくとくした。) — The athlete won a gold medal at the competition.
- 新しい技術を獲得するには時間がかかる。 (あたらしいぎじゅつをかくとくするにはじかんがかかる。) — Acquiring a new skill takes time.

The acquired thing can be a result, skill or other benefit; it need not be a physical object held in the hand.

## How the kanji combine

@獲 and @得 both contribute obtaining or gaining. Their related meanings reinforce each other: カク + トク, かくとく. This is not the kun reading える of either verb spelling.

## Synonyms and antonyms

&得る (える) broadly means to obtain or gain. &取る (とる) also has taking or winning uses. &失う (うしなう), lose, contrasts when something previously gained or held is lost.

## Distinctive meaning

The word names acquisition or its achievement, not merely an attempt. メダルを獲得した reports a medal won; aiming for a medal does not establish that result. The spelling alone does not say whether obtaining it was easy or difficult.
"""),
    "獲物": ("えもの", "1205760", [1, 2], "prey; catch; spoils", "wago",
             "noun, outdoors, results", ["捕る", "捕まえる"], """
## Meaning

獲物 can mean prey being pursued or the catch already obtained through hunting or fishing. It also has a spoils, trophy or loot sense.

- 鳥が獲物を探している。 (とりがえものをさがしている。) — A bird is looking for prey.
- 今日の獲物は大きな魚だった。 (きょうのえものはおおきなさかなだった。) — Today's catch was a large fish.

The first example does not report a successful catch; the second does. Context distinguishes a sought target from something already obtained.

## How the kanji combine

@獲 writes え, associated with 獲る (える), catch or obtain; @物 writes もの, a thing. The combination identifies the thing sought or caught.

The linked &得る article explains the alternate spelling 獲る for relevant acquiring/catching uses. A separate 獲る read とる also exists; neither changes the established noun reading **えもの**.

## Synonyms and antonyms

&捕る (とる) and &捕まえる (つかまえる) describe catching. 獲物 names its target or result instead of the act. English 'catch' can express either, so keep the Japanese grammar distinct.

## Distinctive meaning

Do not assume every 獲物 is already captured, or that it must be a mammal. Fish are included. The broader spoils sense also means that the word is not restricted to an animal in every context.

Reading evidence: [Kanjipedia, 獲る](https://www.kanjipedia.jp/kotoba/0000914800) and [獲物](https://www.kanjipedia.jp/kotoba/0000914700).
"""),
    "真珠": ("しんじゅ", "1363810", [1], "pearl", "kango",
             "noun, jewelry", ["玉", "宝石"], """
## Meaning

真珠 is a pearl.

- 母は真珠のネックレスを持っている。 (はははしんじゅのネックレスをもっている。) — My mother has a pearl necklace.
- この指輪には小さな真珠がついている。 (このゆびわにはちいさなしんじゅがついている。) — This ring has a small pearl set in it.

真珠の describes the necklace's pearl feature. The noun names the pearl, not the whole necklace or ring.

## How the kanji combine

@真 supplies a genuine/true association and @珠 a pearl or jewel. The first character qualifies the second in this established word. Read シン + ジュ: 珠's シュ appears voiced as じゅ here. The complete word is しんじゅ, not しんしゅ.

## Synonyms and antonyms

&玉 (たま) can also mean a pearl or jewel, but is much broader and includes balls and other rounded things. &宝石 (ほうせき) concerns gems or precious stones more broadly; it does not identify the particular kind.

## Distinctive meaning

珠 alone can have bead or jewel associations. 真珠 is the more specific established word for a pearl. The character 真 is not proof of an item's authenticity, quality or price; those are real-world properties, not guarantees supplied by a spelling.
"""),
    "珠算": ("しゅざん", "1328790", [1], "abacus calculation", "kango",
             "noun, calculation", ["計算", "勘定", "算盤"], """
## Meaning

珠算 is calculation using an abacus.

- 子供のころ、珠算を習っていた。 (こどものころ、しゅざんをならっていた。) — I learned abacus calculation as a child.
- 姉は珠算が得意だ。 (あねはしゅざんがとくいだ。) — My older sister is good at abacus calculation.

習う marks what is learned with を; 得意だ marks the area of skill with が. The word names the method or skill, not the physical calculating tool.

## How the kanji combine

@珠 contributes the beads, and @算 calculation. The first part identifies how the calculation is done. Read シュ + ザン: サン is voiced to ざん in this compound.

## Synonyms and antonyms

&算盤 (そろばん), usually written in kana, is the abacus itself. &計算 (けいさん) is calculation more generally, and &勘定 (かんじょう) includes reckoning or counting. Not every calculation uses an abacus.

## Distinctive meaning

The primary reading taught here is **しゅざん**; the dictionary also records **たまざん**. That secondary reading is not a typo. The rare spelling 珠盤 for そろばん belongs to the separate 算盤 family; do not mistake it for 珠算 or divide そろばん into invented character readings.
"""),
}

# title, curated distractors, direct exclusions, selected rows, meaning, mnemonic, notes, source-only rows
cards = {
    "爽": ("refreshing; clear", list("夫大交"), list("清涼明晴快鮮"),
          {"ソウ": ["爽快"], "さわ.やか": ["さわやか"]},
          "爽 concerns a refreshing or clear impression. &爽快 (そうかい) means refreshing or exhilarating; the existing &さわやか article teaches 爽やか (さわやか), including clear voice or fluent speech. The frozen indexing radical is 爻, no. 89, the crossing-strokes key.",
          "Find the spreading 大-like outline and the crossing strokes beside it. Imagine opening a window to refreshing air. This is a visual memory aid, not a historical explanation.",
          "- In 爽やか, 爽 writes さわ and やか remains kana. The existing kana-primary article keeps its identity and N2 level; this is not a second word.\n"
          "- @夫 means husband, @大 big/large and @交 intersect/mingle. Their spreading or crossing strokes are visual comparisons, not equivalent meanings.\n"
          "- @涼 and @快 overlap refreshing or pleasant feelings; @清 overlaps clearness or purity, @明 brightness/clearness, @晴 clear skies and @鮮 freshness. These are direct meaning safeguards, not a rule that all six are interchangeable with one another or that refreshing always means cold.",
          {"あき.らか": ("Kanjipedia records あきらか in the bright/clear branch, outside the standard-use table. No independent modern support word is selected here.", []),
           "たがう": ("The frozen source records たがう; Kanjipedia likewise records this outside-table reading for differing or being mistaken. It is lookup information here, not a selected everyday word example.", [])}),
    "牲": ("sacrificial animal", list("件性牧"), list("犠供奉献"),
          {"セイ": ["犠牲"]},
          "牲 concerns an animal offered in sacrifice. Learn it in &犠牲 (ぎせい), whose modern uses also concern giving something up or victims. The indexing radical 牛 appears as the compressed left-hand cow form.",
          "Recognize 牛 on the left and 生 on the right. Picture an animal associated with an offering; this modern-shape picture is not an etymological explanation.",
          "- @犠 overlaps the offering/sacrifice meaning. Their different short titles are learning aids, not a strict division between kinds of sacrifice.\n"
          "- @供, @奉 and @献 overlap offering or presenting something. A respectful gift or contribution is not automatically a sacrificial animal.\n"
          "- @件 means case/item, @性 nature/gender and @牧 pasture or raise livestock. The first two share compact component shapes; 牧 shares the cow side but not the complete word's offering meaning.\n"
          "- Kanjipedia also lists いけにえ outside the standard-use table. The frozen metadata has no kun entries; this extra dictionary reading is not added as a new practice reading. Whole-word 犠牲 read いけにえ must not be split into guessed character readings.",
          {}),
    "犠": ("sacrifice; offering", list("義議我"), list("供奉献"),
          {"ギ": ["犠牲"]},
          "犠 concerns a sacrificial offering and sacrifice on behalf of others. &犠牲 (ぎせい) also covers nonreligious costs or losses. The indexing radical 牛 is compressed at the left.",
          "Recognize the cow side beside a 義-like right side. Imagine giving something up for a duty. This is a mnemonic for the present shape, not its historical formation.",
          "- @牲 shares the offering association; the two characters reinforce one another in 犠牲 rather than assigning one character to the action and the other to the victim.\n"
          "- @供, @奉 and @献 overlap offering or presenting, without meaning that every gift is a sacrifice.\n"
          "- @義 concerns righteousness/duty/meaning, @議 deliberation/debate and @我 self/ego. Compare the shared strokes, not an assumed shared word meaning.\n"
          "- The ordinary on-reading compound here is ぎせい. The separate whole-word 犠牲 (いけにえ) is recognized, but does not license assigning pieces of that reading to its characters.",
          {"キ": ("Kanjipedia records キ outside the standard-use table. It remains source-only: no qualifying support word using キ is selected here.", []),
           "いけにえ": ("Kanjipedia explicitly lists 犠 (いけにえ), a sacrifice, outside the standard-use table. It also lists whole-word 犠牲 (いけにえ); the separate JMdict family does not prove a character-by-character split.", ["1830690"])}),
    "狩": ("hunt; gathering outings", list("守狭独"), list("猟捕"),
          {"シュ": ["狩猟"], "か.る": ["狩場"], "か.り": ["狩場"], "-が.り": ["潮干狩り"]},
          "狩 concerns hunting and appears in native words for gathering or viewing outings. &狩猟 (しゅりょう) concerns hunting game; &潮干狩り (しおひがり) instead concerns gathering shellfish at low tide. 犬 is the indexing radical, appearing as 犭 on the left.",
          "See the dog-side shape beside 守. Imagine a dog accompanying an outdoor outing. This is a present-shape mnemonic, not an account of the character's origin.",
          "- &狩場 also explains the verb 狩る (かる), noun 狩り (かり) and compound ending -狩り (がり). The two か rows share the kanji-written stem か; they are not two different sounds written by 狩. In 狩り場, the り is kana; in 狩場, 狩 writes the whole かり.\n"
          "- @猟 also means hunting; @捕 overlaps catching. Seeking, hunting and successfully catching are related but not identical events.\n"
          "- @守 means guard/obey, @狭 narrow/cramped and @独 alone/sole. Their components help distinguish the shapes, not replace the hunting word.",
          {}),
    "猛": ("fierce; forceful", list("猫独描"), list("烈激強暴"),
          {"モウ": ["猛暑", "猛烈"]},
          "猛 expresses fierceness or strong force. &猛暑 (もうしょ) is intense summer heat, while &猛烈 (もうれつ) describes an intense degree more broadly. 犬 is the indexing radical, shown as 犭 on the left.",
          "Notice the dog side and the 子-shaped part above a dish-shaped base on the right. Imagine a forceful animal beside that arrangement. This is a visual memory cue, not historical analysis.",
          "- @烈, @激 and @強 overlap fierceness, intensity or strength. @暴 concerns violence or an outburst; forceful intensity need not involve an attack.\n"
          "- @猫 means cat, @独 alone/sole and @描 draw/depict. The first two share the dog side; 描 has the hand side instead.\n"
          "- Kanjipedia also lists 猛し (たけし), outside the standard-use table. The frozen metadata has no kun entries, so no additional kun practice is introduced here. The kana word もう meaning 'already' is a different dictionary word, not a spelling of 猛.",
          {}),
    "猟": ("hunt; seek out", list("描猫狭"), list("漁探捜求捕"),
          {"リョウ": ["狩猟", "猟師"]},
          "猟 concerns hunting and also searching or seeking something out. &狩猟 (しゅりょう) names hunting and &猟師 (りょうし) a hunter. The indexing radical 犬 appears as 犭 at the left.",
          "Find the dog side, three small upper-right strokes and the lower-right framework. Imagine following a trail through that framework. This is a mnemonic for the modern shape, not its history.",
          "- @狩 overlaps hunting, and @捕 catching. @漁 concerns fishing and also has seeking/gathering uses; @探, @捜 and @求 overlap searching or seeking. These direct safeguards do not make all complete compounds interchangeable.\n"
          "- @描 means draw/depict, @猫 cat and @狭 narrow/cramped. Compare their right sides and the hand side of 描.\n"
          "- &猟師 and &漁師 are both りょうし but normally identify different activities: hunting game and fishing.",
          {"かり": ("The noun 狩り (かり) family records 猟 as a rare spelling; &狩場 explains the related noun. Kanjipedia additionally lists 猟り (かり) outside the standard-use table. Recognition only; the useful on compounds are selected for practice.", ["1328710"]),
           "か.る": ("猟る (かる), 'hunt,' is recorded alongside 狩る in the dictionary family and is outside Kanjipedia's standard-use readings. No separate untagged word article or kun question is added.", ["1328740"])}),
    "猶": ("still; hesitate", list("猫独狭"), list("尚迷似如"),
          {"ユウ": ["猶予"]},
          "猶 has continuing/still and hesitation senses. &猶予 (ゆうよ) concerns deferment or hesitation. It also has a formal/literary comparison use, 'as if' or 'like.' 犬 is the indexing radical, appearing as 犭.",
          "Notice the dog side beside the jar-like right-hand outline. Imagine pausing beside that jar before moving on. This is a memory aid, not an etymology.",
          "- @尚 overlaps still/furthermore, and @迷 hesitation or indecision. @似 and @如 overlap likeness in the comparison branch; that does not make every use of 猶予 a comparison.\n"
          "- @猫 means cat, @独 alone/sole and @狭 narrow/cramped. The shared dog side does not determine the word's meaning.\n"
          "- The linked &尚 article keeps なお as its primary word and usually writes it in kana. Recognition of 猶 is not a reason to create a duplicate なお article.",
          {"ユ": ("The frozen KANJIDIC2 source also records ユ. No independently allocated modern support word is selected for it; the Kanjipedia entry inspected here lists ユウ, not this additional on reading.", []),
           "なお": ("猶 (なお) is another spelling in the &尚 family, whose ordinary senses are usually kana. Kanjipedia marks なお outside the standard-use table. Its formal/literary なお…ごとし comparison use is a separate sense, not a replacement for every 'still' sentence.", ["1349300"])}),
    "獄": ("prison; lawsuit", list("言犬独"), list("監囚禁訴"),
          {"ゴク": ["監獄", "地獄"]},
          "獄 concerns a prison and also a legal complaint or lawsuit. &監獄 (かんごく) names a prison; &地獄 (じごく) names hell and extends to figurative misery. 犬 is the indexing radical: the left side is 犭, and a full 犬 also appears on the right.",
          "Find 言 between the dog-shaped sides. Imagine a legal argument between them. This is a modern-shape mnemonic, not a reconstruction of ancient law or the character's formation.",
          "- @監 includes a prison sense; @囚 and @禁 overlap confinement, and @訴 a legal complaint or lawsuit. A place, an act of confining and a lawsuit remain different things.\n"
          "- @言 means say/words, @犬 dog and @独 alone/sole. They supply useful shape comparisons without meaning prison by themselves.\n"
          "- Kanjipedia additionally lists ひとや and うったえる outside the standard-use table. The frozen metadata's empty kun list is preserved; these readings are not added as new questions. 地獄 does not always refer to a literal prison or religious realm.",
          {}),
    "獲": ("capture; obtain", list("護猫狭"), list("得捕取狩猟穫"),
          {"カク": ["獲得"], "え.る": ["得る", "獲物"]},
          "獲 concerns capturing or obtaining. &獲得 (かくとく) is acquisition or winning, and &獲物 (えもの) can be prey or a catch. The indexing radical 犬 appears as 犭 on the left.",
          "Notice the dog side beside the complex upper-right strokes and a 又-shaped lower part. Imagine bringing in a catch. This is a visual memory aid, not a historical account.",
          "- The existing &得る article explains 獲る (える) in relevant acquiring/catching uses. Do not extend that spelling to the possibility auxiliary in 起こり得る (おこりうる / おこりえる), 'can happen.'\n"
          "- A separate 獲る (とる) dictionary word is also recognized. This does not change 獲物 to ともの or add とる to the frozen character-reading metadata.\n"
          "- @得, @捕 and @取 overlap obtaining, capturing or taking; @狩 and @猟 concern hunting, and @穫 harvesting or reaping. These are related acquisition comparisons, not unrestricted spelling substitutions.\n"
          "- @護 means safeguard/protect, @猫 cat and @狭 narrow/cramped. 護 has a speech side rather than the dog side; similar right-hand strokes do not make it the same character.",
          {}),
    "珠": ("pearl; bead; jewel", list("朱株殊"), list("玉球"),
          {"シュ": ["真珠", "珠算"]},
          "珠 concerns a pearl, jewel or bead-shaped object. &真珠 (しんじゅ) means pearl and &珠算 (しゅざん) abacus calculation. The indexing radical is 玉, appearing as the 王-like left side without the separate dot.",
          "Find the jewel-side shape beside 朱. Picture a bright bead beside the red-pigment character. This is a present-shape mnemonic, not a historical explanation.",
          "- シュ appears as voiced じゅ in 真珠; 珠算 keeps しゅ, while 算 is voiced to ざん. Learn those complete readings instead of applying voicing everywhere.\n"
          "- @玉 overlaps jewel/bead associations and @球 rounded forms. This does not permit replacing the normal spelling of a sports ball or a coin with 珠 indiscriminately.\n"
          "- @朱 means vermilion/red pigment, @株 share/stump and @殊 especially/special. Their shared 朱-like strokes do not give them a common meaning.\n"
          "- The existing &算盤 article recognizes rare 珠盤 (そろばん). That is a whole-word spelling, not evidence that 珠 alone should be read そろ.",
          {"たま": ("珠 (たま) is recognized in the &玉 family, especially for gems/pearls or abacus beads. Kanjipedia marks it outside the standard-use table. The canonical 玉 article is reused for recognition; this spelling is not selected as a new primary word or kun question.", ["1240530"])}),
}
