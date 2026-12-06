"""Use the established publisher with B203 paths and a pre-push registered-key check."""
import hashlib
import sys
from pathlib import Path

F = Path(__file__).parent
source = (F / "b202-publication-effective.py").read_text("utf-8")
for before, after in (
    ("B202", "B203"), ("b202", "b203"), ("batch-202", "batch-203"),
    ('"202"', '"203"'), ("batch 202", "batch 203"),
):
    source = source.replace(before, after)
assert "202" not in source
before = "def check_outgoing(base, head):\n"
assert source.count(before) == 1
source = source.replace(before, '''def check_registered_key(head):
    keys = json.loads(gh("api", "users/stop-cran/gpg_keys"))
    registered = [item for item in keys if item["key_id"] == KEY[-16:]]
    assert len(registered) == 1 and registered[0]["can_sign"]
    emails = [item for item in registered[0]["emails"]
              if item["email"] == "stop-cran@list.ru" and item["verified"]]
    assert len(emails) == 1, "Committer identity is not verified on the registered key"
    record = {"head": head, "account": "stop-cran", "registeredKeyId": KEY[-16:],
              "committerEmail": "stop-cran@list.ru", "emailVerified": True}
    path = FILES / ("b203-registered-key-" + head[:12] + ".json")
    if path.exists():
        assert json.loads(path.read_bytes()) == record
    else:
        path.write_text(json.dumps(record, indent=2) + "\\n", "utf-8")


def check_outgoing(base, head):
    check_registered_key(head)
''')
payload = source.encode("utf-8")
target = F / "b203-publication-effective.py"
compile(source, str(target), "exec")
if target.exists():
    assert target.read_bytes() == payload
else:
    target.write_bytes(payload)
if sys.argv[1:] == ["--prepare"]:
    print("Prepared publisher SHA256 " + hashlib.sha256(payload).hexdigest())
else:
    exec(compile(source, str(target), "exec"))
