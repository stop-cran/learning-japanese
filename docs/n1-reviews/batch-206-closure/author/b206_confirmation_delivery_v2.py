"""Handle directory-view records without changing the preserved first attempt."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b206_confirmation_delivery.py").read_text("utf-8")
for before, after in (
    ("text, images, seen, totals = [], [], {}, {}",
     "text, images, seen, totals = [], [], {}, {}\ndirectories = []"),
    (
        '    payload = path.read_bytes()\n    label = zone[0] + "/" + path.relative_to(zone[1]).as_posix()',
        '    label = zone[0] + "/" + path.relative_to(zone[1]).as_posix()\n'
        '    if path.is_dir():\n'
        '        directories.append({"source": label, "toolCallId": data["toolCallId"],\n'
        '                            "scope": "Directory listing only; no file-read credit."})\n'
        '        continue\n'
        '    assert path.is_file(), label\n'
        '    payload = path.read_bytes()',
    ),
    ('    "textViews": text, "missingRequiredTextLines": missing,',
     '    "directoryViews": directories,\n    "textViews": text, "missingRequiredTextLines": missing,'),
):
    assert source.count(before) == 1, before
    source = source.replace(before, after)
target = F / "b206-confirmation-delivery-effective-v2.py"
if target.exists():
    assert target.read_text("utf-8") == source
else:
    target.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(target), "exec"))
