"""Use the established exact-commit delivery checks without crediting a new N1 batch."""
import ast
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

F = Path(__file__).parent
ROOT = Path.cwd()
OUT = F / "post-b203-composition"
DELIVERY = OUT / "delivery"
LEDGER = "docs/n1-sources/post-b203-composition-progress.json"
CLOSURE = "docs/n1-reviews/post-b203-composition-closure"
PUB = "docs/n1-reviews/post-b203-composition-publication"


def load(path):
    return json.loads(path.read_bytes())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def backend():
    original = (F / "b203-publication-effective.py").read_text("utf-8")
    text = original.split("\ndef main(stage):", 1)[0]
    replacements = {
        "B203": "five-card maintenance",
        '"b203-': '"composition-',
        'FILES = Path(__file__).parent': 'FILES = Path(__file__).parent / "post-b203-composition" / "delivery"',
        'LEDGER = "docs/n1-sources/batch-203-progress.json"': f'LEDGER = "{LEDGER}"',
        'CLOSURE = "docs/n1-reviews/batch-203-closure"': f'CLOSURE = "{CLOSURE}"',
        'PUB = "docs/n1-reviews/batch-203-publication"': f'PUB = "{PUB}"',
        'tool("tools/verify_legacy_zip.py",': 'tool(str(ROOT / "tools" / "verify_legacy_zip.py"),',
    }
    for before, after in replacements.items():
        assert before in text, before
        text = text.replace(before, after)
    ast.parse(text)
    effective = F / "post-b203-composition-delivery-effective.py"
    payload = text.encode("utf-8")
    if effective.exists():
        assert effective.read_bytes() == payload
    else:
        effective.write_bytes(payload)
    DELIVERY.mkdir(exist_ok=True)
    namespace = {"__name__": "composition_delivery_backend", "__file__": str(effective)}
    exec(compile(text, str(effective), "exec"), namespace)
    assert namespace["LEDGER"] == LEDGER and namespace["CLOSURE"] == CLOSURE
    assert namespace["FILES"] == DELIVERY
    return namespace, effective


def verify_reviewed_tree(api, ledger):
    assert ledger["newSourceRows"] == 0
    reviewed = ledger["reviewedSnapshot"]
    preserved = ledger["reviewedPaths"]
    expected = {"manifest.json", *(f"words/{word}.md" for word in ("合唱", "啓発", "喚起", "喪失", "嗣子"))}
    assert len(preserved) == 6 and set(preserved) == expected
    assert not api["git"]("diff", "--name-only", reviewed, "HEAD", "--", *preserved)
    assert api["git"]("rev-parse", "origin/main") == ledger["baseCommit"]
    acceptance = load(ROOT / CLOSURE / "acceptance.json")
    assert acceptance["accepted"] is True
    assert acceptance["reviewedSnapshot"] == reviewed
    assert acceptance["unresolvedActionableFindings"] == []
    assert acceptance["consequentialUnverifiedClaims"] == []
    assert ledger["contentVersion"] == load(ROOT / "manifest.json")["contentVersion"]


def record_content(api, ledger, result):
    receipt = load(Path(result["receipt"]))
    identities_path = DELIVERY / f"composition-github-identities-{result['commit'][:12]}.json"
    key_path = DELIVERY / f"composition-registered-key-{result['commit'][:12]}.json"
    ci = json.loads(api["gh"](
        "run", "view", result["runId"], "--repo", api["REPO"],
        "--json", "databaseId,headSha,conclusion,status,event,workflowName,url",
    ))
    assert ci["headSha"] == result["commit"]
    assert ci["conclusion"] == "success" and ci["status"] == "completed"
    assert receipt["contentVersion"] == ledger["contentVersion"]
    assert receipt["verifiedRuntimeHashes"] == 11272
    target = ROOT / PUB
    assert not target.exists(), "Existing publication evidence must be inspected, not overwritten"
    target.mkdir(parents=True)
    for name, source in (
        ("publication-receipt.json", Path(result["receipt"])),
        ("local-zip-receipt.json", Path(result["localZipReceipt"])),
        ("signature-audit.json", identities_path),
        ("registered-key.json", key_path),
        ("author/publish.py", Path(__file__)),
        ("author/delivery-effective.py", F / "post-b203-composition-delivery-effective.py"),
    ):
        dest = target / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(source.read_bytes())
    write(target / "ci-run.json", ci)
    ledger["runtimePublished"] = True
    ledger["status"] = "maintenance delivered; durable receipt commit pending"
    ledger["publication"] = {
        "commit": result["commit"], "runId": result["runId"], "ciUrl": ci["url"],
        "contentVersion": receipt["contentVersion"], "manifestSha256": receipt["manifestSha256"],
        "verifiedRuntimeHashes": receipt["verifiedRuntimeHashes"],
        "packages": receipt["packages"],
        "receiptPath": PUB + "/publication-receipt.json",
        "sourceRowCredit": 0,
    }
    write(ROOT / LEDGER, ledger)


def main(stage):
    os.chdir(ROOT)
    api, effective = backend()
    if stage == "prepare":
        print(json.dumps({"backendSha256": sha(effective.read_bytes()), "networkCalls": 0}))
        return
    os.environ["GH_TOKEN"] = api["read"]("gh", "auth", "token", "--user", "stop-cran")
    assert api["gh"]("api", "user", "--jq", ".login") == "stop-cran"
    os.environ.update(
        GIT_AUTHOR_NAME="stop-cran", GIT_AUTHOR_EMAIL="stop-cran@list.ru",
        GIT_COMMITTER_NAME="stop-cran", GIT_COMMITTER_EMAIL="stop-cran@list.ru",
    )
    ledger = load(ROOT / LEDGER)
    if stage == "content":
        assert ledger["status"] == "review closed; publication pending"
        assert ledger["runtimePublished"] is False
        verify_reviewed_tree(api, ledger)
        assert api["remote"]() == ledger["baseCommit"]
        allowed = {LEDGER}
        changed = api["git"]("diff", "--name-only").splitlines()
        assert all(p in allowed or p.startswith(CLOSURE + "/") for p in changed), changed
        api["run"]("git", "add", "--", LEDGER, CLOSURE)
        api["check_staged"]()
        staged = api["git"]("-c", "core.quotepath=false", "diff", "--cached", "--name-only").splitlines()
        assert staged and all(p in allowed or p.startswith(CLOSURE + "/") for p in staged)
        api["sign"]("Close review for five N1 word composition repairs")
        verify_reviewed_tree(api, ledger)
        result = api["release"](ledger["baseCommit"])
        record_content(api, ledger, result)
        print(json.dumps(result))
    elif stage == "receipt":
        assert ledger["runtimePublished"] is True
        parent = api["git"]("rev-parse", "HEAD")
        assert parent == api["remote"]() == ledger["publication"]["commit"]
        assert not api["git"]("diff", "--name-only", ledger["reviewedSnapshot"], parent,
                              "--", *ledger["reviewedPaths"])
        ledger["status"] = "accepted maintenance publication"
        write(ROOT / LEDGER, ledger)
        api["run"]("git", "add", "--", LEDGER, PUB)
        staged = api["git"]("-c", "core.quotepath=false", "diff", "--cached", "--name-only").splitlines()
        assert staged and all(p == LEDGER or p.startswith(PUB + "/") for p in staged)
        api["check_staged"]()
        api["sign"]("Record verified composition maintenance delivery")
        result = api["release"](parent)
        receipt = load(Path(result["receipt"]))
        assert receipt["manifestSha256"] == ledger["publication"]["manifestSha256"]
        assert receipt["contentVersion"] == ledger["contentVersion"]
        assert not api["git"]("diff", "--name-only", parent, result["commit"],
                              "--", *ledger["reviewedPaths"])
        index = load(ROOT / "docs" / "n1-sources" / "source-index.json")
        pending = [row for row in index if row["statusAtFreeze"] == "pending"]
        delivered = [row for row in pending if (ROOT / Path(row["article"])).is_file()]
        assert (len(pending), len(delivered), len(pending) - len(delivered)) == (1228, 1043, 185)
        write(DELIVERY / "accepted.json", {
            "receiptCommit": result["commit"], "contentCommit": parent,
            "contentVersion": receipt["contentVersion"],
            "manifestSha256": receipt["manifestSha256"], "runId": result["runId"],
            "sourceOwnership": {"deliveredAdditions": 1043, "remainingNameUse": 185},
            "newSourceRows": 0, "runtimeFiles": receipt["verifiedRuntimeHashes"],
        })
        print(json.dumps(result))
    elif stage == "verify":
        print(json.dumps(api["verify"](api["git"]("rev-parse", "HEAD"))))
    else:
        raise ValueError(stage)


if __name__ == "__main__":
    main(sys.argv[1])
