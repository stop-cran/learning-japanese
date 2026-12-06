"""Rebuild the same common sample at B204's signed revision."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b204_packet.py").read_text("utf-8")
for before, after in (
    ("33545cd8713e21c077d80b8c9db8cc82700bb4ff", "0633ae36089d0a86b6a6ca195966d195c9daff58"),
    ("5026189a7eeb2065", "53ee7b2312be6034"),
    ("b204-panel-state.json", "b204-revised-panel-state.json"),
    ("B204 blind shared sample:", "B204 revised common sample:"),
    (
        "The matching b204-mechanical-{snapshot[:12]} supplement supplies exact raw proofs, diagnostics, committed packaging and render paths.",
        "The matching b204-confirmation-{snapshot[:12]} supplement supplies the exact revision diff, raw proofs, current policy and render paths. Original b204-mechanical-33545cd8713e evidence remains historical, not relabeled current.",
    ),
    (
        "Initial reviews are blind to other reviewers and author adjudication.",
        "This is original-reviewer confirmation after the three initial blind reviews, not another blind round.",
    ),
):
    assert before in source, before
    source = source.replace(before, after)
marker = "inventory = {p.name:"
assert source.count(marker) == 1
source = source.replace(marker, """json_document("support-policy-news2", json.loads(blob(
    "docs/n1-reviews/batch-204-author/revision-1/support-policy-news2-original.json")))
inventory = {p.name:""")
effective = F / "b204-revision-common-packet-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"), {"__name__": "__main__", "__file__": str(effective)})
