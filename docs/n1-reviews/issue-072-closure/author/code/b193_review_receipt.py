"""Audit one designated B193 App reviewer; preserve limitations rather than infer delivery."""
import argparse, hashlib, json
from collections import Counter
from datetime import datetime
from pathlib import Path

files=Path(__file__).parent
digest=lambda b:hashlib.sha256(b).hexdigest()
parser=argparse.ArgumentParser()
parser.add_argument("session")
parser.add_argument("facet",choices=["correctness","consistency","comprehensibility"])
parser.add_argument("model")
parser.add_argument("--save",action="store_true")
parser.add_argument("--confirmation",action="store_true")
args=parser.parse_args()
assert len(args.session)==36 and set(args.session)<=set("0123456789abcdef-")
snapshot="28c158bf2457baf879afb04a6f53503d4e0aa381"
packet=files/("b193-sources-"+snapshot[:12])
supplement=files/("b193-packet-"+snapshot[:12])
render=files/"b193-render-integrated"
semantic=files/("b193-semantic-"+snapshot[:12])
scroll=files/"b193-scroll-integrated"
inventory=json.loads((packet/"inventory.json").read_bytes())
expected=["snapshot.txt",*(k for k in inventory if k.startswith(("common-","reused-","changed-")))]
log=(files.parent.parent/args.session/"events.jsonl").read_bytes()
initial_selected=json.loads(log.splitlines()[0])["data"].get("selectedModel")
prior_digest=None
if args.confirmation:
    initialfile,=(files/"b193-review-runs").glob(args.facet+"-*-receipt.json")
    prior=json.loads(initialfile.read_bytes())
    assert prior["sessionId"]==args.session and prior["snapshot"]==snapshot
    offset=prior["eventBytes"];prior_digest=prior["eventSha256"]
    assert digest(log[:offset])==prior_digest
    log=log[offset:]
    snapshot="8ba3a1ad64cc448acb7ff63fc13d269ecc00b712"
    packet=files/("b193-confirm-"+snapshot[:12])
    render=files/"b193-render-confirmation"
    scroll=files/"b193-scroll-confirmation"
    inventory={p.name:{"sha256":digest(p.read_bytes()),"lines":len(p.read_text("utf-8").splitlines())} for p in packet.iterdir() if p.is_file()}
    expected=["overview.txt","learner.diff"]
events=[json.loads(line) for line in log.splitlines() if line.strip()]
messages=[e for e in events if e["type"]=="assistant.message"]
models=Counter(e["data"].get("model") for e in messages)
finished={e["data"]["toolCallId"]:e for e in events if e["type"]=="tool.execution_complete"}
views=[]; missed={}; sources={}; lines={}; seen={}; reports=[]; timings=[]; overlap=[]; last=None
for event in (e for e in events if e["type"]=="tool.execution_start"):
    data=event["data"]; key=data["toolCallId"]; t=data["toolName"]; a=data["arguments"]
    assert key in finished,("unfinished",key)
    finish=finished[key]; start=datetime.fromisoformat(event["timestamp"]); end=datetime.fromisoformat(finish["timestamp"])
    if last and start<last: overlap.append(key)
    last=max(end,last) if last else end
    timings.append(dict(tool=t,id=key,start=event["timestamp"],end=finish["timestamp"],success=finish["data"]["success"]))
    if t=="send_session_message" and a.get("session_id")==files.parent.name and finish["data"]["success"] and len(a.get("message",""))>=500:
        reports.append((key,a["message"].encode("utf-8")))
    if t!="view": continue
    path=Path(a["path"])
    zone=next(((name,folder) for name,folder in [("sources",packet),("supplement",supplement),("render",render),("semantic",semantic),("scroll",scroll)] if path.is_relative_to(folder)),None)
    if zone is None or not path.is_file() or not finish["data"]["success"]: continue
    label=zone[0]+"/"+path.relative_to(zone[1]).as_posix(); raw=path.read_bytes()
    if path.suffix==".png":
        views.append(dict(source=label,toolCallId=key,sha256=digest(raw),image=True)); continue
    original=raw.decode("utf-8-sig").splitlines()
    if zone[0]=="sources" and path.name in inventory: assert digest(raw)==inventory[path.name]["sha256"]
    first=(a.get("view_range") or [1])[0]
    output=finish["data"]["result"]["content"]
    count=0
    for i,(actual,wanted) in enumerate(zip(output.splitlines(),original[first-1:]),first):
        if actual not in (wanted,f"L{i}:{wanted}"): break
        count+=1
    views.append(dict(source=label,toolCallId=key,requested=a.get("view_range"),first=first,matched=count,outputSha256=digest(output.encode("utf-8"))))
    sources[label]=digest(raw); lines[label]=len(original)
    seen.setdefault(label,set()).update(range(first,first+count))
for name in expected:
    missing=sorted(set(range(1,inventory[name]["lines"]+1))-seen.get("sources/"+name,set()))
    if missing: missed[name]=missing
max_calls=max([len(e["data"].get("toolRequests",[])) for e in messages],default=0)
info=dict(snapshot=snapshot,facet=args.facet,sessionId=args.session,requestedModel=args.model,selectedModel=initial_selected,
          observedResponseModels=dict(models),eventBytes=len(log),eventSha256=digest(log),maxCallsPerResponse=max_calls,
          overlappingCalls=overlap,timings=timings,sourceSha256=sources,views=views,commonMissing=missed,
          rangesLimit="Matched delivery is not proof of comprehension. Unmatched, shell, external and other reads are not credited as packet view ranges. No separate dispatch identity claimed.",
          reports=[dict(toolCallId=k,sha256=digest(b),bytes=len(b)) for k,b in reports])
if args.confirmation: info.update(initialEventPrefixSha256=prior_digest,initialEventPrefixBytes=offset)
print(json.dumps(dict(models=dict(models),maxCalls=max_calls,overlaps=len(overlap),missing={k:len(v) for k,v in missed.items()},reports=len(reports)),ensure_ascii=False))
if args.save:
    assert reports
    out=files/("b193-confirmation-runs" if args.confirmation else "b193-review-runs"); out.mkdir(exist_ok=True)
    def store(p,b):
        if p.exists(): assert p.read_bytes()==b,p
        else: p.write_bytes(b)
    for i,(k,b) in enumerate(reports,1):
        store(out/f"{args.facet}-report-{i}.md",b)
    store(out/f"{args.facet}-{digest(log)[:12]}-receipt.json",(json.dumps(info,ensure_ascii=False,indent=2)+"\n").encode())
