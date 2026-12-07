"""Keep preflight v1 intact; strip writer choices from the dispatched source projection."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_packet.py").read_text("utf-8")
source = source.replace('exec(compile(setup, "B208 common packet setup", "exec"))',
    '''setup = setup.replace('"b208-packet-"', '"b208-packet-v2-"')
exec(compile(setup, "B208 common packet setup", "exec"))''')
source = source.replace('"b208-panel-state.json"', '"b208-panel-state-v2.json"')
source = source.replace("b208-mechanical-{snapshot[:12]}", "b208-mechanical-v2-{snapshot[:12]}")
start, end = source.index("def neutral(value):"), source.index('\n\nfor field in ("dictionaryPin"')
source = source[:start] + '''def neutral(value):
    hidden = {"reason", "untaggedJustification", "authorDecisions", "originalAuthorSelection",
              "formation", "formationNotes", "senseBoundaries", "decisions", "decision",
              "authorChecks", "documentScoring", "meaningFallbackScreen", "disposition",
              "boundedGapSearch", "unadoptedSearches", "glyphLimit", "quotationBoundary",
              "qualifiedUse"}
    if isinstance(value, dict):
        result = {k: neutral(v) for k, v in value.items() if k not in hidden}
        if "observation" in result:
            observed = result["observation"]
            for marker in (
                " This supports", " This is source-backed", " This does not authorize",
                " A two-trees-plus-decoration", " A learner definition",
                " The article uses", " The traced native", " The 広報 comparison",
            ):
                observed = observed.split(marker, 1)[0]
            observed = observed.replace(
                ", not a derivation of southeast from two selves.", ".")
            observed = observed.replace(
                "The additional publisher readings いなか and むらざと are not additions to the frozen metadata.",
                "Also lists the readings いなか and むらざと.")
            observed = observed.replace(
                "; it does not equate every use with paid advertising.", ".")
            observed = observed.replace(
                "; this supplemental reading must remain in lexical safety evidence.", ".")
            observed = observed.split("; JMdict's search-only flag", 1)[0]
            if not observed.endswith("."):
                observed += "."
            result["observation"] = observed
        if "limit" in result and isinstance(result["limit"], str):
            result["limit"] = result["limit"].replace(
                "字通's historical-kana display しゆんげん is not treated as a distinct phonemic reading.",
                "字通 displays the heading しゆんげん.")
            result["limit"] = result["limit"].replace(
                "字通's historical-kana heading しゆんげん is not treated as a separate phonemic reading.",
                "字通 displays the heading しゆんげん.")
            result["limit"] = result["limit"].replace(
                "; that quotation is not used.", ".")
            result["limit"] = result["limit"].replace(
                ", which are not quoted in the article.", ".")
        return result
    if isinstance(value, list):
        return [neutral(v) for v in value]
    return value
''' + source[end:]
exec(compile(source, str(F / "b208-packet-v2-effective.py"), "exec"))
