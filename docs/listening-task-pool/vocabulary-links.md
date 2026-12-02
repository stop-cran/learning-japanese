# Listening vocabulary canonical-link decisions

Reviewed against content `abd7c9422127f3d1b53e0df03548816948849403` on 2026-12-02 for
[stop-cran/kanji-cards-android#151](https://github.com/stop-cran/kanji-cards-android/issues/151).
Scope: existing tips only (WP2 and WP5); additional lexical coverage (WP3) is deferred.
No word cards, tips, surfaces, readings, glosses, task identities or non-vocabulary
learning fields are added or changed. The table indexes tips in their authored order.

## Linking policy and review

Each decision uses the complete task/passage context and the existing card's
reading and taught senses, not a filename/substring match alone. Inflections,
contracted forms, productive counters and explicitly taught spelling variants
can identify the same canonical lexical item. Contextual object/modifier wording
is retained in the tip; following a lemma link is not a claim that the card teaches
every grammatical nuance of that phrase. Existing approved legacy head-noun links
(for example 冷たい水 to 水 and 駅の前 to 駅) remain unchanged.

Compositional expressions without a suitable lexical match remain local-only rather
than linking an incidental component. No new links to just 持つ for directional
持ってくる/持っていく, or to population 人口 for a group's 人数. The やる card
explicitly teaches giving water to plants, 汗 teaches 汗をかく, and 撮る teaches
写真を撮る; those are matched senses, not accidental overlaps. The alternate-reading
描く card explicitly teaches かく as well as its metadata reading えがく.
Local-only tips remain available and cannot be hidden as familiar.

## Renewal and publication

Owner authorization dated **2026-12-01** permits vocabulary-only task approval
renewal and both publication-ledger updates with byte-identical media and no
synthesis. The owner clarified on **2026-12-02** that this also includes legacy
`listening/` and its `audio`/`audioReview` bindings. Contrary to the earlier planning
assumption, legacy vocabulary does participate in its content hash.

For each changed package, the rebind tool validates the approved baseline and
all audio/image hashes, removes stale approval, and updates only the content
binding. A separate explicit renewal binds the new hashes and records the
authorization/renewal dates and original media hash. Prior review scope is
retained; no new listening, phone, native or full-section review is claimed.
The [N5 ledger](publication.json) and
[N4 ledger](../listening-n4-pilots/publication.json) identify current runtime outputs
and preserve previous hashes in their renewal records. Original source drafts and
generation/audition artifacts remain historical inputs, not silently rebound outputs.
Legacy renewal notes identify the original raw audio hash and content revision.

All media bytes, paths, durations and turn timings are unchanged. No paid requests
are made. The manifest is regenerated after renewal. Historical import-verification
receipts in the N4 ledger apply to the original publication; Android checks for this
revision are coordinated by the app session and are not inferred from those receipts.

Validation on 2026-12-02: the 70 listening/rebind/renderer tests, complete repository
validator and archive budget check pass. The rebuilt manifest matches
`build_manifest(..., publish_reading=True)`, with only `listening`, `listeningTasks`
and `contentVersion` changed from the baseline. All publication hashes agree.
N5 pool analysis still passes at 1,815,003-1,854,058 ms. The stock
`check_listening_pool.py` CLI has a pre-existing incompatibility: it compares against
`build_manifest(root)` without the reading opt-in, while the manifest CLI publishes
the existing reading catalog. Its false stale-manifest error is not resolved by
dropping reading content; pool feasibility is checked through its `analyze` API,
alongside the full asset validator and an explicit reading-inclusive manifest check.
N4 remains the same eight-pilot practice cohort, not a complete diagnostic pool.

## Counts

| Corpus | Tips | Linked | Local-only | Previously linked |
| --- | ---: | ---: | ---: | ---: |
| `listening-tasks/` | 112 | 90 | 22 | 0 |
| `listening/` | 113 | 89 | 24 | 18 |

## `listening-tasks/` per-tip decisions

| Package/passage | Tip | Surface | Reading | Contextual gloss (unchanged) | Decision | Canonical card | Reason |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| [n4-task-camera-return](../../listening-tasks/n4-task-camera-return.json) | 1 | 借りていた | かりていた | had borrowed; was using on loan | linked | [借りる](../../words/借りる.md) | Past continuing borrowing; same temporary-use sense, not lending. |
| [n4-task-camera-return](../../listening-tasks/n4-task-camera-return.json) | 2 | 返しています | かえしています | is returning | linked | [返す](../../words/返す.md) | Continuing transitive return of the borrowed camera. |
| [n4-task-camera-return](../../listening-tasks/n4-task-camera-return.json) | 3 | 矢印 | やじるし | arrow | linked | [矢印](../../words/矢印.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-camera-return](../../listening-tasks/n4-task-camera-return.json) | 4 | 貸して | かして | lend | linked | [貸す](../../words/貸す.md) | Te-form of lending from the lender's perspective. |
| [n4-task-camera-return](../../listening-tasks/n4-task-camera-return.json) | 5 | いつでも | いつでも | any time | linked | [いつでも](../../words/いつでも.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-camping-preparation](../../listening-tasks/n4-task-camping-preparation.json) | 1 | 毛布 | もうふ | blanket | linked | [毛布](../../words/毛布.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-camping-preparation](../../listening-tasks/n4-task-camping-preparation.json) | 2 | 用意してある | よういしてある | has been prepared and is ready | linked | [用意](../../words/用意.md) | Prepared-result form of the card's 用意する; ready blankets. |
| [n4-task-camping-preparation](../../listening-tasks/n4-task-camping-preparation.json) | 3 | 鍋 | なべ | cooking pot | linked | [鍋](../../words/鍋.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-camping-preparation](../../listening-tasks/n4-task-camping-preparation.json) | 4 | 返事 | へんじ | reply | linked | [返事](../../words/返事.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-camping-preparation](../../listening-tasks/n4-task-camping-preparation.json) | 5 | 人数 | にんずう | number of people | local-only | - | No group-headcount card; 人口 is an area's population, not this sense. |
| [n4-task-deadline-repair](../../listening-tasks/n4-task-deadline-repair.json) | 1 | さっき | さっき | a short time ago | linked | [さっき](../../words/さっき.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-deadline-repair](../../listening-tasks/n4-task-deadline-repair.json) | 2 | 今日中 | きょうじゅう | by the end of today | local-only | - | Whole deadline expression has no card; 今日 alone omits the by-today boundary. |
| [n4-task-deadline-repair](../../listening-tasks/n4-task-deadline-repair.json) | 3 | 間違えてた | まちがえてた | had got it wrong; casual form of 間違えていた | linked | [間違える](../../words/間違える.md) | Contracted past continuing form; getting the deadline wrong. |
| [n4-task-deadline-repair](../../listening-tasks/n4-task-deadline-repair.json) | 4 | 必ず | かならず | without fail; must | linked | [必ず](../../words/必ず.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-discussion-room](../../listening-tasks/n4-task-discussion-room.json) | 1 | 話し合い | はなしあい | discussion | linked | [話し合い](../../words/話し合い.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-discussion-room](../../listening-tasks/n4-task-discussion-room.json) | 2 | 向かい合って | むかいあって | facing each other | local-only | - | No 向かい合う card; facing each other is not just facing a direction. |
| [n4-task-discussion-room](../../listening-tasks/n4-task-discussion-room.json) | 3 | 工事 | こうじ | construction work | linked | [工事](../../words/工事.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-discussion-room](../../listening-tasks/n4-task-discussion-room.json) | 4 | 入口 | いりぐち | entrance | linked | [入口](../../words/入口.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-discussion-room](../../listening-tasks/n4-task-discussion-room.json) | 5 | はさんで | はさんで | with something between | linked | [挟む](../../words/挟む.md) | Kana te-form; table between the two seated people. |
| [n4-task-form-counter](../../listening-tasks/n4-task-form-counter.json) | 1 | 申込書 | もうしこみしょ | application form | local-only | - | No application-form card; 申し込む is applying, not the document. |
| [n4-task-form-counter](../../listening-tasks/n4-task-form-counter.json) | 2 | 矢印 | やじるし | arrow | linked | [矢印](../../words/矢印.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-form-counter](../../listening-tasks/n4-task-form-counter.json) | 3 | 説明 | せつめい | explanation | linked | [説明](../../words/説明.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-form-counter](../../listening-tasks/n4-task-form-counter.json) | 4 | 書いてありません | かいてありません | has not been written; nothing is entered here | linked | [書く](../../words/書く.md) | Negative resultant-state form; no writing entered on the form. |
| [n4-task-lunch-location](../../listening-tasks/n4-task-lunch-location.json) | 1 | 交流会 | こうりゅうかい | get-together for meeting and talking with others | local-only | - | No get-together card; 交流 alone does not name this event. |
| [n4-task-lunch-location](../../listening-tasks/n4-task-lunch-location.json) | 2 | 食堂 | しょくどう | cafeteria | linked | [食堂](../../words/食堂.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-lunch-location](../../listening-tasks/n4-task-lunch-location.json) | 3 | 参加 | さんか | participation; taking part | linked | [参加](../../words/参加.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-lunch-location](../../listening-tasks/n4-task-lunch-location.json) | 4 | 予定 | よてい | plan; what was expected | linked | [予定](../../words/予定.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-lunch-location](../../listening-tasks/n4-task-lunch-location.json) | 5 | いつもどおり | いつもどおり | as usual | local-only | - | No whole as-usual expression card; いつも omits the conformity component. |
| [n4-task-moving-help](../../listening-tasks/n4-task-moving-help.json) | 1 | 引っ越し | ひっこし | moving to a new home | linked | [引っ越し](../../words/引っ越し.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-moving-help](../../listening-tasks/n4-task-moving-help.json) | 2 | 荷物 | にもつ | belongings; items being carried | linked | [荷物](../../words/荷物.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-moving-help](../../listening-tasks/n4-task-moving-help.json) | 3 | 運んで | はこんで | carry; transport | linked | [運ぶ](../../words/運ぶ.md) | Te-form in the physical transport sense. |
| [n4-task-moving-help](../../listening-tasks/n4-task-moving-help.json) | 4 | 無理 | むり | not feasible; too much to manage | linked | [無理](../../words/無理.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-moving-help](../../listening-tasks/n4-task-moving-help.json) | 5 | 受け取ってた | うけとってた | was receiving; casual form of 受け取っていた | linked | [受け取る](../../words/受け取る.md) | Contracted past continuing receiving, not interpreting words. |
| [n4-task-paper-delivery](../../listening-tasks/n4-task-paper-delivery.json) | 1 | 受付 | うけつけ | reception; reception desk | linked | [受付](../../words/受付.md) | Same headword and contextual reading/sense in the existing card. |
| [n4-task-paper-delivery](../../listening-tasks/n4-task-paper-delivery.json) | 2 | あと一人 | あとひとり | one more person | local-only | - | Whole one-more-person expression has no card; 一人 alone omits more. |
| [n4-task-paper-delivery](../../listening-tasks/n4-task-paper-delivery.json) | 3 | 持っていかないで | もっていかないで | please do not take it away | local-only | - | No directional 持っていく card; 持つ alone omits taking away. |
| [n4-task-paper-delivery](../../listening-tasks/n4-task-paper-delivery.json) | 4 | 今すぐ | いますぐ | right now; immediately | local-only | - | No whole right-now expression card; do not link only the 今 component. |
| [n5-example-museum-bags](../../listening-tasks/n5-example-museum-bags.json) | 1 | 博物館 | はくぶつかん | museum | linked | [博物館](../../words/博物館.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-example-museum-bags](../../listening-tasks/n5-example-museum-bags.json) | 2 | ロッカー | ロッカー | locker | linked | [ロッカー](../../words/ロッカー.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-example-repair-collection](../../listening-tasks/n5-example-repair-collection.json) | 1 | 修理 | しゅうり | repair | linked | [修理](../../words/修理.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-example-repair-collection](../../listening-tasks/n5-example-repair-collection.json) | 2 | 電池 | でんち | battery | linked | [電池](../../words/電池.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-example-repair-collection](../../listening-tasks/n5-example-repair-collection.json) | 3 | 替える | かえる | replace | linked | [替える](../../words/替える.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-example-shop-change](../../listening-tasks/n5-example-shop-change.json) | 1 | おつり | おつり | change returned after a cash purchase | linked | [おつり](../../words/おつり.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-example-shop-change](../../listening-tasks/n5-example-shop-change.json) | 2 | 返す | かえす | return; お返しします is a polite way to say I will return it | linked | [返す](../../words/返す.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-example-telephone-name](../../listening-tasks/n5-example-telephone-name.json) | 1 | 申します | もうします | am called; humble self-introduction used here as a fixed expression | linked | [申す](../../words/申す.md) | Polite humble self-introduction explicitly taught by the card. |
| [n5-task-apartment-room](../../listening-tasks/n5-task-apartment-room.json) | 1 | 月に | つきに | per month | linked | [月](../../words/月.md) | The card also teaches つき meaning month; rate per month, not moon. |
| [n5-task-apartment-room](../../listening-tasks/n5-task-apartment-room.json) | 2 | 道路 | どうろ | road | linked | [道路](../../words/道路.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-aquarium-meeting](../../listening-tasks/n5-task-aquarium-meeting.json) | 1 | 水族館 | すいぞくかん | aquarium | local-only | - | No aquarium card; 動物園 is a different visitor destination. |
| [n5-task-aquarium-meeting](../../listening-tasks/n5-task-aquarium-meeting.json) | 2 | 売店 | ばいてん | small shop or kiosk | linked | [売店](../../words/売店.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-aquarium-meeting](../../listening-tasks/n5-task-aquarium-meeting.json) | 3 | 親子 | おやこ | parent and child | local-only | - | No parent-and-child card; a parent or child card alone is incomplete. |
| [n5-task-birthday-letter](../../listening-tasks/n5-task-birthday-letter.json) | 1 | なるほど | なるほど | I see | linked | [なるほど](../../words/なるほど.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-bookshop-shift](../../listening-tasks/n5-task-bookshop-shift.json) | 1 | アルバイト | アルバイト | part-time job | linked | [アルバイト](../../words/アルバイト.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-bookshop-shift](../../listening-tasks/n5-task-bookshop-shift.json) | 2 | 平日 | へいじつ | weekday | linked | [平日](../../words/平日.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-bookshop-shift](../../listening-tasks/n5-task-bookshop-shift.json) | 3 | 手伝う | てつだう | help | linked | [手伝う](../../words/手伝う.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-borrow-umbrella](../../listening-tasks/n5-task-borrow-umbrella.json) | 1 | 急に | きゅうに | suddenly | linked | [急に](../../words/急に.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-broken-cup](../../listening-tasks/n5-task-broken-cup.json) | 1 | 同僚 | どうりょう | coworker | linked | [同僚](../../words/同僚.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-broken-cup](../../listening-tasks/n5-task-broken-cup.json) | 2 | 割る | わる | break something into pieces | linked | [割る](../../words/割る.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-bus-card](../../listening-tasks/n5-task-bus-card.json) | 1 | 足元 | あしもと | near one's feet | local-only | - | No near-the-feet word card; 足 alone is not the location expression. |
| [n5-task-bus-card](../../listening-tasks/n5-task-bus-card.json) | 2 | 落ちる | おちる | fall | linked | [落ちる](../../words/落ちる.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-cups-for-visitors](../../listening-tasks/n5-task-cups-for-visitors.json) | 1 | 台所 | だいどころ | kitchen | linked | [台所](../../words/台所.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-cups-for-visitors](../../listening-tasks/n5-task-cups-for-visitors.json) | 2 | 一つ | ひとつ | one item | linked | [一つ](../../words/一つ.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-cups-for-visitors](../../listening-tasks/n5-task-cups-for-visitors.json) | 3 | 持って来る | もってくる | bring toward the speaker | local-only | - | No bring-toward-speaker card; 持つ alone omits direction. |
| [n5-task-cups-for-visitors](../../listening-tasks/n5-task-cups-for-visitors.json) | 4 | 持って行く | もっていく | take toward another place | local-only | - | No take-away/toward-destination card; 持つ alone omits direction. |
| [n5-task-dog-care](../../listening-tasks/n5-task-dog-care.json) | 1 | 世話 | せわ | care | linked | [世話](../../words/世話.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-dog-care](../../listening-tasks/n5-task-dog-care.json) | 2 | 結婚式 | けっこんしき | wedding ceremony | local-only | - | No wedding-ceremony card; 結婚 is marriage, not the ceremony. |
| [n5-task-dog-care](../../listening-tasks/n5-task-dog-care.json) | 3 | 必要 | ひつよう | need; necessity | linked | [必要](../../words/必要.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-festival-practice](../../listening-tasks/n5-task-festival-practice.json) | 1 | 太鼓 | たいこ | drum | linked | [太鼓](../../words/太鼓.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-festival-practice](../../listening-tasks/n5-task-festival-practice.json) | 2 | 棒 | ぼう | stick | linked | [棒](../../words/棒.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-festival-practice](../../listening-tasks/n5-task-festival-practice.json) | 3 | 汗をかく | あせをかく | sweat | linked | [汗](../../words/汗.md) | The card explicitly teaches the whole sweat expression. |
| [n5-task-festival-practice](../../listening-tasks/n5-task-festival-practice.json) | 4 | 練習 | れんしゅう | practice | linked | [練習](../../words/練習.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-garden-watering](../../listening-tasks/n5-task-garden-watering.json) | 1 | 留守 | るす | being away from home | linked | [留守](../../words/留守.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-garden-watering](../../listening-tasks/n5-task-garden-watering.json) | 2 | 屋根 | やね | roof | linked | [屋根](../../words/屋根.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-garden-watering](../../listening-tasks/n5-task-garden-watering.json) | 3 | 水をやる | みずをやる | water a plant | linked | [やる](../../words/やる.md) | The card explicitly teaches giving water to plants; not merely doing. |
| [n5-task-grandparents-lunch](../../listening-tasks/n5-task-grandparents-lunch.json) | 1 | 切る | きる | cut or trim | linked | [切る](../../words/切る.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-haircut-length](../../listening-tasks/n5-task-haircut-length.json) | 1 | 長さ | ながさ | length | local-only | - | No length-noun card; 長い teaches the adjective, not this derived noun. |
| [n5-task-heavy-door](../../listening-tasks/n5-task-heavy-door.json) | 1 | 両手 | りょうて | both hands | local-only | - | No both-hands card; 手 alone omits both. |
| [n5-task-hotel-key](../../listening-tasks/n5-task-hotel-key.json) | 1 | 鍵 | かぎ | key | linked | [鍵](../../words/鍵.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-hotel-key](../../listening-tasks/n5-task-hotel-key.json) | 2 | 戻る | もどる | return | linked | [戻る](../../words/戻る.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-late-apology](../../listening-tasks/n5-task-late-apology.json) | 1 | 道を間違える | みちをまちがえる | take the wrong road | linked | [間違える](../../words/間違える.md) | Transitive getting something wrong, here the route; contextual object retained. |
| [n5-task-late-apology](../../listening-tasks/n5-task-late-apology.json) | 2 | 今来たところ | いまきたところ | have just arrived; a useful fixed reply beyond basic verb tense alone | local-only | - | No just-arrived construction card; 来る alone omits the just-completed meaning. |
| [n5-task-market-delivery](../../listening-tasks/n5-task-market-delivery.json) | 1 | 届ける | とどける | deliver | linked | [届ける](../../words/届ける.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-market-delivery](../../listening-tasks/n5-task-market-delivery.json) | 2 | 奥さん | おくさん | someone else's wife | linked | [奥さん](../../words/奥さん.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-market-delivery](../../listening-tasks/n5-task-market-delivery.json) | 3 | 荷物 | にもつ | parcel, luggage or load; the delivery here | linked | [荷物](../../words/荷物.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-offer-to-carry](../../listening-tasks/n5-task-offer-to-carry.json) | 1 | 荷物 | にもつ | bags; luggage; things being carried | linked | [荷物](../../words/荷物.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-offer-to-carry](../../listening-tasks/n5-task-offer-to-carry.json) | 2 | 一つ | ひとつ | one item | linked | [一つ](../../words/一つ.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-offer-to-carry](../../listening-tasks/n5-task-offer-to-carry.json) | 3 | 持ちましょうか | もちましょうか | shall I carry it?; an offer, here | linked | [持つ](../../words/持つ.md) | Volitional offer to carry a bag, not own it; offer gloss retained. |
| [n5-task-parcel-thanks](../../listening-tasks/n5-task-parcel-thanks.json) | 1 | 運ぶ | はこぶ | carry or transport | linked | [運ぶ](../../words/運ぶ.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-parcel-thanks](../../listening-tasks/n5-task-parcel-thanks.json) | 2 | 困る | こまる | be in difficulty | linked | [困る](../../words/困る.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-piano-room](../../listening-tasks/n5-task-piano-room.json) | 1 | 合唱 | がっしょう | choral singing | linked | [合唱](../../words/合唱.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-piano-room](../../listening-tasks/n5-task-piano-room.json) | 2 | 会館 | かいかん | community or public hall | linked | [会館](../../words/会館.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-piano-room](../../listening-tasks/n5-task-piano-room.json) | 3 | 楽譜 | がくふ | sheet music | local-only | - | No sheet-music card; a music card alone is not the written score. |
| [n5-task-post-office-parcel](../../listening-tasks/n5-task-post-office-parcel.json) | 1 | 住所 | じゅうしょ | address | linked | [住所](../../words/住所.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-post-office-parcel](../../listening-tasks/n5-task-post-office-parcel.json) | 2 | 送る | おくる | send | linked | [送る](../../words/送る.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-school-radio](../../listening-tasks/n5-task-school-radio.json) | 1 | 放送 | ほうそう | broadcast or announcement | linked | [放送](../../words/放送.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-school-radio](../../listening-tasks/n5-task-school-radio.json) | 2 | 運動会 | うんどうかい | school sports day | local-only | - | No school-sports-day card; 運動 is not this event. |
| [n5-task-school-radio](../../listening-tasks/n5-task-school-radio.json) | 3 | 給食 | きゅうしょく | school lunch | local-only | - | No school-lunch provision card; ordinary lunch alone is not this sense. |
| [n5-task-school-radio](../../listening-tasks/n5-task-school-radio.json) | 4 | 順番 | じゅんばん | order | linked | [順番](../../words/順番.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-stationery-location](../../listening-tasks/n5-task-stationery-location.json) | 1 | はさみ | はさみ | scissors | linked | [鋏](../../words/鋏.md) | Same scissors word/reading; card explicitly permits kana spelling. |
| [n5-task-stationery-location](../../listening-tasks/n5-task-stationery-location.json) | 2 | 引き出し | ひきだし | drawer | linked | [引き出し](../../words/引き出し.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-taking-a-photo](../../listening-tasks/n5-task-taking-a-photo.json) | 1 | 矢印 | やじるし | arrow marker; the generic instruction identifies the marked speaker | linked | [矢印](../../words/矢印.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-taking-a-photo](../../listening-tasks/n5-task-taking-a-photo.json) | 2 | こちら | こちら | this way; toward the speaker, here | linked | [こちら](../../words/こちら.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-taking-a-photo](../../listening-tasks/n5-task-taking-a-photo.json) | 3 | 写真を撮る | しゃしんをとる | take a photograph | linked | [撮る](../../words/撮る.md) | The card explicitly teaches taking a photograph with 写真を撮る. |
| [n5-task-taking-a-photo](../../listening-tasks/n5-task-taking-a-photo.json) | 4 | 見せる | みせる | show someone something | linked | [見せる](../../words/見せる.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-temperature-request](../../listening-tasks/n5-task-temperature-request.json) | 1 | 風が入る | かぜがはいる | wind comes in; there is a draft | local-only | - | Whole draft/wind-coming-in phrase has no card; a single component is incomplete. |
| [n5-task-train-seat](../../listening-tasks/n5-task-train-seat.json) | 1 | 席 | せき | seat | linked | [席](../../words/席.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-two-tickets](../../listening-tasks/n5-task-two-tickets.json) | 1 | 切符 | きっぷ | ticket | linked | [切符](../../words/切符.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-two-tickets](../../listening-tasks/n5-task-two-tickets.json) | 2 | 二枚 | にまい | two flat items, here tickets | linked | [枚](../../words/枚.md) | The card explicitly teaches 二枚 and the flat-item counter. |
| [n5-task-two-tickets](../../listening-tasks/n5-task-two-tickets.json) | 3 | 弟 | おとうと | younger brother | linked | [弟](../../words/弟.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-two-tickets](../../listening-tasks/n5-task-two-tickets.json) | 4 | 今度 | こんど | another time; next time, here | linked | [今度](../../words/今度.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-wet-floor](../../listening-tasks/n5-task-wet-floor.json) | 1 | 廊下 | ろうか | corridor | linked | [廊下](../../words/廊下.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-task-wet-floor](../../listening-tasks/n5-task-wet-floor.json) | 2 | 濡れる | ぬれる | get wet | linked | [ぬれる](../../words/ぬれる.md) | Same intransitive wet-state word/reading; floor example matches. |
| [n5-task-wet-floor](../../listening-tasks/n5-task-wet-floor.json) | 3 | 滑る | すべる | slip | linked | [滑る](../../words/滑る.md) | Same headword and contextual reading/sense in the existing card. |

## `listening/` per-tip decisions

| Package/passage | Tip | Surface | Reading | Contextual gloss (unchanged) | Decision | Canonical card | Reason |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| [n5-a-phone-message](../../listening/n5-a-phone-message.json) | 1 | 映画館 | えいがかん | cinema; movie theater | linked | [映画館](../../words/映画館.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-a-phone-message](../../listening/n5-a-phone-message.json) | 2 | 一時半 | いちじはん | half past one | local-only | - | No whole clock-time card; a single component cannot represent half past one. |
| [n5-a-phone-message](../../listening/n5-a-phone-message.json) | 3 | 電話 | でんわ | telephone; telephone call | linked | [電話](../../words/電話.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-a-rainy-morning](../../listening/n5-a-rainy-morning.json) | 1 | 自転車 | じてんしゃ | bicycle | linked | [自転車](../../words/自転車.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-a-rainy-morning](../../listening/n5-a-rainy-morning.json) | 2 | 傘 | かさ | umbrella | linked | [傘](../../words/傘.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-a-rainy-morning](../../listening/n5-a-rainy-morning.json) | 3 | 友達 | ともだち | friend | linked | [友達](../../words/友達.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-a-rainy-morning](../../listening/n5-a-rainy-morning.json) | 4 | 図書館 | としょかん | library | linked | [図書館](../../words/図書館.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-airport-message](../../listening/n5-airport-message.json) | 1 | 空港 | くうこう | airport | linked | [空港](../../words/空港.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-airport-message](../../listening/n5-airport-message.json) | 2 | 一階の出口 | いっかいのでぐち | the exit on the first floor | local-only | - | No whole floor-qualified exit card; do not add a partial component link. |
| [n5-airport-message](../../listening/n5-airport-message.json) | 3 | 駅 | えき | station | linked | [駅](../../words/駅.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-airport-message](../../listening/n5-airport-message.json) | 4 | 雨 | あめ | rain | linked | [雨](../../words/雨.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-asking-the-way](../../listening/n5-asking-the-way.json) | 1 | 図書館 | としょかん | library | linked | [図書館](../../words/図書館.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-asking-the-way](../../listening/n5-asking-the-way.json) | 2 | 角 | かど | corner of a street | linked | [角](../../words/角.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-asking-the-way](../../listening/n5-asking-the-way.json) | 3 | 郵便局 | ゆうびんきょく | post office | linked | [郵便局](../../words/郵便局.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-at-a-bus-stop](../../listening/n5-at-a-bus-stop.json) | 1 | 公園 | こうえん | park | linked | [公園](../../words/公園.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-at-a-bus-stop](../../listening/n5-at-a-bus-stop.json) | 2 | 病院 | びょういん | hospital | linked | [病院](../../words/病院.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-at-a-bus-stop](../../listening/n5-at-a-bus-stop.json) | 3 | 次のバス | つぎのバス | the next bus | local-only | - | No whole next-bus card; either single component is incomplete. |
| [n5-at-the-station](../../listening/n5-at-the-station.json) | 1 | 電車 | でんしゃ | train | linked | [電車](../../words/電車.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-at-the-station](../../listening/n5-at-the-station.json) | 2 | ホーム | ホーム | railway platform | linked | [ホーム](../../words/ホーム.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-at-the-station](../../listening/n5-at-the-station.json) | 3 | 海田 | かいた | Kaita, the destination name in this fictional timetable | local-only | - | Fictional destination name; not a canonical general-vocabulary item. |
| [n5-bakery-lunch](../../listening/n5-bakery-lunch.json) | 1 | カレーパン | カレーパン | curry-filled bread | local-only | - | No curry-filled-bread card; plain bread is not the whole food name. |
| [n5-bakery-lunch](../../listening/n5-bakery-lunch.json) | 2 | サンドイッチ | サンドイッチ | sandwich | linked | [サンドイッチ](../../words/サンドイッチ.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-bakery-lunch](../../listening/n5-bakery-lunch.json) | 3 | 持ってきました | もってきました | brought along | local-only | - | No directional bring card; 持つ alone omits bringing along. |
| [n5-before-dinner](../../listening/n5-before-dinner.json) | 1 | 並べて | ならべて | put in a row; arrange | linked | [並べる](../../words/並べる.md) | Te-form; arranging plates on the table. |
| [n5-before-dinner](../../listening/n5-before-dinner.json) | 2 | 四枚 | よんまい | four flat items | linked | [枚](../../words/枚.md) | Productive flat-item counter with four plates; number stays in the tip. |
| [n5-before-dinner](../../listening/n5-before-dinner.json) | 3 | 魚を焼きます | さかなをやきます | cook or grill fish | linked | [焼く](../../words/焼く.md) | Polite cooking/grilling sense; fish remains the contextual object. |
| [n5-before-the-lesson](../../listening/n5-before-the-lesson.json) | 1 | 最初に | さいしょに | first | linked | [最初](../../words/最初.md) | The card explicitly teaches 最初に for the first action. |
| [n5-before-the-lesson](../../listening/n5-before-the-lesson.json) | 2 | 教科書 | きょうかしょ | textbook | linked | [教科書](../../words/教科書.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-before-the-lesson](../../listening/n5-before-the-lesson.json) | 3 | 集めます | あつめます | collect | linked | [集める](../../words/集める.md) | Polite transitive collect; the teacher collects papers. |
| [n5-birthday-visit](../../listening/n5-birthday-visit.json) | 1 | 二十日 | はつか | the twentieth | linked | [二十日](../../words/二十日.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-birthday-visit](../../listening/n5-birthday-visit.json) | 2 | 二十一日 | にじゅういちにち | the twenty-first | local-only | - | No twenty-first-date card; do not substitute a different date. |
| [n5-birthday-visit](../../listening/n5-birthday-visit.json) | 3 | 用意します | よういします | prepare | linked | [用意](../../words/用意.md) | Polite 用意する; preparing drinks, not beginning the celebration. |
| [n5-buying-a-shirt](../../listening/n5-buying-a-shirt.json) | 1 | 弟 | おとうと | younger brother | linked | [弟](../../words/弟.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-buying-a-shirt](../../listening/n5-buying-a-shirt.json) | 2 | 千五百円 | せんごひゃくえん | 1,500 yen | local-only | - | No whole 1500-yen amount card; component numbers/currency are incomplete. |
| [n5-buying-a-shirt](../../listening/n5-buying-a-shirt.json) | 3 | 渡します | わたします | hand over; give | linked | [渡す](../../words/渡す.md) | Polite hand-over sense; giving the shirt to the brother. |
| [n5-buying-fruit](../../listening/n5-buying-fruit.json) | 1 | 甘い | あまい | sweet | linked | [甘い](../../words/甘い.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-buying-fruit](../../listening/n5-buying-fruit.json) | 2 | 三つ | みっつ | three items | linked | [三つ](../../words/三つ.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-buying-fruit](../../listening/n5-buying-fruit.json) | 3 | 開いています | あいています | is open | linked | [開く](../../words/開く.md) | あく, not ひらく; resulting open state of the shop/clinic. |
| [n5-buying-notebooks](../../listening/n5-buying-notebooks.json) | 1 | 三冊 | さんさつ | three books or notebooks | local-only | - | No 冊 counter card; 冊子 is a booklet, not the counter. |
| [n5-buying-notebooks](../../listening/n5-buying-notebooks.json) | 2 | 一冊 | いっさつ | one book or notebook | local-only | - | No 冊 counter card; 冊子 is a booklet, not the counter. |
| [n5-buying-notebooks](../../listening/n5-buying-notebooks.json) | 3 | 袋 | ふくろ | bag | linked | [袋](../../words/袋.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-changing-a-haircut](../../listening/n5-changing-a-haircut.json) | 1 | 髪を切りたい | かみをきりたい | want to have one's hair cut | linked | [切る](../../words/切る.md) | Desiderative cutting of hair; contextual haircut wording retained. |
| [n5-changing-a-haircut](../../listening/n5-changing-a-haircut.json) | 2 | 十五日 | じゅうごにち | the fifteenth | local-only | - | No fifteenth-date card; do not substitute a different date. |
| [n5-changing-a-haircut](../../listening/n5-changing-a-haircut.json) | 3 | 十六日 | じゅうろくにち | the sixteenth | local-only | - | No sixteenth-date card; do not substitute a different date. |
| [n5-classroom-books](../../listening/n5-classroom-books.json) | 1 | 戻してください | もどしてください | please put back | linked | [戻す](../../words/戻す.md) | Te-form request to put books back, not intransitive returning. |
| [n5-classroom-books](../../listening/n5-classroom-books.json) | 2 | 棚 | たな | shelf | linked | [棚](../../words/棚.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-classroom-books](../../listening/n5-classroom-books.json) | 3 | 椅子 | いす | chair | linked | [いす](../../words/いす.md) | Same chair word/reading; card explicitly teaches the 椅子 spelling. |
| [n5-classroom-supplies](../../listening/n5-classroom-supplies.json) | 1 | 貸してください | かしてください | please lend me | linked | [貸す](../../words/貸す.md) | Polite request to lend the pen; lender/borrower direction retained. |
| [n5-classroom-supplies](../../listening/n5-classroom-supplies.json) | 2 | 二枚 | にまい | two flat items | linked | [枚](../../words/枚.md) | The card explicitly teaches 二枚 and the flat-item counter. |
| [n5-classroom-supplies](../../listening/n5-classroom-supplies.json) | 3 | 返します | かえします | return something | linked | [返す](../../words/返す.md) | Polite transitive return of the borrowed pen. |
| [n5-clinic-call](../../listening/n5-clinic-call.json) | 1 | 開いています | あいています | is open | linked | [開く](../../words/開く.md) | あく, not ひらく; resulting open state of the shop/clinic. |
| [n5-clinic-call](../../listening/n5-clinic-call.json) | 2 | 先に | さきに | first; beforehand | linked | [先](../../words/先.md) | Earlier in a sequence; call before visiting the clinic. |
| [n5-clinic-call](../../listening/n5-clinic-call.json) | 3 | 前に来た時 | まえにきたとき | when you came before | local-only | - | Whole previous-visit expression has no card; 来る alone omits the time relation. |
| [n5-during-a-flight](../../listening/n5-during-a-flight.json) | 1 | 冷たい水 | つめたいみず | cold water | linked | [水](../../words/水.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-during-a-flight](../../listening/n5-during-a-flight.json) | 2 | 朝ご飯 | あさごはん | breakfast | linked | [朝ごはん](../../words/朝ごはん.md) | Same breakfast word/reading; card explicitly teaches this spelling. |
| [n5-during-a-flight](../../listening/n5-during-a-flight.json) | 3 | あと十分 | あとじゅっぷん | ten more minutes; in ten minutes | local-only | - | No whole ten-more-minutes expression card; do not substitute the じゅうぶん sense. |
| [n5-evening-chores](../../listening/n5-evening-chores.json) | 1 | 拭いて | ふいて | wipe | linked | [拭く](../../words/拭く.md) | Te-form of wiping; table surface. |
| [n5-evening-chores](../../listening/n5-evening-chores.json) | 2 | お姉ちゃん | おねえちゃん | big sister; addressing one's older sister | local-only | - | No affectionate お姉ちゃん address card; preserve its suffix/register locally. |
| [n5-evening-chores](../../listening/n5-evening-chores.json) | 3 | 終わりました | おわりました | finished | linked | [終わる](../../words/終わる.md) | Polite past; homework has finished. |
| [n5-family-breakfast](../../listening/n5-family-breakfast.json) | 1 | 卵 | たまご | egg | linked | [卵](../../words/卵.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-family-breakfast](../../listening/n5-family-breakfast.json) | 2 | 二つ | ふたつ | two items | linked | [二つ](../../words/二つ.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-family-breakfast](../../listening/n5-family-breakfast.json) | 3 | ご飯 | ごはん | rice; here, cooked rice | linked | [ご飯](../../words/ご飯.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-first-class](../../listening/n5-first-class.json) | 1 | 学生 | がくせい | student | linked | [学生](../../words/学生.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-first-class](../../listening/n5-first-class.json) | 2 | 銀行 | ぎんこう | bank | linked | [銀行](../../words/銀行.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-first-class](../../listening/n5-first-class.json) | 3 | 初めて | はじめて | for the first time | linked | [初めて](../../words/初めて.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-first-class](../../listening/n5-first-class.json) | 4 | 喫茶店 | きっさてん | cafe; coffee shop | linked | [喫茶店](../../words/喫茶店.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-group-poster](../../listening/n5-group-poster.json) | 1 | 字 | じ | written characters; words | linked | [字](../../words/字.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-group-poster](../../listening/n5-group-poster.json) | 2 | 絵を描きます | えをかきます | draw pictures | linked | [描く](../../words/描く.md) | Card explicitly teaches かく as well as えがく; drawing a picture. |
| [n5-group-poster](../../listening/n5-group-poster.json) | 3 | 使いましょう | つかいましょう | let's use | linked | [使う](../../words/使う.md) | Volitional suggestion to use the white paper. |
| [n5-home-movie](../../listening/n5-home-movie.json) | 1 | 怖い | こわい | scary | linked | [怖い](../../words/怖い.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-home-movie](../../listening/n5-home-movie.json) | 2 | 苦手 | にがて | not good at; uncomfortable with | linked | [苦手](../../words/苦手.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-home-movie](../../listening/n5-home-movie.json) | 3 | 三人分 | さんにんぶん | enough for three people | local-only | - | No three-person-portion expression card; person/count alone is incomplete. |
| [n5-laundry-day](../../listening/n5-laundry-day.json) | 1 | 干します | ほします | hang out to dry | linked | [干す](../../words/干す.md) | Polite transitive hang out to dry; clothes. |
| [n5-laundry-day](../../listening/n5-laundry-day.json) | 2 | 乾いていません | かわいていません | are not dry | linked | [乾く](../../words/乾く.md) | Negative resulting dry state; clothes are not dry. |
| [n5-laundry-day](../../listening/n5-laundry-day.json) | 3 | 片付けたい | かたづけたい | want to tidy up; get things sorted out | linked | [片付ける](../../words/片付ける.md) | Desiderative tidy/put-away sense in the laundry context. |
| [n5-library-return-date](../../listening/n5-library-return-date.json) | 1 | 七日 | なのか | the seventh | linked | [七日](../../words/七日.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-library-return-date](../../listening/n5-library-return-date.json) | 2 | 八日 | ようか | the eighth | linked | [八日](../../words/八日.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-library-return-date](../../listening/n5-library-return-date.json) | 3 | 返しに | かえしに | in order to return | linked | [返す](../../words/返す.md) | Verb stem plus purpose に; returning the library book. |
| [n5-library-visit](../../listening/n5-library-visit.json) | 1 | 図書館 | としょかん | library | linked | [図書館](../../words/図書館.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-library-visit](../../listening/n5-library-visit.json) | 2 | 二階 | にかい | second floor | local-only | - | No second-floor card; 二階建て describes a two-storey building, not this floor. |
| [n5-library-visit](../../listening/n5-library-visit.json) | 3 | 言葉 | ことば | word; expression | linked | [言葉](../../words/言葉.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-library-visit](../../listening/n5-library-visit.json) | 4 | 友達 | ともだち | friend | linked | [友達](../../words/友達.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-lost-umbrella](../../listening/n5-lost-umbrella.json) | 1 | 傘 | かさ | umbrella | linked | [傘](../../words/傘.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-lost-umbrella](../../listening/n5-lost-umbrella.json) | 2 | 入口 | いりぐち | entrance | linked | [入口](../../words/入口.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-lost-umbrella](../../listening/n5-lost-umbrella.json) | 3 | 妹 | いもうと | younger sister | linked | [妹](../../words/妹.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-meeting-a-visitor](../../listening/n5-meeting-a-visitor.json) | 1 | ズボン | ズボン | trousers | linked | [ズボン](../../words/ズボン.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-meeting-a-visitor](../../listening/n5-meeting-a-visitor.json) | 2 | 西口 | にしぐち | west exit | linked | [西口](../../words/西口.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-meeting-a-visitor](../../listening/n5-meeting-a-visitor.json) | 3 | 三時十分 | さんじじゅっぷん | ten past three | local-only | - | No whole 3:10 clock-time card; component numbers alone are incomplete. |
| [n5-morning-walk](../../listening/n5-morning-walk.json) | 1 | 散歩しました | さんぽしました | took a walk | linked | [散歩](../../words/散歩.md) | Past polite 散歩する, explicitly taught by the card. |
| [n5-morning-walk](../../listening/n5-morning-walk.json) | 2 | 涼しかった | すずしかった | was cool | linked | [涼しい](../../words/涼しい.md) | Past adjective; pleasantly cool morning weather. |
| [n5-morning-walk](../../listening/n5-morning-walk.json) | 3 | 夕方 | ゆうがた | evening; late afternoon | linked | [夕方](../../words/夕方.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-picking-up-photos](../../listening/n5-picking-up-photos.json) | 1 | 六枚 | ろくまい | six flat items; here, photo prints | linked | [枚](../../words/枚.md) | Productive flat-item counter; six photo prints, not six photographs taken. |
| [n5-picking-up-photos](../../listening/n5-picking-up-photos.json) | 2 | 取りに行きます | とりにいきます | go to collect | local-only | - | No go-to-collect expression card; 取る alone does not teach the motion/purpose expression. |
| [n5-picking-up-photos](../../listening/n5-picking-up-photos.json) | 3 | 昨日の紙 | きのうのかみ | yesterday's slip | local-only | - | Contextual yesterday's slip expression; plain 紙 does not identify this reference. |
| [n5-rain-and-tennis](../../listening/n5-rain-and-tennis.json) | 1 | 外 | そと | outside | linked | [外](../../words/外.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-rain-and-tennis](../../listening/n5-rain-and-tennis.json) | 2 | お菓子 | おかし | snacks; sweets | linked | [お菓子](../../words/お菓子.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-rain-and-tennis](../../listening/n5-rain-and-tennis.json) | 3 | 昼ご飯 | ひるごはん | lunch | linked | [昼御飯](../../words/昼御飯.md) | Same lunch word/reading; card explicitly teaches this spelling. |
| [n5-returning-a-notebook](../../listening/n5-returning-a-notebook.json) | 1 | 借りました | かりました | borrowed | linked | [借りる](../../words/借りる.md) | Past polite borrowing of the notebook, not lending. |
| [n5-returning-a-notebook](../../listening/n5-returning-a-notebook.json) | 2 | 図書室 | としょしつ | school library; library room | local-only | - | No library-room card; 図書館 is a related but distinct headword. |
| [n5-returning-a-notebook](../../listening/n5-returning-a-notebook.json) | 3 | 花の絵 | はなのえ | picture of a flower | local-only | - | No whole flower-picture expression card; do not add a partial component link. |
| [n5-shoes-at-the-door](../../listening/n5-shoes-at-the-door.json) | 1 | 玄関 | げんかん | entrance area | linked | [玄関](../../words/玄関.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-shoes-at-the-door](../../listening/n5-shoes-at-the-door.json) | 2 | 汚い | きたない | dirty | linked | [汚い](../../words/汚い.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-shoes-at-the-door](../../listening/n5-shoes-at-the-door.json) | 3 | 床 | ゆか | floor | linked | [床](../../words/床.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-small-restaurant](../../listening/n5-small-restaurant.json) | 1 | 店 | みせ | shop; here, restaurant | linked | [店](../../words/店.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-small-restaurant](../../listening/n5-small-restaurant.json) | 2 | お水 | おみず | water, with a polite prefix | linked | [水](../../words/水.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
| [n5-small-restaurant](../../listening/n5-small-restaurant.json) | 3 | 窓のそば | まどのそば | by the window | local-only | - | No whole by-the-window expression card; 窓 alone omits the location relation. |
| [n5-small-restaurant](../../listening/n5-small-restaurant.json) | 4 | 少しお待ちください | すこしおまちください | please wait a moment | linked | [待つ](../../words/待つ.md) | Polite request to wait; contextual short-wait modifier retained. |
| [n5-swimming-day](../../listening/n5-swimming-day.json) | 1 | 泳いで | およいで | swim; swimming | linked | [泳ぐ](../../words/泳ぐ.md) | Te-form; physical swimming in the pool. |
| [n5-swimming-day](../../listening/n5-swimming-day.json) | 2 | 一時間 | いちじかん | one hour | linked | [時間](../../words/時間.md) | The card explicitly teaches hour durations and 一時間半. |
| [n5-swimming-day](../../listening/n5-swimming-day.json) | 3 | 長く | ながく | for a long time | linked | [長い](../../words/長い.md) | Adverbial duration form explicitly taught by the card. |
| [n5-weekend-plans](../../listening/n5-weekend-plans.json) | 1 | 暇 | ひま | free; having spare time | linked | [暇](../../words/暇.md) | Same headword and contextual reading/sense in the existing card. |
| [n5-weekend-plans](../../listening/n5-weekend-plans.json) | 2 | おにぎり | おにぎり | rice ball | local-only | - | No rice-ball card; ご飯 is an ingredient/meal, not the prepared food. |
| [n5-weekend-plans](../../listening/n5-weekend-plans.json) | 3 | 駅の前 | えきのまえ | in front of the station | linked | [駅](../../words/駅.md) | Retained reviewed existing link; contextual qualifiers remain in the tip. |
