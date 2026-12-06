B206 correctness addendum. Snapshot is unchanged at 27f0c05ca057d1db4e4dd7b48db6dc40bda6da3e. My original report stands except where this addendum corrects it. All work was read-only, one tool call at a time. Reviewer self-reports as Claude Opus 5.5 (Anthropic); this is a self-reported label.

1. COVERAGE CORRECTION
I have now read comparison-03.txt lines 330–336, so 大's Notes and Metadata are complete.
- Complete comparison article bodies: 24.
  - Kanji (6): 喜, 土, 圭, 夏, 鴻, 大.
  - Words (18): 慰める, 文学, 星, 春, 楽しい, 楽しむ, 盛ん, 穏やか, 立派, すばらしい, グランド, 一月, 落ち着く, 見事, 許す, 豪華, 邸宅, 鎮める.
- Partial or incidental reads, not credited: 膨大, 冷静 and 高層 (chunk tails only).
- My earlier "19" was wrong. The snapshot and contract files were fully delivered, as you said.

2. NARROWING ON 壮大 AND 広い
I did not read the 壮大 or 広い article bodies. My statement rests only on JMdict families 1399430 and 1278410, which agree with the new cards' contrasts. I make no claim that the new cards agree with those actual articles; that comparison is unreviewed.

3. FRESH PUBLISHER CHECKS (kotobank, fetched this pass; short clauses only)
- 奎 (488047)
  - 字通: [字形] 形声, "声符は圭"; "奎星があり、文運を掌る".
  - Daijisen: "二十八宿の一"; "文章をつかさどる星座". Nikkoku agrees.
  - 二十八宿 (591810), Daijisen: "月・太陽などの位置を示すために". This confirms the Moon/Sun-locating claim.
  - Caveat: the 大 part of "大 + 圭" is a glyph decomposition. 字通 states only the phonetic 圭. Not an error.
  - VERIFIED, fresh.
- 嬉 (472022)
  - 字通: 形声, "声符は喜"; 訓義 1 "たのしむ", 2 "たわむれる、あそぶ".
  - Daijisen: ［訓］うれしい; "遊び喜ぶ".
  - VERIFIED, fresh. Note that 字通 訓義 3 lists うつくしい. That bears only on the existing reading_options observation, not on article correctness.
- 孟 (644801)
  - 字通: 会意 "子＋皿。生まれた子に産湯をつかわせている形"; leads to 孟初 and 孟長; 字音 includes "ボウ（バウ）".
  - Daijisen: senses for eldest sibling, the start of each season, and 孟子.
  - VERIFIED, fresh.
- 宏 (493812)
  - 字通: 形声, 声符 "(こう)" with "肱を張った形"; 説文 "屋深きなり" refers to "深広の建物".
  - Daijisen: ［訓］ひろい ひろげる.
  - VERIFIED, fresh, with one limit: 字通 renders the phonetic as a gaiji image (119042.gif), which I did not view. 厷 is inferred from the reading こう and the 肱 description, not from glyph evidence.
- 宥 (650178)
  - 字通: 形声, 声符 "（有）"; 説文 "宥免することをいう".
  - Daijisen: ［訓］ゆるす なだめる; sense 1 "大目に見て許す".
  - VERIFIED, fresh.
- 孟春 (644964)
  - Daijisen: "春の初め。初春。また、陰暦正月の異称".
  - VERIFIED, fresh.
- 宏壮 (496248, headword 広壮／×宏壮)
  - Daijisen: "建物などが、広大で、りっぱなこと"; 「―な邸宅」. The building sense is VERIFIED, fresh.
  - The formal or literary register qualification is not labeled in Daijisen. I have no fresh headed source for it, so that qualification is UNVERIFIED. Missing evidence: a headed source carrying a register label.
  - The 表外 × mark on 宏 is consistent with presenting 広壮 as the common spelling.
- 宥める (588864)
  - Daijisen sense 1: "怒りや不満などをやわらげ静める".
  - Daijisen sense 2: "罪などに対して寛大な処置をとる", attested from the Soga monogatari.
  - Nikkoku orders 罪人を穏やかに取り扱う first and 静める third.
  - VERIFIED, fresh.
- Not fetched; still carried only: 嬉しい (442277), 嬉々 (weblio), 宥和 (651362), 容 (652695). Claims that rest solely on these remain carried evidence. I did not establish any defect in them.

4. 孟子
I retract "proper name" as a sufficient policy justification.
- Lexical correctness: Nikkoku もう‐し【孟子】 says "古くは「もうじ」とも", so the older もうじ reading is attested. Daijisen heads the word もうし. もうし is lexically correct.
- Selector safety: native-word-reading-stdout-01 line 1 shows "sensitivity 孟子 もうじ 64 64". The isolated tagged control exposes the attested もうじ as a wrong option in every draw. 孟春 is the installed card; its lines 6–9 show 0 failures.
- So the evidence supports rejecting 孟子 as a support on selector-safety grounds (an attested reading served as a distractor), not because it is a proper noun.
- I leave the policy decision to the consistency reviewer. My earlier optional note on kanji/孟.md:44 is unaffected.

S17
The packet's source-replacementSourceAddendum-01.txt line 32 records https://kotobank.jp/word/%E4%BA%8C%E5%8D%81%E5%AE%BF-591810, which decodes to 二十宿 with no 八.
The live entry 591810 resolves to the Daijisen headword 【二十八宿】 (にじゅうはっ‐しゅく). The articles' URL encodes 二十八宿 correctly. My observation stands: only the source-record URL slug is wrong, and the ID still lands on the right entry. This remains optional.

VERDICT CHANGES
- words/宏壮.md: correctness changes from CLEAN to UNVERIFIED, limited to the formal/literary register qualification. The building sense and the 広壮 spelling relationship are verified.
- kanji/宏.md: correctness stays CLEAN, with the 厷 glyph limit noted above.
- All other new articles and retained deltas are unchanged: correctness CLEAN, scoped coverage CLEAN.
- The new fresh evidence above replaces the carried basis for the 奎, 嬉, 孟, 宏, 宥, 孟春 and 宥める claims.