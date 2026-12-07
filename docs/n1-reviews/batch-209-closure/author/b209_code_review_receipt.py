"""Preserve code-only review provenance without claiming another learner read."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b207_review_receipt.py").read_text("utf-8")
source = source.replace("b207", "b209").replace("B207", "B209")
source = source.replace("832e38bf973109d7bbac23b803214bafc272ffe8",
                        "a1aa440db479c2d22fb742971b93ef4ebd2d895d")
start = source.index("zones = {")
end = source.index("\ninventory =", start)
source = source[:start] + '''zones = {
    "common": F / "b209-code-confirmation-a1aa440db479",
    "learner-confirmation": F / "b209-confirmation-f58b959706e0",
    "native-strict-list": F / "b209-native-strict-list",
}''' + source[end:]
old = 'expected = ["snapshot.txt", "common-01.txt", "common-02.txt", "reused-01.txt"]'
assert old in source
source = source.replace(old, '''expected = [
    "snapshot.txt", *sorted(name for name in inventory
                           if name.startswith(("changes-", "validator-", "audit-", "contract-",
                                               "native-reference-", "native-probe-", "red-",
                                               "green-", "bindings-")))
]''')
exec(compile(source, str(F / "b209-code-review-receipt-effective.py"), "exec"))
