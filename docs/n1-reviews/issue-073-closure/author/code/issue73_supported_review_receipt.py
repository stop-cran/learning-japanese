"""Audit the supported repair's fresh App review without publishing private events."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b193_review_receipt.py").read_text("utf-8")
replacements = {
    'choices=["correctness","consistency","comprehensibility"]': 'choices=["all-facets"]',
    'snapshot="28c158bf2457baf879afb04a6f53503d4e0aa381"':
        'snapshot="1a6dd734e8ab53a38d227ee36e80af6098bbb155"',
    'packet=files/("b193-sources-"+snapshot[:12])':
        'packet=files/("issue73-supported-review-"+snapshot[:12])',
    'supplement=files/("b193-packet-"+snapshot[:12])':
        'supplement=files/("issue73-supported-integrity-"+snapshot[:12])',
    'render=files/"b193-render-integrated"': 'render=packet/"renders"',
    'inventory=json.loads((packet/"inventory.json").read_bytes())':
        'inventory=json.loads((packet/"inventory.json").read_bytes())["files"]\n'
        'inventory["inventory.json"]={"sha256":digest((packet/"inventory.json").read_bytes()),'
        '"lines":len((packet/"inventory.json").read_text("utf-8").splitlines())}',
    'expected=["snapshot.txt",*(k for k in inventory if k.startswith(("common-","reused-","changed-")))]':
        'expected=[k for k,v in inventory.items() if "lines" in v and not k.startswith("source/")]',
    'if zone[0]=="sources" and path.name in inventory: assert digest(raw)==inventory[path.name]["sha256"]':
        'relative=path.relative_to(packet).as_posix() if zone[0]=="sources" else None\n'
        '    if relative in inventory: assert digest(raw)==inventory[relative]["sha256"]',
    '"b193-review-runs"': '"issue73-supported-review-runs"',
    '"b193-confirmation-runs"': '"issue73-supported-confirmation-runs"',
}
for old, new in replacements.items():
    assert old in source, old
    source = source.replace(old, new)
exec(compile(source, "Supported issue 73 reviewer audit", "exec"))

images = {r["source"] for r in info["views"] if r.get("image")}
expected_images = {"sources/" + k for k in inventory if k.endswith(".png")}
assert images == expected_images, (images, expected_images)
assert not info["commonMissing"] and not info["overlappingCalls"]
assert info["maxCallsPerResponse"] == 1
assert all(row["success"] for row in info["timings"])
assert len(info["reports"]) == 1
assert set(info["observedResponseModels"]) - {None, "auto"}, "No concrete response model observed"
if args.save:
    out = files / "issue73-supported-review-runs"
    probes = []
    for event in (e for e in events if e["type"] == "tool.execution_start"):
        data = event["data"]
        if data["toolName"] != "powershell":
            continue
        key = data["toolCallId"]
        command = data["arguments"]["command"].encode("utf-8")
        output = finished[key]["data"]["result"]["content"].encode("utf-8")
        number = len(probes) + 1
        for suffix, raw in ((".ps1", command), (".txt", output)):
            store(out / ("probe-" + str(number) + suffix), raw)
        probes.append(dict(toolCallId=key, command="probe-" + str(number) + ".ps1",
                           commandSha256=digest(command), output="probe-" + str(number) + ".txt",
                           outputSha256=digest(output), success=finished[key]["data"]["success"]))
    store(out / "probes.json", (json.dumps(probes, indent=2) + "\n").encode())
