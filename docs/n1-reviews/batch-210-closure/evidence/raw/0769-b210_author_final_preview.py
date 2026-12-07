"""Render the actual B210 articles through GitHub's Markdown API."""
from pathlib import Path
import hashlib
import html
import json
import posixpath
import re
import subprocess
import urllib.request
from urllib.parse import quote, unquote, urlsplit

root = Path.cwd()
files = Path(__file__).parent
out = files / "b210-author-final-preview"
out.mkdir(exist_ok=True)
ledger = json.loads((root / "docs" / "n1-sources" / "batch-210-progress.json").read_bytes())
paths = {f"kanji/{ch}.md" for ch in ledger["membership"]}
paths.update(row["article"] for row in ledger["supportMappings"] + ledger["supplementaryMappings"])
paths.update(row["article"] for row in ledger["changedReusedPassages"])
paths = sorted(paths)
assert len(paths) == 21
token = subprocess.check_output(["gh", "auth", "token", "--user", "stop-cran"]).decode().strip()
headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
           "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json"}
user = json.load(urllib.request.urlopen(urllib.request.Request(
    "https://api.github.com/user", headers=headers)))
assert user["login"] == "stop-cran"
manifest = json.loads((root / "manifest.json").read_bytes())
style = """
*{box-sizing:border-box}body{margin:0;color:#24292f;background:#fff;
font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","Yu Gothic",sans-serif}
header,main{max-width:980px;margin:auto;padding:20px 28px}
header{background:#f6f8fa;border-bottom:1px solid #d0d7de}
nav{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
select{max-width:100%;padding:6px}a{color:#0969da}h1,h2{line-height:1.25;
padding-bottom:.3em;border-bottom:1px solid #d8dee4}
h1{font-size:2em}h2{font-size:1.5em;margin-top:24px}
p,ul,ol{margin-top:0;margin-bottom:16px}li+li{margin-top:4px}
code{background:#eff1f3;padding:.15em .3em;border-radius:4px}
pre{overflow:auto;padding:16px;background:#f6f8fa}
table{display:block;width:max-content;max-width:100%;overflow:auto;border-collapse:collapse;overflow-wrap:normal}
th,td{padding:6px 13px;border:1px solid #d0d7de}
th:first-child,td:first-child{min-width:8em;white-space:nowrap}
th:nth-child(2),td:nth-child(2){min-width:8em}
th:last-child,td:last-child{min-width:22em}
tr:nth-child(2n){background:#f6f8fa}
img{max-width:100%}main{overflow-wrap:anywhere}
.meta{font-size:13px;color:#57606a}
@media(max-width:600px){header,main{padding:16px}h1{font-size:1.7em}th,td{padding:6px 9px}}
"""
records = []
for index, name in enumerate(paths):
    raw = root.joinpath(*name.split("/")).read_bytes()
    text = raw.decode("utf-8").replace("\r\n", "\n")
    body = text.split("---", 2)[2].strip() if text.startswith("---\n") else text
    digest = hashlib.sha256(raw).hexdigest()
    cache = out / f"{index:02d}-{digest[:12]}.gfm.html"
    if not cache.exists():
        payload = json.dumps({"text": body, "mode": "gfm",
                              "context": "stop-cran/learning-japanese"}).encode("utf-8")
        rendered = urllib.request.urlopen(urllib.request.Request(
            "https://api.github.com/markdown", data=payload, headers=headers)).read()
        assert b"<h1" in rendered and len(rendered) > 100, name
        cache.write_bytes(rendered)
    rendered = cache.read_text("utf-8")
    assert not re.search(r"<(?:script|iframe)\b", rendered, re.I)

    def local_link(match):
        href = html.unescape(match.group(1))
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc or not parsed.path:
            return match.group(0)
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(parsed.path)))
        assert not target.startswith("../") and root.joinpath(*target.split("/")).is_file(), (name, href, target)
        if target in paths:
            resolved = f"{paths.index(target):02d}.html"
        else:
            resolved = f'https://github.com/stop-cran/learning-japanese/blob/{ledger["baseCommit"]}/{quote(target)}'
        if parsed.fragment:
            resolved += "#" + parsed.fragment
        return f'href="{html.escape(resolved, quote=True)}"'

    rendered = re.sub(r'href="([^"]+)"', local_link, rendered)
    menu = "".join(
        f'<option value="{i:02d}.html" {"selected" if i == index else ""}>{html.escape(p)}</option>'
        for i, p in enumerate(paths)
    )
    page = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>B210: {html.escape(name)}</title><style>{style}</style>
<header><nav><strong>B210 draft</strong>
<select aria-label="Article" onchange="location.href=this.value">{menu}</select></nav>
<div class="meta">GitHub Markdown API; local layout, not Android.
Content version {html.escape(manifest["contentVersion"])}.
{html.escape(name)}</div></header><main>{rendered}</main></html>"""
    (out / f"{index:02d}.html").write_text(page, "utf-8", newline="\n")
    records.append({"article": name, "page": f"{index:02d}.html", "rawSha256": digest,
                    "gfmSha256": hashlib.sha256(cache.read_bytes()).hexdigest()})
    print(f"Rendered {index + 1}/{len(paths)}: {name}", flush=True)
record = {"snapshot": "6069b8c188750c489b7bec8af4f23fe496ca6add", "baseCommit": ledger["baseCommit"], "contentVersion": manifest["contentVersion"],
          "renderer": "GitHub Markdown API, mode=gfm, repository context; local responsive CSS",
          "articles": records, "limits": "Not Android rendering or device acceptance."}
(out / "inventory.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8")
print(json.dumps({"articles": len(records), "folder": str(out)}))
