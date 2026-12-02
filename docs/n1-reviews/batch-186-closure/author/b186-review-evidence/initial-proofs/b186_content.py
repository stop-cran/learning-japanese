"""Off-runtime B186 definitions; independent review and delivery remain required."""
BASE = "aa067f4fb4a281bd8e287c1144fd780990c03a2d"
MEMBERS = list("糾紋紛紡累紳網繁繊罷")
WEBLIO_WORDS = set()
ADDITIONAL_FORMS = {
    "recognition": ["糾う", "罷む", "止む", "足しげく", "まかる"],
    "comparisons": ["批評", "評論", "攻撃", "叩く", "切る", "首", "散らす",
                    "積む", "重なる", "重ねる", "溜まる", "溜める", "蓄える",
                    "総額", "計", "敏感", "神経", "豊か", "潤う", "流行る", "儲かる"],
}
ADDITIONAL_IDS = {
    "家紋": ["1536120"],
    "紛らす": ["1505000"],
    "紡ぐ": ["1357420"],
    "紡績": ["1710700"],
    "紳士": ["1364970", "1765600"],
    "網戸": ["1610800"],
    "通信網": ["1433330", "1272430"],
    "罷免": ["1533220", "1199210", "1592270", "1384830"],
}
REUSES = {
    "茂る": {"spelling": "繁る", "entryId": "1533740", "senses": [1],
           "senseNumber": 1, "rare": False, "recognitionOnly": True},
    "煩雑": {"spelling": "繁雑", "entryId": "1481970", "senses": [1],
           "senseNumber": 1, "rare": False, "recognitionOnly": True},
    "辞める": {"spelling": "罷める", "entryId": "1318950", "senses": [1],
           "senseNumber": 1, "rare": False, "recognitionOnly": True},
}
COMMON_EXTRA = {"繁": ["茂る", "煩雑"], "罷": ["辞める"]}
SUPPORT_SPELLINGS = {}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("網", "あみ"): "In あみど, 戸's native と becomes ど; 網 retains あみ.",
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "糾弾": ("きゅうだん", "1230180", [1], "censure; denunciation", "kango",
            "noun, suru-verb, transitive, criticism",
            ["弾劾", "批判", "批評", "評論", "責める", "攻撃", "叩く", "切る"], """
## Meaning

糾弾 is strong censure or denunciation of wrongdoing. 糾弾する is transitive: the person or conduct denounced takes を.

- 市民は不正を糾弾した。 (しみんはふせいをきゅうだんした。) — Citizens denounced the wrongdoing.
- その発言は厳しい糾弾を受けた。 (そのはつげんはきびしいきゅうだんをうけた。) — That statement received severe condemnation.

糾弾する presents giving the criticism; 糾弾を受ける presents receiving it.

## How the kanji combine

@糾 contributes investigating or calling wrongdoing to account. @弾 here concerns censure, not bullets or playing an instrument. The related meanings reinforce the accusation: キュウ + ダン, きゅうだん.

## Synonyms and antonyms

&批判 (ひはん) is criticism or critical judgment more broadly. &責める (せめる) overlaps with blaming or reproaching. &弾劾 (だんがい) can also mean denunciation, but has a legal impeachment use that should not be assigned automatically to 糾弾.

## Distinctive meaning

This is not a neutral word for a comment or suggestion. Reporting that someone was 糾弾された tells us about the denunciation, not that every accusation was proved or that a legal penalty followed.
"""),
    "紛糾": ("ふんきゅう", "1505040", [1], "complication; dispute", "kango",
            "noun, suru-verb, intransitive, discussion", ["ごたごた", "混乱", "複雑", "煩雑"], """
## Meaning

紛糾 describes a matter becoming complicated or a discussion getting tangled in dispute. 紛糾する is intransitive: the discussion or matter is the subject.

- 費用の分担をめぐって、話し合いが紛糾した。 (ひようのぶんたんをめぐって、はなしあいがふんきゅうした。) — The discussion became embroiled in disagreement over sharing the costs.
- 問題が紛糾して、結論が出なかった。 (もんだいがふんきゅうして、けつろんがでなかった。) — The issue became tangled, and no conclusion was reached.

Nをめぐって means "over/concerning N." The を there does not make 紛糾する transitive.

## How the kanji combine

@紛 and @糾 both have tangling or disorder associations. Together they suggest a matter that is difficult to disentangle: フン + キュウ, ふんきゅう.

## Synonyms and antonyms

&混乱 (こんらん) is confusion or disorder more broadly, including confused thinking. &ごたごた also names troublesome complications or disputes and suits more conversational descriptions.

## Distinctive meaning

紛糾 is useful in reports of negotiations and disagreements. It does not by itself mean physical fighting, nor does it mean that every complicated task involves a dispute. Learn the whole word rather than using it for a literally tangled piece of string.
"""),
    "指紋": ("しもん", "1310040", [1], "fingerprint", "kango",
            "noun, identification", [], """
## Meaning

指紋 is a fingerprint: the pattern on a fingertip or the impression it leaves.

- ガラスに指紋が残っている。 (がらすにしもんがのこっている。) — There are fingerprints on the glass.
- この機械は指紋を読み取る。 (このきかいはしもんをよみとる。) — This device reads fingerprints.

指紋が残る means that fingerprints remain. 指紋を読み取る describes reading or detecting them.

## How the kanji combine

@指 contributes finger and @紋 pattern. The first character identifies where the pattern is found: シ + モン, しもん.

## Synonyms and antonyms

&家紋 (かもん) is a family crest, a different kind of identifying design using 紋. A 指紋 is not a deliberately chosen family emblem.

## Distinctive meaning

The word is useful in everyday descriptions of marks on a surface as well as identification. 指紋がある alone does not establish when someone touched an object or what they were doing.
"""),
    "家紋": ("かもん", "1192520", [1], "family crest", "kango",
            "noun, family, design", [], """
## Meaning

家紋 is a family crest: a design associated with a family or lineage.

- この着物には家紋が付いている。 (このきものにはかもんがついている。) — This kimono bears a family crest.
- 図書館で家紋の由来を調べた。 (としょかんでかもんのゆらいをしらべた。) — I researched the origin of a family crest at the library.

家紋の由来 (かもんのゆらい) identifies the crest's origin. The word does not tell us that origin without further information.

## How the kanji combine

@家 here concerns a family or household and @紋 a crest or emblem. The first character specifies the association: カ + モン, かもん. 家 is not read いえ in this compound.

## Synonyms and antonyms

紋章 (もんしょう) is an emblem or coat of arms more broadly. &指紋 (しもん) is a fingerprint, not another name for a family crest.

## Distinctive meaning

Do not treat every decorative pattern as a 家紋. Conversely, seeing the same design does not by itself prove a particular family relationship; the vocabulary names the emblem, not a genealogical test.
"""),
    "紛失": ("ふんしつ", "1505050", [1], "loss; mislaying", "kango",
            "noun, suru-verb, belongings", ["無くす", "失う", "喪失"], """
## Meaning

紛失 means losing something or its going missing. It is useful for possessions, documents and similar items whose whereabouts are unknown.

- 旅行中にパスポートを紛失した。 (りょこうちゅうにぱすぽーとをふんしつした。) — I lost my passport during the trip.
- 書類が紛失したことに気づいた。 (しょるいがふんしつしたことにきづいた。) — I noticed that the document had gone missing.

The dictionary records both viewpoints: an item takes を when someone loses it, and が when the item goes missing.

## How the kanji combine

@紛 contributes getting lost among other things and @失 loss. Together they form the established loss word: フン + シツ, ふんしつ. There is no small っ.

## Synonyms and antonyms

&無くす (なくす) is an everyday verb for losing something. &失う (うしなう) also covers possessions, but extends to trust, opportunities and bereavement. Do not freely substitute 紛失 for all of those uses.

## Distinctive meaning

紛失 is common in notices or reports about missing belongings. It does not itself establish theft: something may have been misplaced. The word also does not specify whether it will later be found.
"""),
    "紛れる": ("まぎれる", "1505010", [1, 4], "get mixed in; be distracted", "wago",
            "verb, ichidan-verb, intransitive", ["混ざる", "混じる"], """
## Meaning

紛れる describes something getting mixed in or becoming hard to distinguish. It can also describe being diverted from worries or other unpleasant feelings.

- 手紙がほかの書類に紛れていた。 (てがみがほかのしょるいにまぎれていた。) — The letter was mixed in with the other documents.
- 友達と話して、不安が少し紛れた。 (ともだちとはなして、ふあんがすこしまぎれた。) — Talking with a friend took my mind off my worries a little.

This is intransitive and ichidan: 紛れます, 紛れた, 紛れない. In the first example, が marks the letter and に its surroundings; the second shifts to feelings becoming less prominent.

## How the kanji combine

@紛 writes まぎ and れる remains in kana. The conjugation stem before ます is まぎれ, not just まぎ.

## Synonyms and antonyms

&混ざる (まざる) and &混じる (まじる) overlap in mixing or mingling. 紛れる can emphasize losing a clear identity within the surroundings. &紛らす (まぎらす) is transitive: someone distracts their attention or relieves a feeling.

## Distinctive meaning

Do not use the literal "mixed in" translation for every occurrence. The dictionary also records acting under cover of confusion and being absorbed or distracted. Here the examples introduce physical indistinctness and relief through distraction, not a promise that a worry has been solved.
"""),
    "紛らす": ("まぎらす", "1504980", [1], "distract; relieve boredom or sorrow", "wago",
            "verb, godan-verb, transitive, feelings", ["散らす"], """
## Meaning

紛らす means diverting attention or relieving a feeling such as boredom or sorrow. It is a transitive godan verb.

- 音楽を聞いて、気を紛らした。 (おんがくをきいて、きをまぎらした。) — I listened to music to distract myself.
- 退屈を紛らすために本を読んだ。 (たいくつをまぎらすためにほんをよんだ。) — I read a book to relieve my boredom.

気を紛らす means to divert one's attention; 退屈を marks the boredom being relieved. Forms include 紛らします, 紛らして and 紛らさない.

## How the kanji combine

@紛 writes まぎ and らす is written in kana. Compare the intransitive &紛れる (まぎれる), where the thing or feeling becomes less distinct.

## Synonyms and antonyms

紛らわす (まぎらわす) is a closely related verb with the same distraction/relief sense. It is a separate dictionary entry, not an incorrect pronunciation of 紛らす. &散らす (ちらす) also has an attention-diverting use in 気を散らす.

## Distinctive meaning

The dictionary additionally records concealment or changing a topic to evade something. The two examples here teach relief through distraction. Neither spelling guarantees that the underlying problem has disappeared.
"""),
    "紛らわしい": ("まぎらわしい", "1504990", [1], "confusing; easy to mix up", "wago",
            "i-adjective, similarity", ["複雑", "煩雑"], """
## Meaning

紛らわしい describes things that are easily confused or mistaken for one another.

- この二つの名前は紛らわしい。 (このふたつのなまえはまぎらわしい。) — These two names are easy to mix up.
- 紛らわしい表示を直してください。 (まぎらわしいひょうじをなおしてください。) — Please correct the confusing label.

This is an i-adjective: 紛らわしい名前, without な. The negative is 紛らわしくない and the past 紛らわしかった.

## How the kanji combine

@紛 writes まぎ and らわしい remains kana. The complete word has both ら and わ; do not drop わ because the related verb &紛らす is shorter.

## Synonyms and antonyms

&複雑 (ふくざつ) concerns complexity, while 紛らわしい often focuses on misleading similarity or an unclear distinction. A pair of very short names can be 紛らわしい without having a complicated structure.

## Distinctive meaning

The word does not necessarily accuse anyone of deliberate deception. A confusing label may be an innocent design problem. Conversely, not every difficult subject is 紛らわしい: identify what is liable to be mistaken or misread.
"""),
    "紡ぐ": ("つむぐ", "1519880", [1, 2], "spin yarn; weave a tale", "wago",
            "verb, godan-verb, transitive, textiles, language", [], """
## Meaning

紡ぐ means spinning fibers into thread or yarn. Figuratively it can mean shaping words into a story.

- 羊毛から糸を紡ぐ。 (ようもうからいとをつむぐ。) — Spin yarn from wool.
- 作家は言葉を紡いで物語を作る。 (さっかはことばをつむいでものがたりをつくる。) — The writer weaves words into a story.

It is a transitive godan verb ending in ぐ: 紡ぎます, 紡いだ, 紡いで, 紡がない. を marks the yarn or words being produced or shaped; から identifies the starting material.

## How the kanji combine

@紡 writes つむ and ぐ is kana. The thread radical suits the textile association, but the second example is figurative.

## Synonyms and antonyms

&紡績 (ぼうせき) names textile spinning. 織る (おる) means weaving cloth by interlacing threads, a different production step. English "weave a tale" in the title is a figurative translation, not a claim that 紡ぐ means physical cloth-weaving.

## Distinctive meaning

Keep 紡いで distinct from a regular いて ending: godan ぐ becomes いで here. The literary word-forming use extends the image of making something from strands; it does not make every instance of speaking a literal spinning process.
"""),
    "紡績": ("ぼうせき", "1519930", [1, 2], "textile spinning; spun yarn", "kango",
            "noun, textiles, manufacturing", ["紡ぐ", "糸"], """
## Meaning

紡績 names textile spinning: processing fibers into thread or yarn. It also names spun yarn as a shortened form of 紡績糸 (ぼうせきし).

- この工場では綿の紡績を行っている。 (このこうじょうではわたのぼうせきをおこなっている。) — This factory carries out cotton spinning.
- 資料館で紡績の工程を学んだ。 (しりょうかんでぼうせきのこうていをまなんだ。) — I learned about the spinning process at the museum.

紡績を行う describes carrying out spinning; 紡績の工程 names its process. These examples use 紡績 as a noun.

## How the kanji combine

@紡 and @績 both have spinning associations here. 績's achievement/result sense in other compounds is not the meaning to insert into this word. ボウ + セキ gives ぼうせき.

## Synonyms and antonyms

&紡ぐ (つむぐ) is the verb "spin." &繊維 (せんい) names fiber, the material being processed; &糸 (いと) names thread or yarn.

## Distinctive meaning

Spinning fibers into yarn and weaving yarn into cloth are distinct operations. The word is also used in discussion of the textile industry, but it does not make every textile operation identical to spinning.
"""),
    "累積": ("るいせき", "1556030", [1, 2], "accumulation; cumulative", "kango",
            "noun, suru-verb, quantities",
            ["累計", "積む", "積もる", "重なる", "重ねる", "溜まる", "溜める", "蓄える"], """
## Meaning

累積 is accumulation: successive amounts or effects building up. 累積する can describe something accumulating or someone accumulating it.

- 小さな誤差が累積した。 (ちいさなごさがるいせきした。) — Small errors accumulated.
- 毎日の得点を累積して記録する。 (まいにちのとくてんをるいせきしてきろくする。) — We accumulate and record each day's scores.

The first example uses が for what builds up. The second uses を for what is accumulated. 累積得点 (るいせきとくてん) means a cumulative score.

## How the kanji combine

@累 and @積 both contribute piling up or accumulation. Their related meanings reinforce the buildup: ルイ + セキ, るいせき.

## Synonyms and antonyms

&累計 (るいけい) focuses on cumulative totaling or the resulting total. &積もる (つもる) is an intransitive verb for piling up; &蓄える (たくわえる) is transitive and often concerns building reserves.

## Distinctive meaning

Accumulation need not be desirable: errors can build up as well as points. The word does not specify a rate or guarantee steady growth. English "cumulative" can appear before another noun, as in 累積得点; do not add な mechanically.
"""),
    "累計": ("るいけい", "1555970", [1], "cumulative total; totaling successively", "kango",
            "noun, suru-verb, transitive, numbers", ["合計", "計", "総額"], """
## Meaning

累計 is a cumulative total, or the act of adding successive amounts to a total.

- 入場者数は累計で一万人になった。 (にゅうじょうしゃすうはるいけいでいちまんにんになった。) — The cumulative attendance reached ten thousand.
- 毎月の売上を累計した。 (まいつきのうりあげをるいけいした。) — I totaled the monthly sales.

累計で introduces the accumulated figure. With 累計する, を marks the amounts being totaled.

## How the kanji combine

@累 contributes accumulation and @計 calculation or totaling: add amounts successively. ルイ + ケイ gives るいけい.

## Synonyms and antonyms

&合計 (ごうけい) means a total or adding amounts together more generally. &累積 (るいせき) emphasizes buildup and can apply to effects or problems as well as numerical quantities.

## Distinctive meaning

累計 highlights a running or accumulated total, not just the current period's value. The starting date and counting method still need to be stated. Cumulative attendance does not automatically mean that every visit was by a different person.
"""),
    "紳士": ("しんし", "1364950", [1], "gentleman", "kango",
            "noun, people, manners", ["男性", "男", "大人"], """
## Meaning

紳士 means a gentleman. It can describe a courteous, cultivated man, or serve as a respectful term for an adult man.

- その紳士は丁寧に道を教えてくれた。 (そのしんしはていねいにみちをおしえてくれた。) — The gentleman kindly gave me directions.
- 紳士服売り場は二階です。 (しんしふくうりばはにかいです。) — The menswear department is on the second floor.

紳士服 (しんしふく) means men's clothing; it does not certify the customer's manners.

## How the kanji combine

@紳 has a gentleman or dignified-person association; @士 refers to a person in this compound, not specifically a warrior. シン + シ gives しんし, with a final し rather than じ.

## Synonyms and antonyms

&男性 (だんせい) is a neutral-to-formal word for a man or male person. &男 (おとこ) is more direct. 紳士的 (しんしてき), gentlemanly or well-mannered, adds 的 to make an adjective.

## Distinctive meaning

The complimentary manner sense and the respectful adult-male label are related but not identical. The term alone does not establish wealth, aristocratic ancestry or a particular profession, and it is not a general pronoun for addressing any stranger.
"""),
    "網戸": ("あみど", "1534390", [1], "screen door; window screen", "wago",
            "noun, home", [], """
## Meaning

網戸 is a mesh screen fitted to a door or window opening. It lets air through while helping keep insects out.

- 虫が入るので、網戸を閉めてください。 (むしがはいるので、あみどをしめてください。) — Please close the screen door because insects are coming in.
- 窓の網戸に穴が開いている。 (まどのあみどにあながあいている。) — There is a hole in the window screen.

The second example explicitly concerns a window. Do not force the English word "door" into every occurrence of 網戸.

## How the kanji combine

@網 contributes net or mesh, read あみ. @戸 contributes door or panel; its native と becomes **ど** here through voicing. あみ + ど gives あみど.

## Synonyms and antonyms

&戸 (と) is a door more generally. ガラス戸 (ガラスど) is a glass door or panel, not a mesh screen.

## Distinctive meaning

A 網戸 is a practical fitting, not every loose net. Its name does not promise that rain, cold air or every tiny insect will be kept out. The screen and another window or door panel can be opened or closed separately.
"""),
    "通信網": ("つうしんもう", "1433410", [1], "communications network", "kango",
            "noun, communication", [], """
## Meaning

通信網 is a communications network: connected facilities or links used for communicating.

- 災害で通信網が被害を受けた。 (さいがいでつうしんもうがひがいをうけた。) — The communications network was damaged in the disaster.
- この地域の通信網を整備している。 (このちいきのつうしんもうをせいびしている。) — They are developing the communications network in this region.

通信網が marks the network affected; 通信網を marks the network being developed.

## How the kanji combine

@通 and @信 form 通信 (つうしん), communication. @網 adds the network idea. ツウ + シン + モウ gives つうしんもう; keep both long vowels.

## Synonyms and antonyms

交通網 (こうつうもう) is a transport network, not a communications network. Both use 網 metaphorically for connected routes or links rather than a physical fishing net.

## Distinctive meaning

通信網 is not restricted to the Internet, and the word alone does not identify a particular technology, operator or coverage area. The surrounding description supplies those details.
"""),
    "繁栄": ("はんえい", "1481670", [1], "prosperity; flourishing", "kango",
            "noun, suru-verb, intransitive, prosperity",
            ["栄える", "盛ん", "豊か", "潤う", "流行る", "儲かる"], """
## Meaning

繁栄 means prosperity or flourishing. 繁栄する is intransitive: the town, business or other thing that prospers is the subject.

- 町は観光で繁栄した。 (まちはかんこうではんえいした。) — The town prospered through tourism.
- 地域の繁栄を願っています。 (ちいきのはんえいをねがっています。) — We hope for the region's prosperity.

In the first example, で identifies the basis of prosperity. In the second, を belongs to 願う, "hope for," not a transitive use of 繁栄する.

## How the kanji combine

@繁 and @栄 both have flourishing associations, reinforcing prosperity. ハン + エイ gives はんえい.

## Synonyms and antonyms

&栄える (さかえる) is the native verb "prosper; flourish." &盛ん (さかん) is a na-adjective for vigorous or flourishing activity. &豊か (ゆたか) can describe an abundant or prosperous state.

## Distinctive meaning

Prosperity is not necessarily a statement about every resident's happiness or wealth. The word also does not name one particular financial measure. Look at what is said to flourish and which aspect the sentence describes.
"""),
    "繊維": ("せんい", "1391890", [1], "fiber", "kango",
            "noun, materials", ["糸"], """
## Meaning

繊維 means fiber: a fine strand of material, or fiber as a material category.

- この布は天然の繊維でできている。 (このぬのはてんねんのせんいでできている。) — This cloth is made from natural fibers.
- 顕微鏡で繊維の形を観察した。 (けんびきょうでせんいのかたちをかんさつした。) — We observed the shape of the fibers through a microscope.

天然の繊維 (てんねんのせんい) means natural fiber; the noun does not specify one material by itself.

## How the kanji combine

@繊 concerns fine strands and @維 also has a fiber or thread sense. セン + イ gives **せんい**: pronounce ん before the separate vowel い, not as に.

## Synonyms and antonyms

&糸 (いと) means thread or yarn. Fibers can be made into yarn through &紡績 (ぼうせき), spinning; the production relationship does not make every use of the two nouns interchangeable.

## Distinctive meaning

The dictionary also lists 線維, restricted to medical contexts in this family. Learn 繊維 for the general material examples here rather than freely replacing 繊 with 線 in every context.
"""),
    "繊細": ("せんさい", "1391930", [1, 2], "delicate; sensitive", "kango",
            "noun, na-adjective, detail, feelings",
            ["細い", "細かい", "微妙", "敏感", "神経"], """
## Meaning

繊細 describes something fine or delicate, and also a sensitive disposition or subtle perception. It is a na-adjective.

- この絵には繊細な線が使われている。 (このえにはせんさいなせんがつかわれている。) — Delicate lines are used in this picture.
- 彼女は繊細な感性を持っている。 (かのじょはせんさいなかんせいをもっている。) — She has a sensitive artistic sensibility.

Use 繊細な before a noun and 繊細です as a polite predicate. The first example concerns visual fineness; the second concerns perception.

## How the kanji combine

@繊 and @細 both have fine or slender associations. Their related meanings support delicacy: セン + サイ, せんさい.

## Synonyms and antonyms

&細い (ほそい) emphasizes slender shape, and &細かい (こまかい) fine parts or detail. &敏感 (びんかん) overlaps with sensitivity or quick response; &微妙 (びみょう) can describe a subtle distinction.

## Distinctive meaning

繊細 is not simply a synonym for weak or fragile. Sensitivity can be a strength in perception, while context may also describe vulnerability. A delicate design need not be physically easy to break.
"""),
    "罷免": ("ひめん", "1484240", [1], "dismissal from office", "kango",
            "noun, suru-verb, transitive, official-roles", ["首", "切る"], """
## Meaning

罷免 means dismissal or removal from office. It is a formal term used especially for public officials. 罷免する is transitive.

- 首相は大臣を罷免した。 (しゅしょうはだいじんをひめんした。) — The prime minister dismissed the minister.
- その大臣は罷免された。 (そのだいじんはひめんされた。) — The minister was dismissed.

In the first example, を marks the person removed. The second is passive, 罷免される, and presents the official as the person affected.

## How the kanji combine

@罷 and @免 both have removal-from-office meanings here. 免 is not being used in its tax-exemption sense. ヒ + メン gives ひめん.

## Synonyms and antonyms

免職 (めんしょく) and 解任 (かいにん) also concern removal from a job or position. &辞める (やめる) describes leaving a role; it does not by itself state that an authority dismissed the person.

## Distinctive meaning

&弾劾 (だんがい), impeachment or denunciation, is not automatically completed removal from office. Conversely, 罷免 does not specify every procedural step or prove a criminal conviction. Legal powers and procedures depend on the office and system concerned.
"""),
}

# title, visual distractors, direct exclusions, selected examples, meaning, mnemonic, notes, source-only rows
cards = {
    "糾": ("entangle; investigate", ["糸", "切", "引"], ["絡", "絞", "調", "査", "紛", "劾", "責", "批", "弾"],
        {"キュウ": ["糾弾", "紛糾"]},
        "糾 concerns twisting or tangling and investigating or calling wrongdoing to account. &糾弾 is censure; &紛糾 is a matter becoming tangled in complication or dispute. 糸 is the radical on the left.",
        "Look for 糸 beside the narrow hooked strokes and imagine threads tangling as someone tries to sort out a problem. This is a modern-shape memory cue, not an origin account.",
        "- @絡 and @絞 overlap in tangling or twisting, and @紛 in entanglement or confusion. @調 and @査 overlap in investigation, while @劾, @責, @批 and @弾 overlap in censure or blame. The complete word determines the sense.\n- @糸 is thread; @切 cutting; @引 pulling. Similar hook or thread shapes do not make those characters synonyms for investigation.\n- Kanjipedia also records あざなう, twist threads together, outside the standard-use readings. The practice examples here select キュウ.",
        {"ただ.す": ("糾す (ただす) — ascertain or investigate closely. JMdict's 糺す/糾す family is usually written in kana; [Kanjipedia](https://www.kanjipedia.jp/kotoba/0001396400) describes questioning wrongdoing. 糾 writes ただ and す remains kana. Distinguish 正す, correct/rectify, and 質す, inquire; no unrestricted spelling substitution is taught. Source-only here.", ["1610220", "1376630", "1320660"])}),
    "紋": ("pattern; family crest", ["父", "六", "大"], ["文", "柄", "模", "章"],
        {"モン": ["指紋", "家紋"]},
        "紋 concerns a pattern or emblem. &指紋 is a fingerprint and &家紋 a family crest. 糸 is the radical on the left.",
        "Find 糸 beside 文 and imagine a patterned thread marking a piece of cloth. This is a memory image based on the modern shape, not an etymology.",
        "- @柄, @模 and @文 have pattern associations, and @章 an emblem association. Their other meanings do not become general meanings of 紋.\n- @紅 concerns red, and @終 ending; each shares 糸 but has a different right side.\n- Kanjipedia also lists ブン and あや outside standard-use readings. Those are recognition information, not alternative pronunciations to insert into 指紋 or 家紋.\n- The noun 紋 (もん) has 文 as another dictionary spelling, but that is not the existing sentence word &文 (ぶん). A matching written character alone does not identify a word.",
        {}),
    "紛": ("tangle; confusion", ["力", "八", "父"], ["乱", "混", "迷", "惑", "雑"],
        {"フン": ["紛糾", "紛失"], "まぎ.れる": ["紛れる"],
         "まぎ.らす": ["紛らす"], "まぎ.らわしい": ["紛らわしい"]},
        "紛 concerns disorder, things becoming hard to distinguish, and distraction. &紛失 names loss; the native forms below distinguish becoming mixed in, distracting attention, and being confusing. 糸 is the left radical.",
        "Notice 糸 beside 分 and picture separate strands getting mixed together. This is a modern memory cue, not a claim about historical formation.",
        "- @乱, @混, @迷, @惑 and @雑 overlap in disorder, mixing or confusion. @糸 means thread, @級 a class or grade, and @切 cutting.\n- &紛れる is intransitive; &紛らす is transitive; &紛らわしい is an i-adjective. Similar beginnings do not make their endings interchangeable.\n- Kanjipedia additionally records みだれる, まがう and まぐれ. The luck word 紛れ (まぐれ), usually kana, is a different reading and family from the suffix まぎれ below.",
        {
            "-まぎ.れ": ("紛れ (まぎれ) has a suffix use for being carried along by a strong feeling, as in 苦し紛れ (くるしまぎれ), out of desperation. This is not the separate luck word まぐれ. The leading dash marks attachment after another element. Source-only here.", ["1640840", "1685060", "1611590"]),
            "まぎ.らわす": ("紛らわす (まぎらわす) — distract or relieve a feeling; a separate related verb beside &紛らす. 紛 writes まぎ and らわす stays in kana. It is recognized, not declared rare or incorrect because it is outside this card's practice selection.", ["1505000"]),
        }),
    "紡": ("spin thread", ["糸", "級", "終"], ["績"],
        {"ボウ": ["紡績"], "つむ.ぐ": ["紡ぐ"]},
        "紡 concerns spinning fibers into thread or yarn. &紡ぐ also has a figurative word-shaping use; &紡績 names textile spinning. 糸 is the radical on the left.",
        "Find 糸 beside 方 and imagine fibers being directed into a thread. This is a modern-shape memory aid, not a historical or phonetic explanation.",
        "- @績 shares the spinning sense in 紡績, even though its headline concerns achievements in other compounds.\n- @糸 means thread, @級 class or grade, and @終 ending. They share thread-related shapes but do not all mean the spinning operation.\n- Kanjipedia additionally lists ホウ outside standard-use readings. Use ボウ in 紡績, not an arbitrary substitution based on 方.",
        {}),
    "累": ("accumulate; involve in trouble", ["細", "田", "糸"], ["積", "重", "蓄", "煩", "絡", "縛"],
        {"ルイ": ["累積", "累計"]},
        "累 concerns accumulation or successive piling up. It also has connection, involvement and trouble-related senses. &累積 and &累計 introduce the accumulation branch. 糸 is the lower radical.",
        "See 田 above 糸 and imagine adding one layer after another to a bundle. This is a modern-shape mnemonic, not a claim that rice fields explain the character's history.",
        "- @積, @重 and @蓄 overlap in accumulation. @煩 overlaps trouble, and @絡 and @縛 connecting or binding.\n- @細 places 糸 beside 田, rather than beneath it. @田 is the field shape; @糸 is thread.\n- Kanjipedia also records しばる, かさねる, かさなる, しきりに and わずらわす outside standard-use readings. The frozen metadata has no kun row; these are recognition information, not new practice questions.",
        {}),
    "紳": ("gentleman; formal sash", ["糸", "細", "紅"], ["帯", "士"],
        {"シン": ["紳士"]},
        "紳 has a gentleman or dignified-person association, familiar in &紳士. Kanjipedia also records a broad ceremonial sash worn by ancient high officials. 糸 is the radical on the left.",
        "Find 糸 beside 申 and imagine straightening a broad sash before a formal occasion. This is a visual memory cue, not a reconstruction of historical forms.",
        "- @帯 overlaps in belt or sash meaning. @士 contributes a person association in 紳士; this word is not a claim that every gentleman is a warrior or licensed professional.\n- @糸 means thread, @細 slender or fine, and @紅 red. Their shared thread radical does not supply the gentleman meaning.\n- Kanjipedia records おおおび for the broad sash outside standard-use readings. The frozen metadata has no kun reading, and practice selects シン.\n- In 紳士服 (しんしふく), men's clothing, 紳士 is a respectful category label, not a test of the wearer's manners.",
        {}),
    "網": ("net; network", ["日", "月", "口"], [],
        {"モウ": ["通信網"], "あみ": ["網戸"]},
        "網 concerns a net or mesh and, figuratively, a network. &網戸 is a mesh screen for a door or window; &通信網 is a communications network. 糸 is the left radical.",
        "Notice the thread-shaped left side beside the enclosed right side and imagine mesh stretched across a frame. This is a modern memory cue, not an origin claim.",
        "- @糸 is thread, @細 slender or fine, and @終 ending. A shared thread radical does not mean that each character names a net.\n- The standalone net noun is 網 (あみ). Bound ～網 (もう) helps form network names such as 通信網; it is not the adverb &もう, already or no longer.\n- Kanjipedia additionally records ボウ outside standard-use readings. The linked words use モウ and あみ as shown.",
        {}),
    "繁": ("flourish; abundant activity", ["毎", "終", "緑"], ["栄", "盛", "旺", "茂", "豊", "密", "忙", "煩"],
        {"ハン": ["繁栄"]},
        "繁 concerns abundant growth, flourishing, or a great deal of activity. &繁栄 teaches prosperity. 糸 is the lower radical.",
        "Find 糸 below the upper moving, crowded-looking strokes and imagine many threads multiplying. This is a modern-shape mnemonic, not an account of the character's origin.",
        "- @栄, @盛 and @旺 overlap in flourishing; @茂, @豊 and @密 in abundant or dense growth. @忙 and @煩 overlap in busyness or troublesome activity.\n- @毎 means every or each; @終 ending; @緑 green. Compare the position of 糸 rather than assuming a shared meaning.\n- 繁雑 (はんざつ) is a recognized spelling of &煩雑, not a different word or a proven rare form. The existing article keeps its primary spelling.\n- Kanjipedia also records わずらわしい outside standard-use readings; this does not change the frozen inventory or selected ハン practice.",
        {
            "しげ.る": ("繁る (しげる) — grow thickly or be in full leaf, an intransitive verb; see &茂る for the same family. 繁 writes しげ and る stays in kana. This spelling is not marked rare in the pinned entry. Recognition only here.", ["1533740"]),
            "しげ.く": ("繁く (しげく) — frequently, an adverb usually written in kana. It is not the different reading しきり. 繁 writes しげ and く remains kana. Source-only here.", ["2765890"]),
        }),
    "繊": ("fine thread; delicate", ["来", "東", "車"], ["糸", "維", "細", "薄", "微", "小"],
        {"セン": ["繊維", "繊細"]},
        "繊 concerns fine strands and delicacy. &繊維 is fiber; &繊細 describes physical fineness or sensitive perception. 糸 is the radical on the left.",
        "Notice 糸 beside the densely packed right-hand strokes and imagine a very fine strand running through them. This is a modern-shape mnemonic, not a historical explanation.",
        "- @糸 and @維 overlap in thread or fiber, @細 and @薄 in thinness, and @微 and @小 in smallness or fineness. These are contextual overlaps, not unrestricted adjective substitutions.\n- @紙 means paper, @級 a class or grade, and @終 ending. Compare their right sides with the dense right side of 繊.\n- Kanjipedia additionally lists チン and the native forms ほそい, ちいさい and しなやか outside standard-use readings. The frozen metadata selects セン only.",
        {}),
    "罷": ("dismiss; discontinue", ["罪", "置", "署"], ["免", "辞", "止", "停", "休", "疲", "撤", "廃", "絶", "切"],
        {"ヒ": ["罷免"]},
        "罷 concerns stopping or leaving an activity and removing someone from a position. &罷免 is dismissal from office. The dictionary also records a tiredness sense. The radical 网 appears in its flattened top form, 罒.",
        "See 罒 above 能 and imagine a task being brought to an end. This is a modern-shape memory aid, not a claim that the components historically meant stopping work.",
        "- @免 overlaps dismissal or release, @辞 resigning, @止 and @停 stopping, @休 resting, @疲 tiredness, and @撤 withdrawal or removal. @廃, @絶 and @切 also have discontinuing or cutting-off associations.\n- @罪 means crime or guilt, @置 putting or placing, and @署 a signature or office. Their shared top shape does not establish the same meaning.\n- 罷める is a recognized spelling in the job-leaving &辞める family, not a universal spelling for stopping every activity. Rare 罷む (やむ) belongs to the separate &止む family; やむ and やめる are different verbs.\n- Kanjipedia also lists つかれる and まかる outside standard-use readings. Its independent verb 罷る (まかる), withdrawing or going, is distinct from the bound prefix row below.",
        {
            "まか.り-": ("罷り (まかり-) — a bound prefix with emphatic and, in an older use, humble force. In 罷り通る (まかりとおる), the whole verb means to be tolerated or allowed to pass. The trailing dash marks attachment before another element, not a pronounced sound. Source-only here.", ["1484220", "1849240"]),
            "や.める": ("罷める (やめる) — resign or leave a job, the same family as &辞める. 罷 writes や and める stays in kana. The pinned entry does not mark this spelling rare; recognition only here, not a replacement for every 止める.", ["1318950", "1310680"]),
        }),
}

OPTION_NOTES = {
    "紋": "Compare the spread or crossing strokes of @父 (father), @六 (six) and @大 (big). None has the complete 糸-plus-文 structure of 紋.",
    "紛": "The right side is 分, with spreading strokes above a blade-like part. @八 (eight) has only the spreading pair; @力 (power) has a crossing stroke and hook; @父 (father) has a different crossed arrangement. None means confusion.",
    "網": "Compare simple boxed shapes: @日 (sun/day) has one inner bar, @月 (moon/month) two inner strokes, and @口 (mouth) no inner bar. None has the thread side and enclosed right section of 網.",
    "繊": "Compare the central crossing strokes of @来 (come), @東 (east) and @車 (vehicle). None has the 糸 side or the full right-hand structure of 繊; these are shape comparisons, not shared meanings.",
}
for character, note in OPTION_NOTES.items():
    definition = list(cards[character])
    definition[6] += "\n- " + note
    cards[character] = tuple(definition)
