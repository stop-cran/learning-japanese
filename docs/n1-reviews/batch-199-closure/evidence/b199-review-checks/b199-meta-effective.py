import json,re,runpy,subprocess
from pathlib import Path
f=Path(__file__).parent
root=Path.cwd()
l=json.loads((root/"docs/n1-sources/batch-199-progress.json").read_bytes())
base=l["baseCommit"]
target=f/("b199-baseline-meta-"+base[:12])
directory=target/"kanji"; directory.mkdir(exist_ok=True,parents=True)
cards=sorted({x["article"] for x in l["changedReusedPassages"] if x["article"].startswith("kanji/")})
for name in cards:
    data=subprocess.check_output(["git","show",base+":"+name])
    dest=target/name
    if dest.exists(): assert dest.read_bytes()==data
    else: dest.write_bytes(data)
scan=runpy.run_path(str(root/"docs/n1-reviews/batch-137-closure/confirm-packet/gpt/evidence/meta_scan.py"))["scan"]
normalize=lambda text: re.sub(r"\.md:\d+: ", ".md: ",text)
base_rows={normalize(x) for path in cards for x in scan(target,Path(path).stem)}
now={normalize(x) for c in l["membership"]+[Path(path).stem for path in cards] for x in scan(root,c)}
fresh=sorted(now-base_rows)
new_whole=[s for s in fresh if " part of " not in s]
record=dict(base=base,snapshot=subprocess.check_output(["git","rev-parse","HEAD"]).decode().strip(),newWhole=new_whole,
            newSubstring=[s for s in fresh if " part of " in s],unchangedWhole=sum(" part of " not in s for s in now&base_rows),
            resolvedOlderWhole=sorted(s for s in base_rows-now if " part of " not in s),
            limits="Substring matches are not independent lexical claims. Match by character, word, dictionary IDs and enclosing run, not shifted line number.")
dirty = bool(subprocess.check_output(["git", "status", "--porcelain"]).strip())
record.update(
    snapshot=None if dirty else record["snapshot"],
    observedHead=subprocess.check_output(["git","rev-parse","HEAD"]).decode().strip(),
    uncommittedChangesIncluded=dirty,
    contentVersion=json.loads((root/"manifest.json").read_bytes())["contentVersion"],
    currentScanHashes={name:__import__("hashlib").sha256((root/name).read_bytes()).hexdigest()
                      for name in sorted(set(cards)|{f"kanji/{c}.md" for c in l["membership"]})})
print(json.dumps(record,ensure_ascii=False))
(f/("b199-meta-delta-"+json.loads((root / "manifest.json").read_bytes())["contentVersion"]+".json")).write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n","utf-8",newline="\n")
assert not new_whole
