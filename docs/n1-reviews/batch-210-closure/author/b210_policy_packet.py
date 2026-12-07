"""Prepare, but do not dispatch, the post-initial source-policy reconciliation."""
from pathlib import Path
import ast
import hashlib
import json
import subprocess

F, ROOT = Path(__file__).parent, Path.cwd()
SHA = "bb68643ca658ebbc8b895b06778a4246c76bdfed"
OUT = F / ("b210-policy-reconciliation-" + SHA[:12])
assert not OUT.exists()
digest = lambda raw: hashlib.sha256(raw).hexdigest()


def committed(name):
    return subprocess.check_output(["git", "show", SHA + ":" + name], cwd=ROOT)


ledger_name = "docs/n1-sources/batch-210-progress.json"
ledger_raw = committed(ledger_name)
ledger = json.loads(ledger_raw)
assert ledger["status"] == "local-draft-awaiting-independent-review"
rows = [row for row in ledger["supportMappings"]
        if row.get("editorialRole") == "selected-primary-support"]
assert len(rows) == 5 and sum(bool(row.get("untaggedJustification")) for row in rows) == 4
OUT.mkdir()


def put(name, raw):
    assert not (OUT / name).exists()
    (OUT / name).write_bytes(raw)


def put_json(name, data):
    put(name, (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())


put("00-scope.txt", (
    f"B210 unchanged learner snapshot: {SHA}\n"
    "Base/selection: 5bb77c76a45629d2f11dc3ac1ba9dcf2b7f90873\n"
    "contentVersion: ae1dc7be3dcf87fb\n"
    "This supplemental packet is for reconciliation AFTER the blind initial reviews. "
    "It does not replace or retroactively augment their frozen common/mechanical packets.\n"
    "The recorded row reasons below are the author's original argument, not independent "
    "proof or an acceptance decision. Assess them against the exact headed sources, "
    "complete dictionary families, restrictions and governing rule. No learner edit, "
    "source-policy waiver or frequency inference is proposed here.\n"
    "The historical B136 selection rule concerned an earlier existing-word cohort. "
    "The later B156 support rule, existing B159/B162 variant mechanism and subsequent "
    "news2/spec2 extension must be distinguished from that history. Earlier budget, "
    "review-routing and delivered-count statements are historical, not current rules/counts.\n"
    "The current audit's lexical helper establishes shared spelling/reading/sense and "
    "excludes search-only matches; it does NOT independently approve usefulness, rarity, "
    "all source flags or the row justification. Those remain editorial review questions.\n"
    "Use only short cited publisher clauses; do not reproduce a complete Digital Daijisen "
    "entry. Preserve a consequential unresolved policy question rather than inferring approval.\n"
).encode())
put_json("01-original-row-justifications.json", {
    "snapshot": SHA, "source": ledger_name, "sourceSha256": digest(ledger_raw),
    "supportMappings": rows,
    "supplementaryMappings": [r for r in ledger["supportMappings"]
                              if r.get("editorialRole") != "selected-primary-support"],
})
capture = F / "b210-policy-evidence-v1"
for path in sorted(capture.iterdir()):
    assert path.is_file()
    put("policy-" + path.name, path.read_bytes())
original = json.loads(committed("docs/n1-sources/batch-210-support-policy-original.json"))
live = json.loads((capture / "comment-7058679348.json").read_bytes())
assert original["body"] == live["body"]

name = "tools/audit_n1_batch.py"
raw = committed(name)
text = raw.decode("utf-8")
lines = text.splitlines()
nodes = {node.name: node for node in ast.parse(text).body if isinstance(node, ast.FunctionDef)}
chunks = []
for function in ("lexical_pair", "support_spelling", "teachable_lexical_pair"):
    node = nodes[function]
    chunks.append(f"{name}:{node.lineno}-{node.end_lineno}; {function}\n"
                  + "\n".join(lines[node.lineno - 1:node.end_lineno]) + "\n")
chunks.append(f"{name}:816-828; current support-mapping caller\n"
              + "\n".join(lines[815:828]) + "\n")
put("02-current-audit-excerpts.txt", "\n".join(chunks).encode())
prior_name = "docs/n1-sources/batch-162-progress.json"
prior_raw = committed(prior_name)
prior = json.loads(prior_raw)
prior_rows = [r for r in prior["supportMappings"] if r.get("spelling")]
assert len(prior_rows) == 1
put_json("03-b162-existing-variant-example.json", {
    "sourceSnapshot": SHA, "source": prior_name, "sourceSha256": digest(prior_raw),
    "mapping": prior_rows[0],
    "mechanismIntroductionCommit": "4dcff959aaa5394e35342e11b9f2c48d846f395e",
    "boundary": "Historical implemented variant-reuse example, not independent B210 acceptance or a new verification of B162 publication.",
})
patch = subprocess.check_output([
    "git", "--no-pager", "show", "--format=", "--unified=5",
    "4dcff959aaa5394e35342e11b9f2c48d846f395e", "--", r"tools\audit_n1_batch.py",
], cwd=ROOT)
assert b"Alternate spelling lacks a shared reading and sense" in patch
put("04-b162-mechanism-introduction.diff", patch)
put_json("05-bindings.json", {
    "snapshot": SHA,
    "manifestSha256": digest(committed("manifest.json")),
    "sourceHashes": {ledger_name: digest(ledger_raw), name: digest(raw),
                     prior_name: digest(prior_raw)},
    "sharedPacket": "b210-packet-bb68643ca658",
    "mechanicalPacket": "b210-mechanical-bb68643ca658",
    "families": "The original common packet's primary-01 and families-01 through families-05 contain the complete applicable source families, including competing spellings and their form-local flags.",
    "policyOriginalBodyMatchesCurrentCapture": True,
    "dispatch": "Not dispatched by this generator; preserve initial blindness and serial reviewers.",
})
inventory = {}
for path in sorted(OUT.iterdir()):
    data = path.read_bytes()
    inventory[path.name] = {"sha256": digest(data), "bytes": len(data),
                            "lines": len(data.decode("utf-8").splitlines())}
put_json("inventory.json", inventory)
print(json.dumps({"snapshot": SHA, "files": len(inventory),
                  "originalUntaggedReasons": 4, "learnerEdits": 0, "dispatched": False}))
