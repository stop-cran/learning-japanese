"""Preserve actual response models and delivered ranges for B196 App reviews."""
from pathlib import Path
import sys

files = Path(__file__).parent
source = (files / "b193_review_receipt.py").read_text("utf-8")
source = source.replace("b193", "b196").replace("B193", "B196")
source = source.replace("28c158bf2457baf879afb04a6f53503d4e0aa381",
                        "e153f59b6357bb07226ff50cff7ff4c9e723d236")
source = source.replace('"b196-sources-"', '"b196-packet-"')
source = source.replace('supplement=files/("b196-packet-"',
                        'supplement=files/("b196-mechanical-"')
source = source.replace('"b196-render-integrated"', '"b196-render-citation"')
source = source.replace('"b196-scroll-integrated"', '"b196-scroll-citation"')
if "--confirmation" in sys.argv:
    old = 'initialfile,=(files/"b196-review-runs").glob(args.facet+"-*-receipt.json")'
    assert old in source
    source = source.replace(old,
        'initialfile=max((files/"b196-review-runs").glob(args.facet+"-*-receipt.json"), '
        'key=lambda p: json.loads(p.read_bytes())["eventBytes"])')
    source = source.replace("8ba3a1ad64cc448acb7ff63fc13d269ecc00b712",
                            "9b8709dda7438272aade09b7ceab268fb994a261")
    source = source.replace('expected=["overview.txt","learner.diff"]',
        'expected=["overview.txt","learner.diff", *sorted(k for k in inventory if k.startswith("articles-"))]')
exec(compile(source, "B196 reader receipt", "exec"))
