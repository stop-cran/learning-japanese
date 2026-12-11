"""Use the B226 checks with B231 counts, Type probes, both JLPT pools and six selected prompts across five members."""
import sys
from b231_records import F

s=(F/"b226_check.py").read_text("utf8").replace("b226","b231").replace("B226","B231").replace("batch-226","batch-231").replace('"226"','"231"')
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
sub('==2 and len(L["requiredReciprocalPairs"])==4 and len(L["readingDispositions"])==4','==8 and len(L["requiredReciprocalPairs"])==13 and len(L["readingDispositions"])==14')
sub('"len(words) == 1 and len(members) == 2"','"len(words) == 8 and len(members) == 5"')
sub('on four frozen source readings','on fourteen frozen source readings')
sub('("5835","5896")','("5835","5912")')
sub('The target is the new word 綾織り; inspect the actual options and both selection directions.','The eight targets are the new words 萌芽, 萌える, 秋萩, 葵, 山葵, 蒼白, 蓮 and 蓮華; inspect the actual options and both selection directions.')
a=s.index('    cases={"綾織り"');b=s.index("\n'''",a)
s=s[:a]+'''    cases={"萌芽":["萌芽","ほうが","ホウガ","邦画","方が","発芽","芽生え","芽","萌え"],"萌える":["萌える","もえる","モエル","燃える","萌え","萌す","芽生える"],"秋萩":["秋萩","あきはぎ","アキハギ","萩","はぎ","秋","お萩"],"葵":["葵","あおい","アオイ","青い","向日葵","立葵","花"],"山葵":["山葵","わさび","ワサビ","わさひ","山","葵"],"蒼白":["蒼白","そうはく","ソウハク","青白い","真っ青","真っ白","蒼い"],"蓮":["蓮","はす","ハス","斜","睡蓮","蓮根","はちす"],"蓮華":["蓮華","れんげ","レンゲ","蓮花","匙","さじ","蓮華草","散り蓮華"],"邦画":["萌芽"],"芽":["萌芽"],"燃える":["萌える"],"秋":["秋萩"],"青":["葵","蒼白"],"青い":["葵","蒼白"],"山":["山葵"],"青白い":["蒼白"],"真っ青":["蒼白"],"斜":["蓮"],"さじ":["蓮華"],"花":["秋萩","葵","蓮","蓮華"],"植物":["秋萩","葵","山葵","蓮"],"草":["秋萩"],"ちょっと":["少し"],"にわたって":["に亘って"],"ぜひ":["是非"],"ぜひとも":["是非共"]}'''+s[b:]
sub('if stage!="r1" and mode in ("km","kr"):','if mode in ("km","kr"):')
# Each member declares its own selected prompts (萌 ほう, 萩 はぎ, 葵 あおい, 蒼 そう, 蓮 れん and はす): six prompts, not one per member.
P='"promptCount == "+str(sum(len(r["onKeys"])+len(r["kunKeys"]) for r in L["curatedProjection"]))'
edits=(('"len(added) == "+str(len(new))','"len(added) == "+str(len({r["article"] for r in new}))'),('"promptCount == "+str(n)',P),('"{n} selected prompts;','"6 selected prompts across {n} members (萌 ホウ, 萩 はぎ, 葵 あおい, 蒼 ソウ, 蓮 レン and はす);'))
sub('("on ten frozen source readings","on fourteen frozen source readings"),','("on ten frozen source readings","on fourteen frozen source readings"),'+"".join(repr(e)+"," for e in edits))
# B228/B230 integration pattern: an integration merge's first parent is the signed candidate and its second
# parent is the moved public main; downstream single-parent checks then use the merge's ^2.
sub('assert S["base"]==B and git("rev-parse",C+"^").decode().strip()==B','''merge="reviewed" in S
if merge:
    import b231_records
    assert S["selectionBase"]==b231_records.S and S["previousBase"] in (B,"2f706df9821c0d293aa6eecc10d025319b9eca71") and git("rev-parse",C+"^1").decode().strip()==S["reviewed"]
    assert git("rev-parse",C+"^2").decode().strip()==S["base"]
    B=b231_records.B=S["base"]
suf="^2" if merge else "^"
assert S["base"]==B and git("rev-parse",C+suf).decode().strip()==B
def parents(s):
    if not merge:return s
    for a in ('C+"^"','c+"^"'):s=s.replace(a,a[:-2]+suf+'"')
    assert '+"^"' not in s
    return s''')
sub('exec(compile(s,"b231_"+mode,"exec")','exec(compile(parents(s),"b231_"+mode,"exec")')
exec(compile(s,"b231_check_effective","exec"))
