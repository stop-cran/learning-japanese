"""Preserve actual response models and delivered ranges for B197 App reviews."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b193_review_receipt.py").read_text("utf-8")
source = source.replace("b193", "b197").replace("B193", "B197")
source = source.replace("28c158bf2457baf879afb04a6f53503d4e0aa381",
                        "76d44067bd16201e0c3f82b95dd9c040790925aa")
source = source.replace('"b197-sources-"', '"b197-packet-"')
source = source.replace('supplement=files/("b197-packet-"', 'supplement=files/("b197-mechanical-"')
source = source.replace('"b197-render-integrated"', '"b197-render-labels-fixed"')
source = source.replace('"b197-scroll-integrated"', '"b197-scroll-labels-fixed"')
old = '    initialfile,=(files/"b197-review-runs").glob(args.facet+"-*-receipt.json")'
assert source.count(old) == 1
source = source.replace(old, '''    candidates = list((files/"b197-review-runs").glob(args.facet+"-*-receipt.json"))
    assert candidates
    initialfile = max(candidates, key=lambda p: json.loads(p.read_bytes())["eventBytes"])''')
source = source.replace("8ba3a1ad64cc448acb7ff63fc13d269ecc00b712",
                        "0b179ddb4f7031845972d83c7326d1be561b1b88")
source = source.replace('"b197-render-confirmation"', '"b197-review-prose-render-proposed"')
source = source.replace('"b197-scroll-confirmation"', '"b197-review-prose-scroll"')
source = source.replace(
    '    expected=["overview.txt","learner.diff"]',
    '''    expected=["overview.txt", "learner.diff", "original-"+args.facet+".txt",
              "selector-binding.json", "evidence-summary.txt",
              *(k for k in inventory if k.startswith("articles-"))]''')
old_zones = '("scroll",scroll)]'
assert source.count(old_zones) == 1
source = source.replace(
    old_zones,
    '("scroll",scroll),("sakugo-render",files/"b197-sakugo-render-f1")]')
exec(compile(source, "B197 reader receipt", "exec"))
