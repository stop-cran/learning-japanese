"""Use retained readability and real-browser evidence helpers for B201."""
import sys
from pathlib import Path

F = Path(__file__).parent
kind = sys.argv.pop(1)
if kind == "readability":
    source = (F / "b197_readability.py").read_text("utf-8")
    source = source.replace("b197", "b201").replace("B197", "B201")
elif kind == "scroll":
    source = (F / "b191_scroll_evidence.py").read_text("utf-8")
    source = source.replace("b191", "b201")
    source = source.replace("b201-scroll-review-correction", "b201-scroll-curation")
    source = source.replace("== 25", "== 12").replace('": 25', '": 12')
elif kind == "dossier":
    source = (F / "b200_render_dossier.py").read_text("utf-8")
    source = source.replace("b200", "b201")
    source = source.replace("-render-author-checked", "-render-curation")
    source = source.replace("-scroll-author-checked", "-scroll-curation")
    source = source.replace("0b9ae15a0c09faaf", "7d79a87f7ed74b58")
    source = source.replace("== 38", "== 23").replace("== 20", "== 12")
    source = source.replace('"tableEdgeSheets": 5', '"tableEdgeSheets": 3')
else:
    raise ValueError(kind)
effective = F / ("b201-" + kind + "-effective.py")
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
