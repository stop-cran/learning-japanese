"""Use the B226 checks with B228 counts, Type probes and both actual JLPT pools from round one."""
import sys
from b228_records import F

s=(F/"b226_check.py").read_text("utf8").replace("b226","b228").replace("B226","B228").replace("batch-226","batch-228").replace('"226"','"228"')
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
sub('==2 and len(L["requiredReciprocalPairs"])==4 and len(L["readingDispositions"])==4','==4 and len(L["requiredReciprocalPairs"])==9 and len(L["readingDispositions"])==15')
sub('"len(words) == 1 and len(members) == 2"','"len(words) == 4 and len(members) == 4"')
sub('on four frozen source readings','on fifteen frozen source readings')
sub('("5835","5896")','("5835","5900")')
sub('The target is the new word 綾織り; inspect the actual options and both selection directions.','The four targets are the new words 肇国, 落胤, 束脩 and 膨張; inspect the actual options and both selection directions.')
a=s.index('    cases={"綾織り"');b=s.index("\n'''",a)
s=s[:a]+'''    cases={"肇国":["肇国","ちょうこく","彫刻","建国","国家","独立"],"落胤":["落胤","らくいん","烙印","落とし胤","おとしだね","嫡子","子孫","後胤"],"束脩":["束脩","そくしゅう","束修","入学金","月謝","料金","贈り物"],"膨張":["膨張","ぼうちょう","膨脹","拡張","拡大","膨大","膨らむ"],"彫刻":["肇国"],"国家":["肇国"],"嫡子":["落胤"],"子孫":["落胤"],"料金":["束脩"],"贈り物":["束脩"],"拡張":["膨張"],"拡大":["膨張"],"膨大":["膨張"],"ちょっと":["少し"],"にわたって":["に亘って"],"ぜひ":["是非"],"ぜひとも":["是非共"]}'''+s[b:]
sub('if stage!="r1" and mode in ("km","kr"):','if mode in ("km","kr"):')
# B219 integration pattern: an integration merge's first parent is the reviewed candidate and its
# second parent is the moved public main; downstream single-parent checks then use the merge's ^2.
sub('assert S["base"]==B and git("rev-parse",C+"^").decode().strip()==B','''merge="reviewed" in S
post=S.get("integrationMerge")
if merge:
    import b228_records
    m=post or C
    if post:assert git("rev-list","--parents","-n1",C).decode().split()==[C,post]==[C,S["priorCandidate"]]
    assert S["selectionBase"]==B and git("rev-parse",m+"^1").decode().strip()==S["reviewed"]
    assert git("rev-parse",m+"^2").decode().strip()==S["base"]
    B=b228_records.B=S["base"]
suf="^^2" if post else "^2" if merge else "^"
assert S["base"]==B and git("rev-parse",C+suf).decode().strip()==B
def parents(s):
    if not merge:return s
    for a in ('C+"^"','c+"^"'):s=s.replace(a,a[:-2]+suf+'"')
    assert '+"^"' not in s
    return s''')
sub('exec(compile(s,"b228_"+mode,"exec")','exec(compile(parents(s),"b228_"+mode,"exec")')
exec(compile(s,"b228_check_effective","exec"))
