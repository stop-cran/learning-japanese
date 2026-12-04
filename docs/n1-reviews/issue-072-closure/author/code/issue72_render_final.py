from pathlib import Path

f = Path(__file__).parent
source = (f / "issue72_render.py").read_text("utf-8")
source = source.replace("75c1e0341e31475412485b23b58bdd06625c8e61", "3beafeb0a4cec1329794c5465416943a75e44b9a")
source = source.replace("75c1e0341e31", "3beafeb0a4ce")
exec(compile(source, "Issue 72 final render", "exec"))
