"""Use the B226 checks with B239 counts, Type probes, both JLPT pools and no selected prompts across four members."""
import sys
from b239_records import F
# r8 (consistency delta-r7 N1) withdraws 栄華: five words, ten pairs and no 栄華 Type target.
R8=sys.argv[2] not in ("r1","r2","r3","r4","r5","r6","r7")

s=(F/"b226_check.py").read_text("utf8").replace("b226","b239").replace("B226","B239").replace("batch-226","batch-239").replace('"226"','"239"')
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
sub('==2 and len(L["requiredReciprocalPairs"])==4 and len(L["readingDispositions"])==4','==4 and len(L["requiredReciprocalPairs"])=='+('10' if R8 else '12')+' and len(L["readingDispositions"])==12')
sub('"len(words) == 1 and len(members) == 2"','"len(words) == '+('5' if R8 else '6')+' and len(members) == 4"')
sub('on four frozen source readings','on twelve frozen source readings')
sub('("5835","5896")','("5835","5949")')
sub('The target is the new word 綾織り; inspect the actual options and both selection directions.','The five targets are the new words 錯綜, 聡明, 経綸 and 栄耀 and the near-synonym repair word 錯雑; inspect the actual options and both selection directions.' if R8 else 'The six targets are the new words 錯綜, 聡明, 経綸 and 栄耀 and the near-synonym repair words 錯雑 and 栄華; inspect the actual options and both selection directions.')
a=s.index('    cases={"綾織り"');b=s.index("\n'''",a)
CASES='    cases={"錯綜":["錯綜","さくそう","サクソウ","錯そう","錯雑","交錯","複雑","混乱","さくぞう"],"聡明":["聡明","そうめい","ソウメイ","聰明","賢明","けんめい","賢い","利口","総明"],"経綸":["経綸","けいりん","ケイリン","競輪","経営","政治","治める","けいろん"],"栄耀":["栄耀","えいよう","エイヨウ","えよう","栄養","栄華","贅沢","繁栄","栄耀栄華"],"錯雑":["錯雑","さくざつ","サクザツ","錯ざつ","錯綜","複雑","混乱","煩雑","さくさつ"],"栄華":["栄華","えいが","エイガ","栄花","えいか","映画","栄耀","贅沢","繁栄","栄耀栄華"],"複雑":["錯綜","錯雑"],"混乱":["錯綜","錯雑"],"賢い":["聡明"],"利口":["聡明"],"政治":["経綸"],"治める":["経綸"],"栄養":["栄耀"],"贅沢":["栄耀","栄華"],"繁栄":["栄耀","栄華"],"ちょっと":["少し"],"にわたって":["に亘って"],"ぜひ":["是非"],"ぜひとも":["是非共"]}'
# r8 keeps 栄華 as a typed answer for 栄耀, 贅沢 and 繁栄 (graded Wrong; no card) but drops it as a Type target.
if R8:CASES=CASES.replace('"栄華":["栄華","えいが","エイガ","栄花","えいか","映画","栄耀","贅沢","繁栄","栄耀栄華"],','')
s=s[:a]+CASES+s[b:]
sub('if stage!="r1" and mode in ("km","kr"):','if mode in ("km","kr"):')
NEW='list({r["article"]:r for r in L["supportMappings"]+L["supplementaryMappings"] if r["newArticle"]}.values())'
sub('    heads=sorted({r["article"][6:-3] for r in L["supportMappings"]})','    heads=sorted({r["article"][6:-3] for r in '+NEW+'})')
# 綜, 綸, 耀 and 聡 declare empty quizOnyomi and quizKunyomi: the reading witness asks no new prompt.
P='"promptCount == "+str(sum(len(r["onKeys"])+len(r["kunKeys"]) for r in L["curatedProjection"]))'
edits=(('new=[r for r in L["supportMappings"] if r["newArticle"]]','new='+NEW),('"len(added) == "+str(len(new))','"len(added) == "+str(len({r["article"] for r in new}))'),('"promptCount == "+str(n)',P),('"{n} selected prompts;','"0 selected prompts across {n} members (綜, 綸, 耀 and 聡 recognition only);'))
sub('("on ten frozen source readings","on twelve frozen source readings"),','("on ten frozen source readings","on twelve frozen source readings"),'+"".join(repr(e)+"," for e in edits))
# B228/B230 integration pattern: an integration merge's first parent is the signed candidate and its second
# parent is the moved public main; downstream single-parent checks then use the merge's ^2.
sub('assert S["base"]==B and git("rev-parse",C+"^").decode().strip()==B','''merge="reviewed" in S
if merge:
    import b239_records
    assert S["selectionBase"]==b239_records.S and S["previousBase"]==B and git("rev-parse",C+"^1").decode().strip()==S["reviewed"]
    assert git("rev-parse",C+"^2").decode().strip()==S["base"]
    B=b239_records.B=S["base"]
suf="^2" if merge else "^"
assert S["base"]==B and git("rev-parse",C+suf).decode().strip()==B
def parents(s):
    if not merge:return s
    for a in ('C+"^"','c+"^"'):s=s.replace(a,a[:-2]+suf+'"')
    assert '+"^"' not in s
    return s''')
sub('exec(compile(s,"b239_"+mode,"exec")','exec(compile(parents(s),"b239_"+mode,"exec")')
exec(compile(s,"b239_check_effective","exec"))
