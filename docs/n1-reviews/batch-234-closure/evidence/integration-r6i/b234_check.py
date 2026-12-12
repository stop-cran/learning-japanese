"""Use the B226 checks with B234 counts, Type probes, both JLPT pools and two selected prompts across four members."""
import sys
from b234_records import F

s=(F/"b226_check.py").read_text("utf8").replace("b226","b234").replace("B226","B234").replace("batch-226","batch-234").replace('"226"','"234"')
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
sub('==2 and len(L["requiredReciprocalPairs"])==4 and len(L["readingDispositions"])==4','==5 and len(L["requiredReciprocalPairs"])==8 and len(L["readingDispositions"])==13')
sub('"len(words) == 1 and len(members) == 2"','"len(words) == 5 and len(members) == 4"')
sub('on four frozen source readings','on thirteen frozen source readings')
sub('("5835","5896")','("5835","5927")')
sub('The target is the new word 綾織り; inspect the actual options and both selection directions.','The five targets are the new words 諒とする, 啓迪, 輔翼, 遥か and 遥拝; inspect the actual options and both selection directions.')
a=s.index('    cases={"綾織り"');b=s.index("\n'''",a)
s=s[:a]+'    cases={"諒とする":["諒とする","りょうとする","リョウトスル","了とする","諒する","了承","承知","諒"],"啓迪":["啓迪","けいてき","ケイテキ","啓発","指導","啓","迪","啓適"],"輔翼":["輔翼","ほよく","ホヨク","補翼","扶翼","補佐","輔佐","輔"],"遥か":["遥か","はるか","ハルカ","遙か","遥","遠い","遠く","遥かに"],"遥拝":["遥拝","ようはい","ヨウハイ","遙拝","参拝","拝む","遥","拝"],"承知":["諒とする"],"納得":["諒とする"],"認める":["諒とする"],"啓発":["啓迪"],"指導":["啓迪"],"補佐":["輔翼"],"援助":["輔翼"],"遠い":["遥か"],"遠く":["遥か"],"昔":["遥か"],"拝む":["遥拝"],"崇拝":["遥拝"],"ちょっと":["少し"],"にわたって":["に亘って"],"ぜひ":["是非"],"ぜひとも":["是非共"]}'+s[b:]
sub('if stage!="r1" and mode in ("km","kr"):','if mode in ("km","kr"):')
# Members declare their own selected prompts (諒 りょう, 迪 てき); 輔 and 遥 have none: two prompts, not one per member.
P='"promptCount == "+str(sum(len(r["onKeys"])+len(r["kunKeys"]) for r in L["curatedProjection"]))'
edits=(('"len(added) == "+str(len(new))','"len(added) == "+str(len({r["article"] for r in new}))'),('"promptCount == "+str(n)',P),('"{n} selected prompts;','"2 selected prompts across {n} members (諒 リョウ and 迪 テキ; 輔 and 遥 recognition only);'))
sub('("on ten frozen source readings","on thirteen frozen source readings"),','("on ten frozen source readings","on thirteen frozen source readings"),'+"".join(repr(e)+"," for e in edits))
# B228/B230 integration pattern: an integration merge's first parent is the signed candidate and its second
# parent is the moved public main; downstream single-parent checks then use the merge's ^2.
sub('assert S["base"]==B and git("rev-parse",C+"^").decode().strip()==B','''merge="reviewed" in S
if merge:
    import b234_records
    assert S["selectionBase"]==b234_records.S and S["previousBase"]==B and git("rev-parse",C+"^1").decode().strip()==S["reviewed"]
    assert git("rev-parse",C+"^2").decode().strip()==S["base"]
    B=b234_records.B=S["base"]
suf="^2" if merge else "^"
assert S["base"]==B and git("rev-parse",C+suf).decode().strip()==B
def parents(s):
    if not merge:return s
    for a in ('C+"^"','c+"^"'):s=s.replace(a,a[:-2]+suf+'"')
    assert '+"^"' not in s
    return s''')
sub('exec(compile(s,"b234_"+mode,"exec")','exec(compile(parents(s),"b234_"+mode,"exec")')
exec(compile(s,"b234_check_effective","exec"))
