from pathlib import Path
import json
import sys
from b219_records import B,F,git

mode,stage=sys.argv[1:3]
S=json.loads((F/f"b219-review-snapshot-{stage}.json").read_bytes());C=S["candidate"]
merge="reviewed" in S
post=S.get("integrationMerge")
if merge:
    # Integration merge: first parent is the reviewed B219 candidate, second is the moved public main.
    # Post-merge correction: the candidate's sole parent is that signed integration merge.
    import b219_records
    m=post or C
    if post:assert git("rev-list","--parents","-n1",C).decode().split()==[C,post]==[C,S["priorCandidate"]]
    assert S["selectionBase"]==B and git("rev-parse",m+"^1").decode().strip()==S["reviewed"]
    assert git("rev-parse",m+"^2").decode().strip()==S["base"]
    B=b219_records.B=S["base"]
suf="^^2" if post else "^2" if merge else "^"
assert git("rev-parse",C+suf).decode().strip()==B and not git("diff","--name-only",C,"--")
def parents(s):
    if not merge:return s
    for a in ('C+"^"','c+"^"'):s=s.replace(a,a[:-2]+suf+'"')
    assert '+"^"' not in s
    return s
L=json.loads(git("cat-file","blob",C+":docs/n1-sources/batch-219-progress.json"))
assert len(L["supportMappings"])==4 and len(L["readingDispositions"])==17 and len(L["requiredReciprocalPairs"])==9
if mode in ("local","verify","links"):
    s=(F/"b214_check.py").read_text("utf8").split("else:\n    source=(F/\"b213_witness.py\")")[0].replace("b214","b219").replace("B214","B219")
elif mode=="gates":
    s=(F/"b211_integrated_gates.py").read_text("utf8").replace("b211-gates-","b219-"+C[:12]+"-gates-").replace("batch-211","batch-219").replace('"211"','"219"')
    s=s.replace('len(words) == 5 and len(members) == 5','len(words) == 3 and len(members) == 4').replace('row["readings"]','(row["on"]+row["kun"]+row["outside"]+ledger["sources"]["additionalOnReadings"].get(ch,[]))')
    sys.argv=[__file__,stage]
elif mode in ("pairs","projection","rare","packages"):
    s=(F/"b215_nonquiz.py").read_text("utf8").replace("b215","b219").replace('"215"','"219"');sys.argv=[__file__,stage,mode]
elif mode=="tiny":
    s=(F/"b215_tiny.py").read_text("utf8").replace("b215","b219").replace("b214-review-snapshot-r3","b218-review-snapshot-r4").replace('"b214-"','"b218-"').replace('"reading-r3"','"reading-r4"')
    s=s.replace('"樺" to setOf("かにわ","かには","しらかば"),"檀" to setOf("せんだん")','"燎" to setOf("にわび","やく","あきらか","てらす"),"燦" to setOf("あざやか","かがやく"),"爾" to setOf("それ","うつくしい","でい"),"玖" to emptySet()')
    s=s.replace('2092 && "槻"','2110 && "燿"').replace('"楊","槙","樺","檀"','"燎","燦","爾","玖","泥","九"').replace('"柳" to setOf("りゅう"),"白樺" to setOf("しらかんば")','"九" to setOf("く","ここの","ここ","この"),"州" to setOf("す","しま")').replace('"犬槙" to emptySet(),"白檀" to emptySet(),"黒檀" to emptySet()','"燎原の火" to emptySet(),"燦然" to emptySet(),"爾来" to emptySet()')
    s=s.replace("The B214 input is the identical published runtime.","The B218 input is the identical accepted parent runtime.").replace("for the willow sense","for the displayed sense. All-kinds screens include cross-kind options; でい is specifically on for 爾. Synthetic two-card pools are not stocked decks")
    s=s.replace('cmd=json.loads','from b219_records import git\nassert digest(git("cat-file","blob",'+repr(S.get("selectionBase",B))+'+":manifest.json"))==prev["manifestSha256"]\ncmd=json.loads')
    if merge:
        a="The B218 input is the identical accepted parent runtime.";assert a in s
        if S["upstreamPullRequest"]==80:
            s=s.replace(a,"The base-words control is the B218 runtime at selection base "+S["selectionBase"]+". Integrated parent "+B+" includes PR #79 (body prose of four demonstrative word cards, no quiz field) and PR #80 (N5 listening audio, task JSON, voice tools and docs; no kanji, word or stroke file); the current runs use the integrated runtime.")
        else:
            s=s.replace(a,"The base-words control is the B218 runtime at selection base "+S["selectionBase"]+". Integrated parent "+B+" (PR #79) revised only the body prose of four demonstrative word cards (こちら, こっち, そちら, そっち) and no quiz field; the current runs use the integrated runtime.")
    sys.argv=[__file__,stage]
else:
    s=(F/"b213_witness.py").read_text("utf8")
    for a,b in (("b213_records","b219_records"),("b213-review-snapshot","b219-review-snapshot"),('("" if stage=="r1" else "-"+stage)','("-"+stage)'),('pre="b213-"','pre="b219-"'),("batch-213","batch-219"),('"213"','"219"'),('"B213"','"B219"'),("on ten frozen source readings","on seventeen frozen source readings"),("Equal-titled dawn vocabulary is separately sampled, not counted as authored exclusions.","The control removes the three new words' direct exclusions; retained time-word pairs are tested in both directions."),("including independently headed 夕暉 せきき if present","with incoming donor screening separately"),('("5835","5841")','("5835","5870")'),('for c,vs in L["sources"]["readingSafetyAdditions"].items()', 'for c,vs in {c:[*vs,*({"爾":["でい"]}.get(c,[]))] for c,vs in L["sources"]["readingSafetyAdditions"].items()}.items()')):
        assert a in s,a;s=s.replace(a,b)
    a=s.index('    cases={"夕暉"');b=s.index('    s=cut(src("b211_native_type_v1.py")',a)
    s=s[:a]+'''    heads=sorted({r["article"][6:-3] for r in L["supportMappings"]})
    cases={"燎原の火":["燎原の火","りょうげんのひ","燎原","火","火事","炎","普及"],"燦然":["燦然","さんぜん","粲然","さん然","晃晃","輝く","三千"],"爾来":["爾来","じらい","而来","以来","以後","以降","それから","地雷"],"九":["九","きゅう","玖","く","9","九つ","ここの"],"以来":["爾来"],"以後":["爾来"],"以降":["爾来"],"輝く":["燦然"],"火":["燎原の火"],"ちょっと":["少し"],"にわたって":["に亘って"],"ぜひ":["是非"],"ぜひとも":["是非共"]}
'''+s[b:]
    if stage!="r1":
        anchor='    s=cut(src("b211_native_type_v1.py")'
        s=s.replace(anchor,'    cases["燎原の火"].append("燎原の炎");cases["燦然"].append("燦爛");cases["爾来"].append("爾後");cases["九"].append("９")\n'+anchor)
exec(compile(parents(s),"b219_"+mode,"exec"),{"__file__":__file__,"__name__":"__main__" if mode=="projection" else "b219_"+mode})
