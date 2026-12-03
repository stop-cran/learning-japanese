"""Off-runtime B191 definitions; source reconciliation and reviews are pending."""
BASE = "6fd342011be8a034e9b1c9a480bea3cce22d4534"
MEMBERS = list("褒襟襲覇訂託訟詐詔詠")
WEBLIO_WORDS = {"世襲", "詐称", "詠む"}
ADDITIONAL_IDS = {}
ADDITIONAL_FORMS = {
    "comparisons": ["賞", "賞品", "賞金", "ボーナス", "カラー", "首", "心", "胸",
                    "気持ち", "感情", "衷心", "攻撃", "攻める", "討つ", "相続",
                    "遺産", "引き受ける", "訪問", "訪ねる", "征服",
                    "支配", "優勝", "勝ち", "勝つ", "獲得", "修正", "改正",
                    "直す", "改める", "矯正", "変更", "委嘱", "依頼", "任せる",
                    "預ける", "伝える", "表す", "表現", "述べる", "口実",
                    "裁判", "訴える", "だます", "欺く", "嘘", "勅令", "命令",
                    "読む", "歌う", "詩"],
}
REUSES = {
    "ほめる": {"spelling": "褒める", "entryId": "1603550", "senses": [1],
               "senseNumber": 1, "rare": False, "recognitionOnly": False,
               "supportGloss": "praise; compliment"},
    "言付ける": {"spelling": "託ける", "entryId": "1593330", "senses": [1],
                 "senseNumber": 1, "rare": False, "recognitionOnly": True,
                 "supportGloss": "send through someone (alternate spelling for recognition)"},
    "歌う": {"spelling": "詠う", "entryId": "1588120", "senses": [1, 2],
             "senseNumber": 2, "rare": False, "recognitionOnly": True,
             "supportGloss": "sing; express or recite poetically (alternate spelling for recognition)"},
}
COMMON_EXTRA = {"褒": ["ほめる"], "託": ["言付ける"], "詠": ["歌う"]}
SUPPORT_SPELLINGS = {}
SUPPORT_SENSES = {("詠", "歌う"): [2]}
RARE_SUPPORT_SPELLINGS = set()
PRIORITY_EXCEPTIONS = {}
ROW_DISPLAY = {}
ROW_NOTES = {
    ("褒", "ほ.める"): "褒 writes ほ; める remains kana. The linked kana article preserves its existing identity.",
    ("襲", "おそ.う"): "襲 writes おそ; う is the dictionary-form ending.",
    ("託", "タク"): "In 託す, タク supplies たく and す completes a godan verb.",
    ("詔", "みことのり"): "詔 writes the whole native noun みことのり, with no trailing kana.",
    ("詠", "よ.む"): "詠 writes よ; む is the dictionary-form ending.",
}
CARD_EXTRA_FORMS = {
    "褒": ["褒める", "褒美", "ご褒美", "褒章", "褒賞"],
    "襟": ["襟", "胸襟"],
    "襲": ["襲う", "世襲", "襲", "重ね", "継ぐ", "襲ぐ"],
    "覇": ["覇", "制覇", "旗頭"],
    "訂": ["改訂", "訂正", "訂す", "改定"],
    "託": ["託す", "委託", "託する", "託ける", "託つける", "託つ", "言付ける"],
    "訟": ["訴訟", "訴える"],
    "詐": ["詐欺", "詐称", "詐る", "偽る"],
    "詔": ["詔", "詔書", "勅令"],
    "詠": ["詠む", "詠う", "歌う", "朗詠", "朗読", "読む"],
}
WORD_EXTRA_FORMS = {
    "褒美": ["ご褒美", "褒賞", "褒章"],
    "襟": ["襟"],
    "胸襟": ["胸襟"],
    "襲う": ["襲う"],
    "世襲": ["世襲", "相続", "遺産"],
    "制覇": ["制覇", "優勝", "勝つ"],
    "改訂": ["改訂", "改定", "訂正"],
    "訂正": ["訂正", "改訂"],
    "託す": ["託す", "託する", "託ける", "言付ける"],
    "委託": ["委託", "委嘱", "依頼"],
    "訴訟": ["訴訟", "訴える", "裁判"],
    "詐欺": ["詐欺", "だます", "欺く"],
    "詐称": ["詐称", "嘘", "詐欺"],
    "詔": ["詔", "詔書", "勅令"],
    "詔書": ["詔書", "詔", "勅令"],
    "詠む": ["詠む", "読む", "歌う", "詠う"],
    "朗詠": ["朗詠", "朗読", "詠む", "歌う"],
}
ORIGINS = {
    "褒": ("phonetic-compound", None,
           "Kanjipedia traces 褒 to @衣 and an older sound element whose changed form includes @保. Its account starts with a garment meaning and describes praise as a borrowed use. The modern 保-like shape is not by itself the complete historical sound element."),
    "襟": ("phonetic-compound", "禁",
           "Kanjipedia analyzes 襟 as @衣, the clothing element, plus @禁 supplying sound. The components do not mean that a collar is forbidden clothing."),
    "襲": ("phonetic-compound", None,
           "Kanjipedia describes @衣 with an older double-dragon sound element, later shortened to 龍 (りゅう, dragon). Its account connects garments with layering or covering and later attack. A dragon attacking somebody is not the documented origin."),
    "覇": ("phonetic-compound", None,
           "Kanjipedia traces an older form to @月 and a historical sound element, first associated with moonlight and later borrowed for leadership. Modern 覇 is a later variant. Do not derive political power from the separate meanings of the visible modern parts."),
    "訂": ("phonetic-compound", "丁",
           "Kanjipedia analyzes 訂 as @言, the language element, and @丁 supplying sound, in an account of assessment and correction."),
    "託": ("phonetic-compound", "乇",
           "Kanjipedia analyzes 託 as @言 plus the sound element 乇, connected with relying on or entrusting to somebody. The right-hand part is 乇, not @毛."),
    "訟": ("phonetic-compound", "公",
           "Kanjipedia analyzes 訟 as @言 plus @公 through a historical sound relationship, connected with dispute. This is not a literal rule that public speech is litigation."),
    "詐": ("phonetic-compound", "乍",
           "Kanjipedia analyzes 詐 as @言 plus 乍 supplying sound, with the meaning of deceiving. Treat the speech association as part of this sourced formation, not proof that every spoken mistake is fraud."),
    "詔": ("compound, phonetic-compound", "召",
           "Kanjipedia gives a semantic-and-phonetic account with @言 and @召, connected with telling or announcing. The established imperial-pronouncement meaning is more specific than ordinary conversation."),
    "詠": ("compound, phonetic-compound", "永",
           "Kanjipedia gives a semantic-and-phonetic account with @言 and @永, connecting a sustained voice with chanting. It is not a historical claim that poems last forever."),
}

# reading, entry, selected senses, title, type, tags, direct exclusions, body
words = {
    "褒美": ("ほうび", "1518050", [1], "reward; prize", "kango", "noun, achievement",
            ["賞", "賞品", "賞金", "ボーナス"], """
## Meaning

褒美 is a reward or prize given in recognition of something. It can be money or an object. 褒美をあげる means to give a reward; 褒美をもらう means to receive one.

- 子どもに褒美として本をあげた。 (こどもにほうびとしてほんをあげた。) — I gave the child a book as a reward.
- 仕事を終えた自分へのご褒美に、ケーキを買った。 (しごとをおえたじぶんへのごほうびに、ケーキをかった。) — I bought a cake as a treat for myself after finishing the work.

The second example uses ご褒美 (ごほうび), a recorded polite form that can also mean a treat. The reward need not come from somebody else.

## How the kanji combine

@褒 contributes praise. Kanjipedia explains @美 through a praising meaning here too, rather than as a description of a beautiful object. The related meanings reinforce recognition or reward: ホウ + ビ, ほうび.

## Synonyms and antonyms

&賞 (しょう) is a prize or award; &賞品 (しょうひん) specifies a prize item and &賞金 (しょうきん) prize money. &ほめる is the verb for praising: praise need not involve giving anything.

## Distinctive meaning

Giving a child a reward and presenting an adult with a formal award are different social settings. Do not assume that 褒美 is a neutral label for every gift or every payment. &ボーナス emphasizes an extra benefit; a workplace bonus and a personal reward can overlap without being identical categories.
"""),
    "襟": ("えり", "1588750", [1, 2], "collar; lapel", "wago", "noun, clothing",
           ["カラー", "首"], """
## Meaning

襟 names the collar, lapel or neck part of a garment. Learn 襟を正す (えりをただす), "straighten one's collar," first as an action involving clothing.

- シャツの襟が汚れている。 (シャツのえりがよごれている。) — The shirt's collar is dirty.
- 面接の前に襟を正した。 (めんせつのまえにえりをただした。) — I straightened my collar before the interview.

The noun does not conjugate. の links the shirt to its collar in the first example.

## How the kanji combine

@襟 writes the whole native noun えり. Its clothing side is 衤, the side form of 衣. Do not replace えり with キン when reading this standalone clothing word; キン appears in compounds such as &胸襟 (きょうきん).

## Synonyms and antonyms

&カラー has a separate collar sense as well as color and character senses. &首 (くび) is the general neck word. 襟 is not an absolute clothing-only category: dictionaries also record the nape or scruff of the neck.

## Distinctive meaning

JMdict also lists 衿 and 領 for えり. These spellings do not turn every use of 領 in another word into a collar. Keep this noun separate from the inner-heart meaning in 胸襟; the meanings and readings belong to their particular words.
"""),
    "胸襟": ("きょうきん", "1237860", [1], "inner thoughts; feelings", "kango",
             "noun, feelings", ["心", "胸", "気持ち", "感情", "衷心"], """
## Meaning

胸襟 means one's inner heart, thoughts or feelings. Learn it through **胸襟を開く** (きょうきんをひらく), an established expression for opening up or confiding.

- 二人は胸襟を開いて話し合った。 (ふたりはきょうきんをひらいてはなしあった。) — The two spoke openly with each other.
- 互いに胸襟を開くことが大切だ。 (たがいにきょうきんをひらくことがたいせつだ。) — It is important to open up to one another.

を marks 胸襟 as the object of 開く. Here opening up concerns what people share, not a medical procedure or an instruction to unbutton a shirt.

## How the kanji combine

@胸 supplies the chest or inner-heart association. @襟 also has an inner-heart meaning, documented by Kanjipedia for this compound. The related meanings reinforce each other. キョウ + キン gives きょうきん, with a long きょう.

## Synonyms and antonyms

&心 (こころ) is broader heart or mind; &気持ち (きもち) names feelings or a state of mind. &衷心 (ちゅうしん) occurs in expressions of sincere inner feeling. These comparisons do not license swapping any of the nouns into 胸襟を開く.

## Distinctive meaning

The standalone clothing noun &襟 (えり) and this compound use different readings and senses. A person who opens up may share worries, intentions or other thoughts; 胸襟 does not specify a particular emotion.
"""),
    "襲う": ("おそう", "1333330", [1, 2, 3], "attack; assail", "wago",
             "godan-verb, transitive, events",
             ["攻める", "攻撃", "討つ", "相続", "引き受ける", "訪問", "訪ねる"], """
## Meaning

襲う means to attack, assail or strike. The thing or person affected takes を. The attacker need not be human: a storm or a strong feeling can also 襲う.

- 大きな台風が町を襲った。 (おおきなたいふうがまちをおそった。) — A large typhoon struck the town.
- 突然、強い眠気に襲われた。 (とつぜん、つよいねむけにおそわれた。) — I was suddenly overcome by strong drowsiness.

The second example is passive: 襲われる, "be assailed," with に naming what comes over the speaker. This godan verb has the forms 襲います, 襲わない, 襲って and 襲った.

## How the kanji combine

@襲 writes おそ; う is the dictionary-form ending. There is one native verb, not a compound read with シュウ. The doubled consonant in おそった comes from inflecting the final う.

## Synonyms and antonyms

&攻める (せめる) and &攻撃 (こうげき) overlap in attacking. &討つ (うつ) also has attack and defeat uses. 襲う does not by itself establish that an attack succeeded.

## Distinctive meaning

The complete dictionary family also records succeeding someone in a post or role and making a sudden visit. Those are separate uses, not grounds for interpreting the typhoon example as inheritance. The related compound &世襲 (せしゅう) concerns hereditary succession.
"""),
    "世襲": ("せしゅう", "1374080", [1], "hereditary succession", "kango",
             "noun, suru-verb, family, history", ["相続", "遺産"], """
## Meaning

世襲 is hereditary succession: a position, status, occupation or property passing through successive descendants. It is useful when the family line matters, not just when one person replaces another at work.

- その地位は世襲だった。 (そのちいはせしゅうだった。) — That position was hereditary.
- 彼は父の爵位を世襲した。 (かれはちちのしゃくいをせしゅうした。) — He inherited his father's title of nobility.

世襲する is transitive: the inherited position or title takes を. 爵位 (しゃくい) means a title or rank of nobility.

## How the kanji combine

@世 contributes generations and @襲 succeeding to something. The combination concerns succession across generations: セ + シュウ, せしゅう. The attack meaning of 襲う is not the meaning used here.

## Synonyms and antonyms

&相続 (そうぞく) also concerns inheritance or succession; it need not describe a repeating hereditary system. &遺産 (いさん) names an inheritance or legacy, rather than the process itself. The distinction is a useful focus, not a rule that their English translations never overlap.

## Distinctive meaning

Do not treat the English gloss "heredity" as a lesson about inherited biological traits. These examples concern a social position. Digital Daijisen also records **せいしゅう** for the same written word; it is a recognized alternative, not a misspelling. This card uses せしゅう.
"""),
    "制覇": ("せいは", "1374930", [1, 2], "conquest; championship victory", "kango",
             "noun, suru-verb, competition",
             ["征服", "支配", "優勝", "勝ち", "勝つ", "獲得"], """
## Meaning

制覇 concerns gaining supremacy or control, and also winning a championship. 制覇する is transitive: the territory or competition conquered takes を.

- その勢力は地域全体を制覇した。 (そのせいりょくはちいきぜんたいをせいはした。) — That power gained control over the entire region.
- 私たちのチームは全国大会を制覇した。 (わたしたちのチームはぜんこくたいかいをせいはした。) — Our team won the national championship.

The first example concerns control; the second concerns taking the top competitive result. The sports use does not imply military force.

## How the kanji combine

@制 contributes controlling or bringing under control, and @覇 supremacy or championship. Their related meanings combine in gaining the leading position. セイ + ハ gives せいは.

## Synonyms and antonyms

&征服 (せいふく) overlaps in conquest, and &支配 (しはい) in control. &優勝 (ゆうしょう) is championship victory. Notice the grammar: 大会を制覇する but 大会で優勝する.

## Distinctive meaning

&勝つ (かつ) can describe winning one match; 制覇 in the championship sense emphasizes the overall title. A victory does not tell you how many rounds were played or how long dominance lasts. These words overlap without sharing every particle pattern.
"""),
    "改訂": ("かいてい", "1201060", [1], "revision of a text", "kango",
             "noun, suru-verb, writing", ["訂正", "修正", "改正", "変更", "改める", "直す"], """
## Meaning

改訂 is revising a written work or document. 改訂する takes the text being revised with を. The revision can update content as well as correct mistakes.

- 新しい資料を加えて、教科書を改訂した。 (あたらしいしりょうをくわえて、きょうかしょをかいていした。) — We revised the textbook by adding new material.
- この辞典の改訂版を買った。 (このじてんのかいていばんをかった。) — I bought the revised edition of this dictionary.

改訂版 (かいていばん) is a revised edition. In the second sentence, 買った describes buying it, not doing the revision.

## How the kanji combine

@改 contributes revising or changing, and @訂 correcting. Their related meanings reinforce revision of a text. カイ + テイ gives かいてい.

## Synonyms and antonyms

&訂正 (ていせい) focuses on correcting an error. &修正 (しゅうせい) is broader adjustment or correction. &改正 (かいせい) is useful for amending rules or laws. These are usage tendencies, not completely separate boxes.

## Distinctive meaning

改定 is also read かいてい, but concerns revising arrangements or established provisions, such as fees or rules. Do not choose 改訂 merely from the sound: the text-revision focus matters. Nor does "revised edition" prove that every part of a book has changed.
"""),
    "訂正": ("ていせい", "1436710", [1], "correction; amendment", "kango",
             "noun, suru-verb, writing",
             ["修正", "改正", "変更", "改める", "直す", "矯正"], """
## Meaning

訂正 is correcting an error, particularly in written or stated information. 訂正する is transitive: the mistaken information or statement takes を.

- 書類の日付を訂正した。 (しょるいのひづけをていせいした。) — I corrected the date on the document.
- 先ほどの発言を訂正します。 (さきほどのはつげんをていせいします。) — I would like to correct what I said earlier.

The second example concerns a spoken statement, so 訂正 is not limited to printing errors. 訂正を求める (ていせいをもとめる) means to request a correction.

## How the kanji combine

@訂 contributes correction and @正 putting something right. The related meanings reinforce correcting an error. Read テイ + セイ, ていせい; both written い sounds belong in the reading.

## Synonyms and antonyms

&修正 (しゅうせい) can adjust a plan or image without identifying a factual mistake. &改訂 (かいてい) focuses on revising a text. &直す (なおす) is a broader everyday verb for fixing or correcting.

## Distinctive meaning

Use the surrounding object to understand what is being corrected. 訂正する does not by itself mean repairing a broken machine or straightening teeth; &矯正 (きょうせい) is useful for the latter kind of correction. The comparison does not make the broad English label "correction" unambiguous in every setting.
"""),
    "託す": ("たくす", "1610210", [1, 2, 3, 4], "entrust; express through", "kango",
             "godan-verb, transitive, responsibility",
             ["委託", "委嘱", "任せる", "預ける", "言付ける", "伝える",
              "表す", "表現", "述べる", "依頼", "口実", "送る"], """
## Meaning

託す means to entrust something to somebody. It can also describe sending a message through someone or expressing feelings through another form. The entrusted thing or feeling takes を; に marks the recipient or the form carrying it.

- 友人に手紙を託した。 (ゆうじんにてがみをたくした。) — I entrusted a letter to a friend for delivery.
- 感謝の気持ちを歌に託した。 (かんしゃのきもちをうたにたくした。) — I expressed my gratitude through a song.

The friend carries the letter in the first example; the song carries the feeling in the second. 託す is a godan verb: 託します, 託さない, 託して, 託した.

## How the kanji combine

@託 uses the on reading タク, たく, and す completes the verb. This is an on-based verb, not a two-character compound. The separately recorded verb 託する (たくする) does not make 託す an ichidan verb or change its forms to 託しない.

## Synonyms and antonyms

&任せる (まかせる) and &預ける (あずける) overlap in entrusting. &言付ける (ことづける) covers sending word or an item through someone. &表す (あらわす) and &表現 (ひょうげん) overlap with the expression sense; their usual patterns need not use the same particles.

## Distinctive meaning

The dictionary also records using something as a pretext, a separate branch related to &口実 (こうじつ). Do not assume that every 託す sentence describes genuine trust. 託ける can instead be かこつける or ことづける in separate dictionary entries; neither is the reading of 託す.
"""),
    "委託": ("いたく", "1156160", [1], "entrusting; consignment", "kango",
             "noun, suru-verb, work", ["委嘱", "依頼", "任せる", "預ける"], """
## Meaning

委託 is entrusting work or goods to someone to handle. It can mean commissioning a task or placing goods on consignment. 委託する uses **person or organization に + task or goods を**.

- 会社は調査を専門機関に委託した。 (かいしゃはちょうさをせんもんきかんにいたくした。) — The company commissioned a specialist organization to carry out the investigation.
- この店に作品の販売を委託している。 (このみせにさくひんのはんばいをいたくしている。) — I have entrusted this shop with selling my work.

The second sentence entrusts the selling task to the shop; it does not say that the shop bought the work.

## How the kanji combine

@委 and @託 both contribute entrusting or leaving a matter to another person. Their related meanings reinforce delegation: イ + タク, いたく.

## Synonyms and antonyms

&委嘱 (いしょく) also concerns commissioning or entrusting a task or role. &依頼 (いらい) is a request or commission. &託す (たくす) is the related verb; these words overlap without making every request a consignment arrangement.

## Distinctive meaning

Learn the roles rather than assuming a particular legal contract from the word alone. 委託 does not state the fee, duration or ownership conditions. The dictionary also records the rare spelling 委托; this card uses 委託.
"""),
    "訴訟": ("そしょう", "1397740", [1], "lawsuit; litigation", "kango",
             "noun, law", ["訴える", "裁判"], """
## Meaning

訴訟 names a lawsuit or litigation. A useful starting pattern is **訴訟を起こす** (そしょうをおこす), "bring a lawsuit," with に対して (にたいして) introducing the party sued.

- 会社に対して訴訟を起こした。 (かいしゃにたいしてそしょうをおこした。) — We brought a lawsuit against the company.
- その訴訟はまだ続いている。 (そのそしょうはまだつづいている。) — That litigation is still ongoing.

In the first example, 訴訟 is the object of 起こす. In the second, it is the ongoing process being described.

## How the kanji combine

@訴 contributes bringing an appeal or complaint, and @訟 suing or disputing. Their related meanings reinforce the legal-dispute sense. ソ + ショウ gives そしょう, with a long final しょう.

## Synonyms and antonyms

&訴える (うったえる) can mean suing someone: 会社を訴える, "sue the company." It also has nonlegal complaint and appeal uses. &裁判 (さいばん) concerns a trial or judicial judgment; the words overlap in legal settings without naming exactly the same aspect.

## Distinctive meaning

The existence of a lawsuit does not establish that either side has won or that a crime has occurred. Keep the process separate from its outcome. JMdict also lists 訴訟する as intransitive: the party sued is not its direct を object. Do not transfer the 会社を pattern from 訴える to 訴訟する.
"""),
    "詐欺": ("さぎ", "1291690", [1, 2], "fraud; scam", "kango",
             "noun, deception", ["だます", "欺く"], """
## Meaning

詐欺 is fraud, a swindle or a scam. Start with the noun patterns 詐欺に遭う (さぎにあう), "fall victim to a scam," and 詐欺の被害 (さぎのひがい), "harm caused by fraud."

- そのメールは詐欺だった。 (そのメールはさぎだった。) — That email was a scam.
- 詐欺に遭わないように注意している。 (さぎにあわないようにちゅういしている。) — I am being careful not to fall victim to a scam.

The second example expresses a precaution, not a guarantee of safety or a report that fraud has already occurred.

## How the kanji combine

@詐 and @欺 both concern deceiving. Their related meanings reinforce the dishonest-trick sense. サ + ギ gives さぎ; the second character is ギ, not キ.

## Synonyms and antonyms

&だます and &欺く (あざむく) are verbs for deceiving someone. &詐称 (さしょう) focuses on falsely representing a name, age, status or other information; fraud can involve such a claim without being limited to it.

## Distinctive meaning

JMdict marks a separate colloquial use in expressions such as 行く行く詐欺 (いくいくさぎ): repeatedly saying one will go but not doing so. This is not automatically a legal accusation. Do not infer the legal elements of fraud from the vocabulary alone, or treat 詐欺 as an unrestricted する-verb.
"""),
    "詐称": ("さしょう", "1291720", [1], "false claim; misrepresentation", "kango",
             "noun, suru-verb, deception", ["嘘", "だます", "欺く"], """
## Meaning

詐称 is falsely stating or claiming information about a person, such as their name, age or background. 詐称する is transitive: the information misrepresented takes を.

- 彼は自分の年齢を詐称していた。 (かれはじぶんのねんれいをさしょうしていた。) — He had been misrepresenting his age.
- 履歴書で学歴を詐称してはいけない。 (りれきしょでがくれきをさしょうしてはいけない。) — You must not misrepresent your educational background on a resume.

The second example uses てはいけない to prohibit the action; it does not say that the reader has done it.

## How the kanji combine

@詐 contributes falsely or deceptively, and @称 naming or claiming. 詐 qualifies the claim: claiming something falsely. サ + ショウ gives さしょう, with a long しょう.

## Synonyms and antonyms

&嘘 (うそ) is a broader lie or falsehood. &詐欺 (さぎ) is fraud or a scam. A false claim can be part of a scam, but the words do not describe every situation in the same way.

## Distinctive meaning

Using an assumed name does not by itself establish deceptive misrepresentation. Context matters: a pen name and a false claim about one's qualifications are different situations. The noun names the misrepresentation, not an automatic legal verdict.
"""),
    "詔": ("みことのり", "1604470", [1], "imperial pronouncement; edict", "wago",
           "noun, history, government", ["詔書", "勅令", "命令"], """
## Meaning

詔 is an emperor's pronouncement or imperial edict. Learn みことのり as the whole word, especially when reading historical or governmental material.

- 歴史の授業で、その詔について学んだ。 (れきしのじゅぎょうで、そのみことのりについてまなんだ。) — We learned about that imperial edict in history class.
- この詔は、いつ出されたのですか。 (このみことのりは、いつだされたのですか。) — When was this imperial edict issued?

出された is passive, "was issued." The examples do not identify a particular historical document.

## How the kanji combine

@詔 writes the entire native noun みことのり. There is no kana ending to remove and no two-character compound to split. The on reading ショウ appears in &詔書 (しょうしょ).

## Synonyms and antonyms

&詔書 is the official written document containing an imperial pronouncement. &勅令 (ちょくれい) also concerns an imperial edict and has a particular historical legal use. &命令 (めいれい) is the broader order or command word.

## Distinctive meaning

Do not replace an ordinary teacher's or supervisor's instruction with 詔. JMdict also recognizes **しょう** for the written 詔. In the same family, **ちょく** is restricted to the spelling 勅; it is not another reading to assign to 詔. The document comparison does not mean that every 詔 is only spoken.
"""),
    "詔書": ("しょうしょ", "1351710", [1], "written imperial edict", "kango",
             "noun, history, government", ["勅令", "命令"], """
## Meaning

詔書 is an official written document recording and promulgating an emperor's words. It brings the document itself into focus.

- 資料館で詔書の写しを見た。 (しりょうかんでしょうしょのうつしをみた。) — I saw a copy of an imperial edict at the archive.
- 展示されていた詔書の内容を調べた。 (てんじされていたしょうしょのないようをしらべた。) — I researched the contents of the imperial edict on display.

の connects the document with its copy or contents. These are original examples, not quotations from a named edict.

## How the kanji combine

@詔 contributes the imperial pronouncement and @書 a written document. 詔 specifies the kind of document: ショウ + ショ, しょうしょ. Keep the first syllable long and the second しょ short.

## Synonyms and antonyms

&詔 (みことのり) names the imperial pronouncement; &勅令 (ちょくれい) also has an imperial-edict meaning. Their English translations overlap, so a different spelling does not by itself supply a different English answer.

## Distinctive meaning

The written-document focus does not mean that every official document is a 詔書, or that every 詔書 must be a remote historical artifact. The word alone does not establish the legal force of a particular document.
"""),
    "詠む": ("よむ", "1174820", [1, 2], "compose or recite poetry", "wago",
             "godan-verb, transitive, literature", ["読む", "歌う", "朗詠"], """
## Meaning

詠む means composing poetry or using something as a poem's theme. It also has a reciting or chanting sense. The sentence must tell you whether the person creates the poem or gives it voice.

- 春の景色を短歌に詠んだ。 (はるのけしきをたんかによんだ。) — I made the spring scenery the subject of a tanka poem.
- 舞台で自作の短歌を声に出して詠んだ。 (ぶたいでじさくのたんかをこえにだしてよんだ。) — I recited my own tanka poem aloud on stage.

In the first example, を marks the subject matter and に the poetic form. In the second, を marks the poem being recited. 短歌 (たんか) is a Japanese verse form. This godan verb has 詠みます, 詠まない, 詠んで and 詠んだ.

## How the kanji combine

@詠 writes よ and む is the dictionary-form ending. It is one native verb, not a word read エイむ.

## Synonyms and antonyms

&読む is the general verb for reading and also covers reading aloud. 詠む focuses attention on poetry; it is not a replacement for 読む in every sentence about a newspaper. &朗詠 (ろうえい) specifically concerns reciting or chanting poetry.

## Distinctive meaning

The spelling alone does not prove that the speaker composed a new poem. Conversely, composing does not necessarily mean performing it aloud. The separate spelling 詠う (うたう), explained with &歌う, belongs to another verb family; do not read 詠む as うたう.

Digital Daijisen also records the classical verb 詠む (ながむ). That is a different historical form, not a reading to substitute into this card's modern conjugation examples.
"""),
    "朗詠": ("ろうえい", "1560720", [1], "chanting; reciting poetry", "kango",
             "noun, suru-verb, literature", ["読む", "歌う"], """
## Meaning

朗詠 is reciting or chanting poetry with a sustained voice. It is used for Japanese and Chinese poetry, not ordinary silent reading.

- 和歌を朗詠した。 (わかをろうえいした。) — I chanted a waka poem.
- 会場に朗詠の声が響いた。 (かいじょうにろうえいのこえがひびいた。) — The voice chanting poetry resounded through the venue.

和歌 (わか) is Japanese classical-style poetry. In the first example it is the object of 朗詠する; in the second, 朗詠 modifies 声, "voice," with の.

## How the kanji combine

@朗 contributes a clear, resonant voice and @詠 chanting or reciting. 朗 describes the manner of 詠. ロウ + エイ gives ろうえい.

## Synonyms and antonyms

朗読 (ろうどく) is reading aloud more broadly. &詠む (よむ) can concern composing as well as reciting; &歌う (うたう) covers singing and has poetic-expression uses. These comparisons do not make silent reading, composition and performance the same activity.

## Distinctive meaning

Kanjipedia also records a specific musical sense within gagaku, Japanese court music: melodic performance of Chinese poetry read in Japanese. That technical sense is not the definition of every use of 朗詠. Neither sense by itself says that the performer wrote the poem.
"""),
}

# title, three choices, direct exclusions, selected reading examples, meaning,
# mnemonic, notes, unselected frozen-reading dispositions
cards = {
    "褒": ("praise; extol", ["衷", "衰", "哀"], ["称", "賛", "賞"],
           {"ホウ": ["褒美"], "ほ.める": ["ほめる"]},
           "褒 concerns praise. &ほめる (ほめる) recognizes the ordinary spelling 褒める, and &褒美 (ほうび) names a reward. The indexing radical 衣 is arranged around the inner strokes.",
           "Find the 保-like part inside the clothing-shaped outline and imagine wrapping somebody in praise. This is a modern memory scene, not the historical derivation.",
           "- @衷 concerns inner feelings, @衰 weakening, and @哀 sorrow. Compare their middle shapes instead of treating every 衣-like outline as praise.\n- @称, @賛 and @賞 overlap praise or appreciation. The common award sense of 賞 does not make every act of praising a prize ceremony.\n- The kana article's spelling, level and identity remain unchanged; 褒める is linked there rather than duplicated in a second article.", {}),
    "襟": ("collar; inner feelings", ["林", "禁", "社"], ["胸", "心", "衷", "首", "領"],
           {"キン": ["胸襟"], "えり": ["襟"]},
           "襟 concerns a collar and an inner-heart branch. &襟 (えり) teaches the clothing noun; &胸襟 (きょうきん) concerns inner thoughts. The radical 衣 appears as the left-hand 衤.",
           "Find the clothing side and the 禁-shaped right side; picture a collar beside two trees. The trees are a shape cue, not the meaning of the word.",
           "- @林 is a grove or woodland, @禁 prohibition, and @社 a company or shrine. 襟 has the clothing side 衤 and the larger 禁-shaped right block. 社 instead has 礻 beside 土; its left side is not the clothing radical.\n- 禁 supplies a historical sound cue and also has キン; it is not a safe wrong キン answer merely because its meaning is prohibition.\n- @胸, @心 and @衷 overlap the inner-feeling branch; @首 the neck branch. 領 is also a dictionary spelling of the word えり, without making every 領 compound a collar word.\n- Kanjipedia also lists outside-table むね. The frozen kunyomi list and practice remain えり.", {}),
    "襲": ("assail; succeed to", ["震", "露", "雪"], ["攻", "撃", "討", "伐", "継", "承", "紹", "衣"],
           {"シュウ": ["世襲"], "おそ.う": ["襲う"]},
           "襲 connects attacks and succession in different words. &襲う (おそう) teaches attacking or being assailed, while &世襲 (せしゅう) concerns hereditary succession. The radical 衣 is the lower part.",
           "Notice the dense 龍-like top over 衣 and picture one layer coming over another. This is a visual memory aid; it does not explain every modern sense.",
           "- @震 concerns shaking, @露 dew or exposure, and @雪 snow. Their 雨-shaped tops differ from the crowded dragon-shaped top of 襲.\n- @攻, @撃, @討 and @伐 overlap attacking; @継, @承 and @紹 succession or inheritance. Select the meaning from the word rather than forcing attacks into family succession.\n- @衣 overlaps the garment branch: Kanjipedia also gives layering clothes and layered garments for 襲. Clothing is not a clearly wrong meaning merely because this card starts with attack and succession.\n- Kanjipedia additionally records つぐ and かさねる outside the standard-use table. They are not added to the frozen list.",
           {"かさ.ね": ("Recognition-only here: 襲 (かさね) names historical layered clothing or clothing color combinations. The single character writes all of かさね; this is not evidence for a written 襲ね. The dotted source value is retained without supplying an invented example.", ["1335810"])}),
    "覇": ("supremacy; championship", ["覆", "要", "栗"], ["勝", "制", "征"],
           {"ハ": ["制覇"]},
           "覇 concerns supremacy, leadership or championship. &制覇 (せいは) covers both conquest and winning an overall title. The indexing radical 襾 appears in the top, in its 覀-like form.",
           "Find the top frame over the broad left block and 月 on the lower right; picture standing above the field. This is only a modern shape mnemonic.",
           "- @覆 means covering or overturning, @要 need or importance, and @栗 chestnut. Their upper frames are similar but their lower parts differ.\n- @勝 overlaps winning; @制 control and @征 conquest. Supremacy need not refer to a sporting event.\n- The historical sound-element account is not proof of a current word pronounced ハク.",
           {"ハク": ("Source-only metadata: ハク is retained from the frozen character dictionary. The current Kanjipedia header gives ハ, and no verified ハク word written with 覇 is supplied for practice.", []),
            "はたがしら": ("Recognition-only here: Kanjipedia documents 覇 (はたがしら), a leader of feudal lords or hegemon. The broader 旗頭 word is separate evidence, not a reason to transfer its spelling tags or every flag sense to 覇.", ["1220280"])}),
    "訂": ("revise; correct text", ["灯", "打", "記"], ["正", "改", "直", "矯", "定", "討"],
           {"テイ": ["改訂", "訂正"]},
           "訂 concerns revising or correcting. &改訂 (かいてい) is text revision; &訂正 (ていせい) is correction. The radical 言 is the left side.",
           "Find 言 beside the simple 丁-shaped right side and imagine checking a line of writing. This is a memory aid, not a claim that 丁 means a correction mark.",
           "- @灯 (lamp) and @打 (strike) share the 丁-shaped right side but have 火 and 扌 on the left. @記 has 己 on the right; 訂 has 丁, with its hooked vertical. @計 instead has 十.\n- @正 and @直 overlap putting right, @改 revision, @矯 correction, and @定 deciding or fixing. Kanjipedia also gives a consulting or settling-a-matter sense; @討 overlaps discussion. These comparisons do not make every compound interchangeable.\n- Kanjipedia also records outside-table さだめる; it is not added to the frozen practice list.",
           {"ただ.す": ("Recognition-only here: 訂す (ただす), correct an error in writing, is verified in JMdict and Kanjipedia. The spelling has no qualifying priority tag in the pin, so it is not a new practice article; it is not an unattested form.", ["2833304"])}),
    "託": ("entrust; use as a pretext", ["話", "許", "記"], ["任", "委", "嘱", "預", "頼"],
           {"タク": ["託す", "委託"]},
           "託 concerns entrusting and related uses, including expressing something through another form or using a pretext. &託す (たくす) is a verb and &委託 (いたく) an entrusting or consignment noun. The radical 言 is on the left.",
           "Find 言 beside the short 乇 shape and imagine handing over a message. The scene helps memory; it does not turn every 託 word into literal mail delivery.",
           "- @話 concerns speech, @許 permission, and @記 recording. Their right-hand parts differ from the three-stroke 乇 in 託.\n- @任, @委, @嘱, @預 and @頼 overlap entrusting or reliance. Check the recipient and the task in the actual word.\n- The existing &言付ける (ことづける) article recognizes 託ける with that reading. A separate 託ける (かこつける) means using a pretext; do not choose a reading from the spelling alone.\n- Kanjipedia's additional ことづかる is a different form from ことづける. It does not change the frozen metadata.",
           {"かこつ.ける": ("Recognition-only here: 託ける (かこつける), use as a pretext, is recorded but usually written in kana. Here 託 represents かこつ and ける remains kana; no new practice article is selected.", ["1415890"]),
            "かこ.つ": ("Recognition-only here: 託つ (かこつ), complain or bemoan, is a recorded usually-kana verb. 託 represents かこ and つ remains kana; this is not the pretext verb かこつける.", ["1415880"]),
            "かこ.つける": ("Recognition-only here: 託つける (かこつける) is another spelling in the pretext family. 託 represents かこ and つける remains kana. Preserve this spelling boundary separately from 託ける.", ["1415890"])}),
    "訟": ("sue; litigate", ["公", "翁", "託"], ["訴", "争", "獄"],
           {"ショウ": ["訴訟"]},
           "訟 concerns suing or a legal dispute. &訴訟 (そしょう) is the useful linked word for a lawsuit or litigation. The radical 言 is the left-hand part.",
           "Find speech on the left and 公 on the right; imagine a dispute put into words. This is a memory scene, not a definition of every public conversation.",
           "- @公 concerns public matters, @翁 an old man, and @託 entrusting. The same small 公 shape in two characters does not give them the same meaning.\n- @訴 overlaps complaint or suing, @争 dispute, and @獄 lawsuit as well as prison. A lawsuit does not by itself establish imprisonment or guilt.\n- Kanjipedia additionally lists outside-table ジュ and うったえる. The frozen metadata has ショウ and an empty kun list; practice here stays with ショウ.", {}),
    "詐": ("deceive; falsify", ["昨", "話", "許"], ["偽", "欺", "虚"],
           {"サ": ["詐欺", "詐称"]},
           "詐 concerns deception or false claims. &詐欺 (さぎ) is fraud or a scam; &詐称 (さしょう) is misrepresentation. The radical 言 is on the left.",
           "Find 言 beside 乍 and imagine a false statement. The scene is a modern mnemonic, not a rule that any mistaken statement is deliberate deception.",
           "- @昨 concerns yesterday, @話 speech, and @許 permission. Compare the right-hand 乍, 舌 and 午 shapes and the left-hand radicals.\n- @偽, @欺 and @虚 overlap falsehood or deception. The meanings of whole words still determine their use.\n- The ギ in 詐欺 belongs to 欺, not to the reading of 詐.",
           {"いつわ.る": ("Recognition-only here: 詐る (いつわる) is a rare kanji spelling in the 偽る family. Its presence does not make it the recommended spelling or supply a qualifying target-spelling priority tag.", ["1224390"])}),
    "詔": ("imperial pronouncement", ["話", "語", "記"], ["勅", "令", "命"],
           {"ショウ": ["詔書"], "みことのり": ["詔"]},
           "詔 concerns an emperor's pronouncement or edict. &詔 (みことのり) is the whole native noun, while &詔書 (しょうしょ) names the official written document. The radical 言 is on the left.",
           "Find 言 beside 召 and imagine an announcement being delivered. The mnemonic does not make every ordinary announcement an imperial edict.",
           "- @話 is speech, @語 words or language, and @記 recording. Compare the different right-hand parts.\n- @召 supplies a sound-and-meaning association; @招, @紹 and @沼 also have ショウ. Similar sound does not make them wrong ショウ choices.\n- @勅 overlaps an imperial order; @令 and @命 a command more broadly. Do not use the imperial label for every ordinary instruction.\n- The word dictionary permits 詔 (しょう) as well as みことのり. Its ちょく reading is restricted to the spelling 勅, not 詔.", {}),
    "詠": ("compose; recite poetry", ["話", "詔", "託"], ["吟", "唱", "謡", "詩", "歌"],
           {"エイ": ["朗詠"], "よ.む": ["詠む"]},
           "詠 concerns poetic composition or recitation. &詠む (よむ) covers composing and reciting; &朗詠 (ろうえい) focuses on a voiced performance. The radical 言 is on the left.",
           "Find 言 beside 永 and imagine drawing a poetic voice out. Keep that memory scene separate from claims about how long a poem survives.",
           "- @話 concerns speech, @詔 an imperial pronouncement, and @託 entrusting. Their right-hand parts differ from 永.\n- @吟, @唱 and @謡 overlap chanting or singing; @詩 poetry and @歌 song or verse. They are not unrestricted substitutes in every compound.\n- @永 and @泳 also have エイ; sharing the sound does not give them the poetry meaning or make エイ a wrong answer for them.\n- Kanjipedia additionally records outside-table ながめる. It is not added to the frozen metadata.",
           {"うた.う": ("Recognition-only here: 詠う (うたう) is a recorded spelling in the 歌う family, with a poetry-related sense. The spelling is not marked rare merely because it lacks priority tags. The existing 歌う article is reused; this row is not newly selected practice.", ["1588120"])}),
}
