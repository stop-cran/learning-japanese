"""Publish a review-closed Type-only repair and verify each commit-bound release."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b196-publication-effective.py").read_text("utf-8").split("\ndef main(stage):", 1)[0]
source = source.replace('"b196-', '"issue73-supported-')
source = source.replace('"tools/verify_legacy_zip.py"', 'str(Path("tools") / "verify_legacy_zip.py")')
source = source.replace('return read("git", "-c", "core.longpaths=true", *args)',
                        'return read("git", "-c", "core.longpaths=true", "-c", "credential.helper=", '
                        '"-c", "credential.helper=!gh auth git-credential", *args)')
exec(compile(source, "Supported issue 73 publication helpers", "exec"))

LEDGER = "docs/n1-sources/issue-073-spelling-cues.json"
CLOSURE = "docs/n1-reviews/issue-073-closure"
PUB = "docs/n1-reviews/issue-073-publication"
REVIEWED_PATHS = ["manifest.json", "kanji", "words", "strokes", "articles",
                  "tools", "docs/content-format.md"]


def captured(revision, reviewed):
    inventory = json.loads((ROOT / CLOSURE / "capture-inventory.json").read_bytes())
    assert inventory["snapshot"] == reviewed
    for path, meta in inventory["files"].items():
        raw = subprocess.check_output(["git", "-c", "core.longpaths=true", "show",
                                       revision + ":" + CLOSURE + "/" + path], cwd=ROOT)
        assert hashlib.sha256(raw).hexdigest() == meta["sha256"], path
    print(json.dumps({"revision": revision, "capturedBytesVerified": len(inventory["files"])}))


def main(stage):
    assert stage in {"content", "receipt", "verify"}
    os.environ["GH_TOKEN"] = read("gh", "auth", "token", "--user", "stop-cran")
    assert gh("api", "user", "--jq", ".login") == "stop-cran"
    registered = json.loads(gh("api", "users/stop-cran/gpg_keys"))
    key, = [k for k in registered if k["key_id"].upper() == KEY[-16:]]
    assert key["can_sign"] and any(e["email"] == "stop-cran@list.ru" and e["verified"] for e in key["emails"])
    os.environ.update(GIT_AUTHOR_NAME="stop-cran", GIT_AUTHOR_EMAIL="stop-cran@list.ru",
                      GIT_COMMITTER_NAME="stop-cran", GIT_COMMITTER_EMAIL="stop-cran@list.ru")
    ledger = json.loads((ROOT / LEDGER).read_bytes())
    reviewed = ledger["reviewedSnapshot"]
    if stage == "verify":
        print(json.dumps(verify(git("rev-parse", "HEAD"))))
        return
    run("git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential",
        "fetch", "--quiet", "origin", "main")
    if stage == "content":
        assert git("rev-parse", "HEAD") == reviewed
        assert ledger["status"] == "review closed; publication pending" and not ledger["runtimePublished"]
        assert ledger["evidence"]["review"]["status"] == "accepted"
        assert remote() == git("rev-parse", "origin/main") == ledger["baseCommit"]
        tool(str(Path("tools") / "validate.py"))
        tool(str(Path("tools") / "build_manifest.py"))
        run("git", "diff", "--exit-code", "--", *REVIEWED_PATHS)
        assert hashlib.sha256((ROOT / "manifest.json").read_bytes()).hexdigest() == ledger["manifestSha256"]
        run("git", "-c", "core.safecrlf=false", "add", "--", LEDGER, CLOSURE, ".gitattributes")
        staged = git("diff", "--cached", "--name-only", "-z").strip("\0").split("\0")
        assert all(p in {LEDGER, ".gitattributes"} or p.startswith(CLOSURE + "/") for p in staged)
        check_staged()
        captured("", reviewed)
        sign("Close review of typing-only spelling cues for shiboru")
        assert not git("diff", "--name-only", reviewed, "HEAD", "--", *REVIEWED_PATHS)
        captured("HEAD", reviewed)
        result = release(ledger["baseCommit"])
    else:
        assert ledger["runtimePublished"] and ledger["status"] == "published and verified"
        parent = git("rev-parse", "HEAD")
        assert parent == remote() == ledger["publication"]["commit"]
        assert not git("diff", "--name-only", reviewed, parent, "--", *REVIEWED_PATHS)
        run("git", "-c", "core.safecrlf=false", "add", "--", LEDGER, PUB)
        staged = git("diff", "--cached", "--name-only", "-z").strip("\0").split("\0")
        assert all(p == LEDGER or p.startswith(PUB + "/") for p in staged)
        run("git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check")
        sign("Record verified typing-cue repair publication")
        assert not git("diff", "--name-only", parent, "HEAD", "--", *REVIEWED_PATHS)
        result = release(parent)
        receipt = json.loads(Path(result["receipt"]).read_bytes())
        assert receipt["manifestSha256"] == ledger["manifestSha256"]
        assert receipt["contentVersion"] == ledger["contentVersion"]
    print(json.dumps(result))


if __name__ == "__main__":
    main(sys.argv[1])
