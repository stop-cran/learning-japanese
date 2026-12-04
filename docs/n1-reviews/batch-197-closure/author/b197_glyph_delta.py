from pathlib import Path

f = Path(__file__).parent
source = (f / "b194_glyph_delta.py").read_text("utf-8")
source = source.replace("b194", "b197")
source = source.replace("e0a101ce5ee6b28988abd1379d2553f769f61f49",
                        "0b071ffdd2aba7170dcf147d99d1d7ecdf17d482")
source = source.replace("(21,13)", "(26,15)")
exec(compile(source, "B197 exact-commit glyph inventory", "exec"))
