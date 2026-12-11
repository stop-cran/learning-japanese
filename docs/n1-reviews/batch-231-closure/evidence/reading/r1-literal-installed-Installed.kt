import io.github.stopcran.kanji.core.content.FrontMatter
import io.github.stopcran.kanji.core.reading.*
import java.io.DataInputStream
import java.io.File
import kotlin.random.Random

fun main(args: Array<String>) {
    fun read(name: String) = DataInputStream(File(name).inputStream().buffered()).use { input ->
        fun field() = ByteArray(input.readInt()).also(input::readFully).toString(Charsets.UTF_8)
        List(input.readInt()) {
            val id = field()
            val original = field()
            val fields = checkNotNull(FrontMatter.parse(original)).fields
            fun list(key: String) = (fields.getValue(key) as List<*>).map { check(it is String); it }
            val on=list("onyomi"); val kun=list("kunyomi")
            check(fields.getValue("kanji")==id)
            ReadingCard(id,on,kun,if ("quizOnyomi" in fields) list("quizOnyomi") else on,
                if ("quizKunyomi" in fields) list("quizKunyomi") else kun,list("distractors"))
        }.also { check(input.read()==-1) }
    }


    val cards=read(args[0]); val installed=read(args[1]); check(installed.size==2157 && installed==installed.sortedBy{it.kanji}); check(cards.size==2152 && cards==cards.sortedBy{it.kanji})
    val added=listOf(ReadingCard("萌",listOf<String>("ホウ"),listOf<String>("も.える","きざ.す","めばえ","きざ.し"),listOf<String>("ホウ"),listOf<String>(),listOf<String>("明","盟","菓")),ReadingCard("萩",listOf<String>("シュウ"),listOf<String>("はぎ"),listOf<String>(),listOf<String>("はぎ"),listOf<String>("秋","愁","菊")),ReadingCard("葵",listOf<String>("キ"),listOf<String>("あおい"),listOf<String>(),listOf<String>("あおい"),listOf<String>("発","登","葉")),ReadingCard("蒼",listOf<String>("ソウ"),listOf<String>("あお.い"),listOf<String>("ソウ"),listOf<String>(),listOf<String>("倉","創","蓄")),ReadingCard("蓮",listOf<String>("レン"),listOf<String>("はす","はちす"),listOf<String>("レン"),listOf<String>("はす"),listOf<String>("連","運","蓄")))
    for(a in added) if(a.askOn.isEmpty() && a.askKun.isEmpty()) for(k in ReadingKind.entries)
        check(a.quizKeys(k).isEmpty() && KanjiReadingQueue.eligible(a,k,emptyMap(),true).isEmpty() && KanjiReadingQuiz.question(a,k,cards+added,Random(0))==null)
    val protected=mapOf<String,List<String>>("世" to listOf<String>("せ","せい","そう","よ"),"並" to listOf<String>("なみ","ならびに","ならぶ","ならべる","へい","ほう"),"亨" to listOf<String>("きょう","こう","とおる","にる","ほう"),"保" to listOf<String>("たもつ","ほ","ほう"),"奨" to listOf<String>("しょう","すすめる","そう"),"宗" to listOf<String>("しゅう","そう","むね"),"封" to listOf<String>("ふう","ほう"),"将" to listOf<String>("しょう","そう","はた","ひきいる","まさ","まさに","もって"),"庄" to listOf<String>("いなか","しょう","そ","そう","ほう","むらざと"),"想" to listOf<String>("おもう","そ","そう"),"捜" to listOf<String>("さがす","しゅ","しゅう","そう"),"捷" to listOf<String>("かつ","しょう","そう","はやい"),"掃" to listOf<String>("しゅ","そう","はく"),"斜" to listOf<String>("しゃ","ななめ","はす"),"早" to listOf<String>("さ","さっ","そう","はや","はやい","はやまる","はやめる"),"曹" to listOf<String>("そう","ぞう"),"朴" to listOf<String>("えのき","ほう","ほお","ぼく"),"法" to listOf<String>("のり","はっ","ふらん","ほう","ほっ"),"添" to listOf<String>("そう","そえる","てん"),"相" to listOf<String>("あい","しょう","そう"),"窓" to listOf<String>("けむだし","す","そう","てんまど","まど"),"竜" to listOf<String>("いせ","たつ","りゅう","りょう","りん","ろう"),"笙" to listOf<String>("しょう","しょうのふえ","そう","ふえ"),"紡" to listOf<String>("つむぐ","ほう","ぼう"),"肪" to listOf<String>("あぶら","ほう","ぼう"),"萌" to listOf<String>("きざし","きざす","すげ","たみ","はじめ","ほう","ぼう","めぐむ","めばえ","もえ","もえたつ","もえだす","もえる","もやし","もやす","もゆ"),"萩" to listOf<String>("いら","かわらよもぎ","しゅう","はぎ"),"葵" to listOf<String>("あおい","あきくさ","あふひ","いへにれ","き","こなすび","にはくさ","やまなすび","わさひ","わさび"),"蒼" to listOf<String>("あお","あおい","あおざめる","あをし","いさぎよし","しげる","しろし","すすけたり","そう","なもみ","みどり"),"蓮" to listOf<String>("はす","はちす","はちすのみ","れん"),"蔵" to listOf<String>("おさめる","かくれる","くら","そう","ぞう"),"装" to listOf<String>("しょう","そう","よそおい","よそおう"),"豊" to listOf<String>("とよ","ぶ","ほう","ゆたか"),"贈" to listOf<String>("おくる","そう","ぞう"),"青" to listOf<String>("あお","あおい","しょう","せい"))
    val controls=setOf("竜")
    val starters=listOf<String>("一","七","万","三","上","下","中","九","事","二","五","京","人","今","休","会","何","供","側","先","入","八","六","内","円","出","分","前","力","動","北","十","千","午","半","南","友","口","古","右","名","四","国","土","外","多","大","天","女","子","学","安","小","少","山","川","左","年","店","後","手","新","旅","日","時","書","月","木","本","来","東","校","母","毎","気","水","海","火","父","物","犬","生","田","男","白","百","目","短","社","耳","聞","自","花","行","西","見","話","語","読","買","赤","足","車","道","達","金","銀","長","間","雨","電","青","食","飲","駅","高","魚","黒").toSet()
    val level=listOf<String>("丁","丑","且","丘","丙","丞","丹","乃","之","乏","乙","也","亀","井","亘","亜","亥","亦","亨","享","亭","亮","仁","仙","仮","仰","企","伊","伍","伎","伏","伐","伯","伴","伶","伽","但","佐","佑","佳","併","侍","価","侮","侯","侵","促","俊","俗","修","俳","俵","俸","倉","倖","倣","倫","倭","倹","偏","健","偲","偵","偽","傍","傑","傘","催","債","傷","僕","僚","僧","儀","儒","償","允","充","克","免","典","兼","冒","冗","冠","冴","冶","准","凌","凜","凝","凡","凪","凱","凶","凸","凹","刀","刃","刈","刑","削","剖","剛","剣","剤","剰","創","功","劣","励","劾","勁","勅","勘","勧","勲","匁","匠","匡","匿","升","卑","卓","博","卯","即","却","卸","厄","厘","厳","又","及","叔","叙","叡","句","叶","司","吉","后","吏","吐","吟","呂","呈","呉","哀","哉","哲","唄","唆","唇","唯","唱","啄","啓","善","喚","喝","喪","喬","嗣","嘆","嘉","嘱","器","噴","嚇","囚","圏","圭","坑","坪","垂","垣","執","培","基","堀","堅","堕","堤","堪","塀","塁","塊","塑","塚","塾","墓","墜","墨","墳","墾","壁","壇","壊","壌","士","壮","壱","奇","奈","奉","奎","奏","契","奔","奨","奪","奮","奴","如","妃","妄","妊","妖","妙","妥","妨","姫","姻","姿","威","娠","娯","婆","婿","媒","媛","嫁","嫌","嫡","嬉","嬢","孔","孟","孤","宏","宗","宙","宜","宣","宥","宮","宰","宴","宵","寂","寅","密","寛","寡","寧","審","寮","寸","射","尉","尋","尚","尭","就","尺","尼","尽","尾","尿","屈","展","属","履","屯","岐","岬","岳","峠","峡","峰","峻","崇","崎","崩","嵐","嵩","嶺","巌","巡","巣","巧","己","巳","巴","巽","帆","帝","帥","帳","幕","幣","幹","幻","幽","庄","序","庶","康","庸","廃","廉","廊","廷","弁","弊","弐","弓","弔","弘","弥","弦","弧","張","弾","彗","彦","彩","彫","彬","彰","影","往","征","径","徐","従","循","微","徳","徴","徹","忌","忍","志","応","忠","怠","怪","恒","恕","恨","恩","恭","恵","悔","悟","悠","悦","悼","惇","惑","惜","惟","惣","惨","惰","愁","愉","愚","慈","態","慎","慕","慢","慧","慨","慮","慰","慶","憂","憤","憧","憩","憲","憶","憾","懇","懐","懲","懸","我","戒","戯","房","扇","扉","扱","扶","批","抄","把","抑","抗","択","披","抵","抹","抽","拍","拐","拒","拓","拘","拙","拠","拡","括","拳","拷","挑","挙","振","挿","据","捷","捺","授","掌","排","控","推","措","掲","描","提","揚","握","揮","援","揺","搬","搭","携","搾","摂","摘","摩","撃","撤","撮","撲","擁","操","擦","擬","攻","故","敏","救","敢","敦","整","敵","敷","斉","斎","斐","斗","斜","斤","斥","於","施","旋","旗","既","旦","旨","旬","旭","旺","昂","昆","昌","昭","是","昴","晃","晋","晶","智","暁","暇","暉","暑","暖","暢","暦","暫","曙","曹","朋","朔","朕","朗","朱","朴","朽","杉","李","杏","杜","条","松","析","枠","枢","架","柄","柊","某","染","柚","柳","柾","栓","栗","栞","株","核","栽","桂","桃","桐","桑","桜","桟","梅","梓","梢","梧","梨","棄","棋","棚","棟","棺","椋","椎","検","椰","椿","楊","楓","楠","楼","概","榛","槙","槽","標","模","樹","樺","橘","檀","欄","欣","欺","欽","款","歓","殉","殊","殖","殴","殻","毅","毬","氏","汁","汐","江","汰","汽","沖","沙","没","沢","沼","沿","泌","泡","泣","泰","洞","津","洪","洲","洵","洸","浄","浜","浦","浩","浪","浸","涯","淑","淡","淳","添","渇","渉","渋","渓","渚","渥","渦","湧","源","溝","滅","滋","滑","滝","滞","漂","漆","漏","漠","漫","漬","漱","漸","潔","潜","潟","潤","潮","澄","澪","激","濁","濫","瀬","災","炉","炊","炎","為","烈","焦","煩","煮","熊","熙","熟","燎","燦","爵","爽","爾","牧","牲","犠","狂","狩","独","狭","猛","猟","猪","献","猶","猿","獄","獣","獲","玄","率","玖","玲","珠","班","琉","琢","琳","琴","瑞","瑠","瑳","瑶","璃","環","甚","甲","畔","畝","異","疎","疫","疾","症","痘","痢","痴","癒","癖","皇","皓","盆","益","盛","盟","監","盤","盲","盾","眉","看","眸","眺","眼","睡","督","睦","瞬","瞭","瞳","矛","矢","矯","砕","砲","硝","硫","碁","碑","碧","碩","磁","磯","礁","礎","祉","祐","祥","票","禄","禅","禍","秀","秘","租","秦","秩","称","稀","稚","稜","稲","稼","稿","穀","穂","穏","穣","穫","穴","窃","窒","窮","窯","竜","竣","端","笙","笛","笹","筋","箇","節","範","篤","簿","粋","粗","粘","粛","糖","糧","系","糾","紀","紋","納","紗","紘","級","紛","素","紡","索","紫","紬","累","紳","紺","絃","絞","統","絹","継","維","綱","網","綺","綾","緊","緋","締","緩","緯","縁","縄","縛","縦","縫","縮","繁","繊","織","繕","繭","繰","罰","罷","羅","羊","義","翁","翔","翠","翻","翼","耐","耗","聖","聴","肇","肖","肝","肢","肥","肪","肺","胆","胎","胞","胡","胤","胴","脅","脈","脚","脩","脱","脹","腐","腸","膜","膨","臨","臭","至","致","興","舌","舎","舗","舶","艇","艦","艶","芋","芙","芝","芳","芹","芽","苑","苗","茂","茅","茉","茎","茜","荘","莉","莞","菊","菌","菖","菫","華","葬","蒔","蓄","蓉","薦","薪","薫","藍","藤","藩","藻","虎","虐","虚","虜","虞","虹","蚊","蚕","蛇","蛍","蛮","蝶","融","衆","街","衛","衝","衡","衰","衷","裁","裂","裕","裸","製","褐","褒","襟","襲","覆","覇","視","覧","訂","討","託","訟","訳","訴","診","証","詐","詔","評","詠","詩","該","詳","誇","誉","誓","誕","誘","誠","請","諭","諮","諾","謀","謁","謄","謙","謝","謡","謹","譜","譲","護","豆","豚","豪","貞","貢","貫","貴","賀","賃","賄","賊","賓","賜","賠","賦","購","赦","赴","趣","距","跳","践","踏","躍","軌","軸","較","載","輝","輩","轄","辰","辱","迅","迫","迭","透","逐","逓","逝","逮","逸","遂","遇","遍","遣","遭","遮","遵","遷","遺","避","還","那","邦","邪","邸","郎","郡","郭","郷","酉","酌","酔","酢","酪","酬","酵","酷","酸","醜","醸","采","釈","釣","鈴","鉛","鉢","銃","銘","銭","鋳","鋼","錠","錦","錬","錯","鍛","鎌","鎖","鎮","鏡","鐘","鑑","閑","閣","閥","閲","闘","阻","附","陛","陣","陥","陪","陰","陳","陵","陶","隆","隊","随","隔","障","隠","隣","隷","隼","雄","雅","雌","雛","離","雰","雷","需","霊","霜","霧","露","韻","響","項","須","頑","頒","頻","顕","顧","飢","飼","飽","飾","養","餓","駄","駆","駒","騎","騒","騰","驚","髄","鬼","魂","魅","魔","鮎","鮮","鯉","鯛","鯨","鳩","鳳","鴻","鵬","鶏","鶴","鷹","鹿","麗","麟","麻","黙","鼓","萌","萩","葵","蒼","蓮").toSet()
    check((cards+added).sortedBy{it.kanji}==installed)
    for(mode in listOf("published","proposed")) {
        val actual=if(mode=="proposed")installed else cards
        for(t in actual.filter{it.kanji in protected}) for(kind in ReadingKind.entries) {
            val valid=protected.getValue(t.kanji)
            for(key in t.quizKeys(kind).ifEmpty{listOf("-")}) {
                val newTarget=t.kanji in added.map{it.kanji}
                val introducing=added.filter{h->h.kanji!=t.kanji && h.quizKeys(kind).any{it!=key && it in valid}}
                if(!newTarget && t.kanji !in controls && (key=="-" || introducing.isEmpty())) continue
                val short=(actual.filter{it.kanji in starters}+t).distinctBy{it.kanji}
                val pools=mutableMapOf("only" to listOf(t), "full" to actual,"reverse" to actual.reversed(),
                    "starter" to short)
                if(t.kanji in level) pools["n1"]=actual.filter{it.kanji in level}
                val candidates=if(newTarget || t.kanji in controls)actual.filter{h->h.kanji!=t.kanji && h.quizKeys(kind).any{it!=key && it in valid}} else introducing
                if(key!="-")for(h in candidates){
                    val overlay=actual.filter{it.kanji==h.kanji}
                    pools["pair-"+h.kanji]=(listOf(t)+overlay).distinctBy{it.kanji}
                    pools["padded-"+h.kanji]=(short+overlay).distinctBy{it.kanji}
                }
                for((arm,pool) in pools) {
                    var no=0;var bad=0;var first="-"
                    repeat(128){seed->
                        val v=if(key=="-")KanjiReadingQuiz.question(t,kind,pool,Random(seed)) else KanjiReadingQuiz.question(t,kind,pool,Random(seed),reading=key)
                        if(v==null)no++ else{
                            check(v.correctKey==key && v.options.map{it.key}.distinct().size==v.options.size)
                            if(v.options.any{it.key!=key && it.key in valid}){bad++;if(first=="-")first="$seed:"+v.options.joinToString("|"){it.key}}
                        }
                    }
                    println(listOf(mode,t.kanji,kind.name,key,arm,pool.size,128,no,bad,first).joinToString("\t"))
                }
            }
        }
    }
}
