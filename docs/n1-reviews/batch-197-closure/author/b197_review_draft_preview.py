"""Render the proposed wording off-path without changing the blind snapshot."""
import sys
from pathlib import Path

files = Path(__file__).parent
mode = sys.argv.pop(1)
assert mode in ("preview", "capture")
if mode == "preview":
    source = (files / "b191_preview.py").read_text("utf-8")
    source = source.replace("b191-preview", "b197-sakugo-preview")
    source = source.replace("batch-191-progress", "batch-197-progress")
    source = source.replace("B191", "B197 proposed correction")
    source = source.replace("paths = sorted(paths)", '''paths = ["words/錯誤.md"]
frozen_preview = files / "b197-preview"
frozen_pages = {
    row["article"]: row["page"]
    for row in json.loads((frozen_preview / "inventory.json").read_bytes())["articles"]
}''')
    source = source.replace("raw = (root / name).read_bytes()",
                            'raw = (files / "b197-review-drafts" / Path(name).name).read_bytes()')
    source = source.replace(
        '        else:\n            resolved = f\'https://github.com/',
        '''        elif target in frozen_pages:
            resolved = (frozen_preview / frozen_pages[target]).as_uri()
        else:
            resolved = f'https://github.com/''')
    source = source.replace('Content version {html.escape(manifest["contentVersion"])}.',
                            'Frozen base version {html.escape(manifest["contentVersion"])}. '
                            'This proposed article is not in that manifest.')
    source = source.replace('"contentVersion": manifest["contentVersion"]',
                            '"baseContentVersion": manifest["contentVersion"]')
    source = source.replace('"Not Android rendering or device acceptance."',
                            '"Off-path proposed wording, not integrated content. Not Android rendering or device acceptance."')
else:
    source = (files / "b191_capture_preview.py").read_text("utf-8")
    source = source.replace("b191-preview", "b197-sakugo-preview")
    source = source.replace("b191-render-", "b197-sakugo-render-")
    source = source.replace('"contentVersion"', '"baseContentVersion"')
    source = source.replace('"Browser layout evidence, not native Android or phone acceptance."',
                            '"Off-path proposed wording only. Browser layout, not native Android or phone acceptance."')
exec(compile(source, str(files / ("b197-sakugo-" + mode + "-effective.py")), "exec"))
