"""Bind initial B209 evidence without copying it to Git or accepting any review."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_initial_custody_attempt1.py").read_text("utf-8")
source = source.replace("b208", "b209").replace("B208", "B209").replace("batch-208", "batch-209")
source = source.replace("fa197b9370bb546a22e550997e9005304c63e038",
                        "b844f9b66ce9a01855f5dd07a466ca3d22f22e1e")
source = source.replace("8d4d521d814c8152", "a2108c4cfdb10a72")
source = source.replace("b209-packet-v2-", "b209-packet-")
source = source.replace("b209-mechanical-v2-", "b209-mechanical-")
source = source.replace('".log", ".html", ".png", ".svg"}',
                        '".diff", ".log", ".html", ".png", ".svg"}')
source = source.replace('F / "b209-baseline.json"', 'F / "b209-live-base-confirmation-v3.json"')
start = source.index("folders = (\n")
end = source.index("for folder in folders:", start)
source = source[:start] + '''folders = (
    "b209-context", "b209-context-supplement", "b209-context-supplement-v2",
    "b209-research", "b209-prepared-v1", "b209-publisher-glyph",
    "b209-draft-v1", "b209-draft-v2", "b209-draft-v3", "b209-pre-deferral",
    "b209-native-kanji", "b209-native-kanji-v3", "b209-native-words", "b209-native-words-v3",
    "b209-native-type-draft-v1", "b209-native-type-draft-v2", "b209-native-type-five-v3",
    "b209-reverse-tei-native-v1", "b209-gates-author-v2", "b209-gates-author-v3",
    "b209-freeze-gates-v1", "b209-author-checks-v1", "b209-author-checks-v2", "b209-author-checks-v3",
    "b209-author-v2-preview", "b209-author-v2-render", "b205-native-source-preselection-v1",
)
''' + source[end:]
source = source.replace(
    "Initial source, author, failed-attempt and packet custody only. Original undispatched preflight packets are preserved, distinct from v2 packets actually sent for review.",
    "Initial source, author, failed-attempt and packet custody only. Six-member drafts, the source-capture correction, withdrawn 悌 proof and five-member candidate are distinct. The retired unexecuted completion script is not a completed scoring run.")
effective = F / "b209-initial-custody-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
