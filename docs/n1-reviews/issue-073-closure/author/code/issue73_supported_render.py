"""Render committed hint lessons or the bounded authoring-contract excerpt."""
from pathlib import Path
import argparse
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("revision")
parser.add_argument("mode", choices=["preview", "capture"])
parser.add_argument("--scope", choices=["words", "contract", "word-contract"], default="words")
args = parser.parse_args()
files = Path(__file__).parent
assert subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip() == args.revision
paths = ["words/搾る.md", "words/絞る.md"] if args.scope == "words" else ["docs/content-format.md"]
for name in paths + ["manifest.json"]:
    committed = subprocess.check_output(["git", "show", args.revision + ":" + name])
    assert (Path.cwd() / name).read_bytes().replace(b"\r\n", b"\n") == committed, name
prefix = "issue73-supported-" + args.scope
preview = prefix + "-preview-" + args.revision[:12]

if args.mode == "preview":
    source = (files / "b191_preview.py").read_text("utf-8")
    start, end = source.index("ledger = "), source.index("token = ")
    source = source[:start] + f"ledger = {{'baseCommit': '{args.revision}'}}\npaths = {paths!r}\n" + source[end:]
    old = "    raw = (root / name).read_bytes()"
    assert source.count(old) == 1
    source = source.replace(old, f'    raw = subprocess.check_output(["git", "show", "{args.revision}:" + name])')
    if args.scope != "words":
        old = '    body = text.split("---", 2)[2].strip() if text.startswith("---\\n") else text'
        assert source.count(old) == 1
        heading = "## Word article" if args.scope == "word-contract" else "### Typing-only spelling hints"
        source = source.replace(old, f'    begin = text.index({heading!r})\n' + '''
    end = text.index("### Named scene catalogs", begin)
    body = text.split("\\n", 1)[0] + "\\n\\n" + text[begin:end]''')
        source = source.replace('"articles": records, "limits":',
                                f'"excerpt": "Original document heading and {heading} through the end of Typing-only spelling hints; later sections not rendered.",\n'
                                '          "articles": records, "limits":')
    if args.scope == "word-contract":
        source = source.replace('    rendered = cache.read_text("utf-8")',
                                '''    rendered = cache.read_text("utf-8")
    heading = '<h3 dir="auto">Typing-only spelling hints</h3>'
    assert rendered.count(heading) == 1
    rendered = rendered.replace(heading, '<h3 id="typing-only-spelling-hints" dir="auto">Typing-only spelling hints</h3>')''')
        source = source.replace("repository context; local responsive CSS",
                                "repository context; local responsive CSS and the tested section's standard heading anchor")
    source = source.replace("b191-preview", preview).replace("B191", "Typing-only spelling cues")
elif args.mode == "capture":
    source = (files / "b191_capture_preview.py").read_text("utf-8")
    source = source.replace("b191-preview", preview).replace("b191-render-", prefix + "-render-")
    sys.argv = [sys.argv[0], args.revision[:12]]
exec(compile(source, "Issue 73 committed " + args.scope + " " + args.mode, "exec"))

if args.mode == "capture" and args.scope == "word-contract":
    with sync_playwright() as runtime:
        browser = runtime.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1)
        page.goto((folder / "00.html").as_uri(), wait_until="load")
        page.evaluate("document.fonts.ready")
        position = page.evaluate("""() => {
            const row = [...document.querySelectorAll('main tr')].find(r => r.cells[0].textContent === 'typing_hint');
            if (!row) throw new Error('typing_hint row missing');
            row.scrollIntoView({block:'center'});
            const table = row.closest('table');
            table.scrollLeft = table.scrollWidth;
            return {left:table.scrollLeft,max:table.scrollWidth-table.clientWidth,text:row.textContent};
        }""")
        assert abs(position["left"] - position["max"]) <= 1
        screenshot = out / "mobile-typing-hint-right.png"
        page.screenshot(path=str(screenshot))
        browser.close()
    (out / "right-edge.json").write_text(json.dumps({
        "snapshot": args.revision, "article": "docs/content-format.md", "viewport": [390, 844],
        "position": position, "screenshot": screenshot.name,
        "screenshotSha256": hashlib.sha256(screenshot.read_bytes()).hexdigest(),
    }, ensure_ascii=False, indent=2) + "\n", "utf-8")
