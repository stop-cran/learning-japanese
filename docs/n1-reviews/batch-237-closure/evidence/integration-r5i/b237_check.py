"""Use the B226 checks with B237 counts, Type probes, both JLPT pools and two selected prompts across five members."""
import sys
from b237_records import F

s=(F/"b226_check.py").read_text("utf8").replace("b226","b237").replace("B226","B237").replace("batch-226","batch-237").replace('"226"','"237"')
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
sub('==2 and len(L["requiredReciprocalPairs"])==4 and len(L["readingDispositions"])==4','==5 and len(L["requiredReciprocalPairs"])==9 and len(L["readingDispositions"])==14')
sub('"len(words) == 1 and len(members) == 2"','"len(words) == 5 and len(members) == 5"')
sub('on four frozen source readings','on fourteen frozen source readings')
sub('("5835","5896")','("5835","5942")')
sub('The target is the new word 綾織り; inspect the actual options and both selection directions.','The five targets are the new words 颯爽, 馨香, 優駿, 首魁 and 麿; inspect the actual options and both selection directions.')
a=s.index('    cases={"綾織り"');b=s.index("\n'''",a)
s=s[:a]+'    cases={"颯爽":["颯爽","さっそう","サッソウ","颯々","颯と","爽快","さわやか","きびきび"],"馨香":["馨香","けいこう","ケイコウ","けいきょう","傾向","芳香","香り","馨り"],"優駿":["優駿","ゆうしゅん","ユウシュン","駿馬","名馬","競走馬","馬","競馬"],"首魁":["首魁","しゅかい","シュカイ","首謀者","張本人","巨魁","魁首","犯人"],"麿":["麿","まろ","マロ","麻呂","丸","まる","私","僕"],"爽快":["颯爽"],"さわやか":["颯爽"],"芳香":["馨香"],"傾向":["馨香"],"香り":["馨香"],"競馬":["優駿"],"馬":["優駿"],"犯人":["首魁"],"私":["麿"],"僕":["麿"],"丸":["麿"],"ちょっと":["少し"],"にわたって":["に亘って"],"ぜひ":["是非"],"ぜひとも":["是非共"]}'+s[b:]
sub('if stage!="r1" and mode in ("km","kr"):','if mode in ("km","kr"):')
# Members declare their own selected prompts (駿 しゅん, 麿 まろ); 颯, 馨 and 魁 have none: two prompts, not one per member.
P='"promptCount == "+str(sum(len(r["onKeys"])+len(r["kunKeys"]) for r in L["curatedProjection"]))'
edits=(('"len(added) == "+str(len(new))','"len(added) == "+str(len({r["article"] for r in new}))'),('"promptCount == "+str(n)',P),('"{n} selected prompts;','"2 selected prompts across {n} members (駿 シュン and 麿 まろ; 颯, 馨 and 魁 recognition only);'))
sub('("on ten frozen source readings","on fourteen frozen source readings"),','("on ten frozen source readings","on fourteen frozen source readings"),'+"".join(repr(e)+"," for e in edits))
# B228/B230 integration pattern: an integration merge's first parent is the signed candidate and its second
# parent is the moved public main; downstream single-parent checks then use the merge's ^2.
sub('assert S["base"]==B and git("rev-parse",C+"^").decode().strip()==B','''merge="reviewed" in S
if merge:
    import b237_records
    assert S["selectionBase"]==b237_records.S and S["previousBase"]==B and git("rev-parse",C+"^1").decode().strip()==S["reviewed"]
    assert git("rev-parse",C+"^2").decode().strip()==S["base"]
    B=b237_records.B=S["base"]
suf="^2" if merge else "^"
assert S["base"]==B and git("rev-parse",C+suf).decode().strip()==B
def parents(s):
    if not merge:return s
    for a in ('C+"^"','c+"^"'):s=s.replace(a,a[:-2]+suf+'"')
    assert '+"^"' not in s
    return s''')
sub('exec(compile(s,"b237_"+mode,"exec")','exec(compile(parents(s),"b237_"+mode,"exec")')
exec(compile(s,"b237_check_effective","exec"))
