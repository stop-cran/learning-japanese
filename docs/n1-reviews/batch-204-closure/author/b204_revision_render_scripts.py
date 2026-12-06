"""Use the same renderer and viewports for the review-corrected snapshot."""
from pathlib import Path

F = Path(__file__).parent
for source_name, target_name in (
    ("b204-six-author-v2-preview-effective.py", "b204-review-v1-preview-effective.py"),
    ("b204-six-author-v2-capture-effective.py", "b204-review-v1-capture-effective.py"),
    ("b204_capture_table_edges.py", "b204-review-v1-table-edges-effective.py"),
):
    source = (F / source_name).read_text("utf-8")
    assert "b204-six-author-v2-" in source
    source = source.replace("b204-six-author-v2-", "b204-review-v1-")
    target = F / target_name
    assert not target.exists()
    target.write_text(source, "utf-8", newline="\n")
print("Created three separately named revision-render scripts; original previews remain unchanged.")
