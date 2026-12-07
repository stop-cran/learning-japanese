"""Complete the five-member author's record; carry explicitly identified pixels."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b209_finish_author_predeferral_unrun.py").read_text("utf-8")


def change(old, new):
    global source
    assert old in source, old
    source = source.replace(old, new)


change('"""Unexecuted six-member completion draft; superseded by the 悌 deferral."""',
       '"""Five-member completion; old bodies/pixels carried and current native witnesses rerun."""')
change('CV = "e9f820e791a54c52"', 'CV = "a2108c4cfdb10a72"')
change('baseline = read("b209-document-round0.json")',
       'baseline = read("b209-document-round0.json")\n'
       'deferred_articles = {"kanji/悌.md", "words/悌.md"}\n'
       'baseline["articles"] = [row for row in baseline["articles"] if row["article"] not in deferred_articles]')
change('b209-author-checks-v2', 'b209-author-checks-v3')
change('b209-draft-v2', 'b209-draft-v3')
change('b209-reverse-word-screen.json', 'b209-five-v3-reverse-word-screen.json')
change('b209-gates-author-v2', 'b209-gates-author-v3')
change('assert CV == checks["contentVersion"] == render["contentVersion"]\n'
       'assert CV == preview["contentVersion"] == revision["contentVersion"] == manifest["contentVersion"]\n'
       'assert checks["manifestSha256"] == revision["manifestSha256"] == sha(manifest_raw)',
       'assert CV == checks["contentVersion"] == manifest["contentVersion"]\n'
       'assert render["contentVersion"] == preview["contentVersion"] == revision["contentVersion"] == "e9f820e791a54c52"\n'
       'assert checks["manifestSha256"] == sha(manifest_raw)\n'
       'assert revision["manifestSha256"] == sha((F / "b209-pre-deferral" / "manifest.json").read_bytes())\n'
       'preview["articles"] = [row for row in preview["articles"] if row["article"] not in deferred_articles]\n'
       'render["captures"] = [row for row in render["captures"] if row["article"] not in deferred_articles]')
change('len(articles) == 19', 'len(articles) == 17')
change('len(viewports) == 38 and len(inspected) == 50',
       'len(viewports) == 34 and len(inspected) == 45')
change('"renderer": render["renderer"], "browser": render["browser"],',
       '"renderer": render["renderer"], "browser": render["browser"],\n'
       '    "captureHeaderContentVersion": render["contentVersion"],\n'
       '    "binding": "All seventeen current article bodies are byte-identical to the inspected v2 bodies. The preview header retains the historical six-member version; these are carried images, not fresh v3 pixel inspections.",')
change('Author directly inspected all listed pixels. Indices 00-11, including their twelve table-right-edge captures, were completed before checkpoint 442; indices 12-18 at both widths were completed afterward. Hash checks bind those inspections; they are not substitutes for them.',
       'Carried author inspections: indices 00-11 and twelve table-edge captures were inspected before checkpoint 442; indices 12-18 at both widths afterward. This record selects the thirty-four full captures and eleven table edges for the seventeen surviving bodies. Hash checks bind those earlier pixel inspections; they are not substitutes or new visual reads.')
change('these nineteen scopes', 'these seventeen scopes')
change('No full-page or table-right-edge capture omitted. Two top-of-page contact sheets were also inspected but are not counted as article coverage.',
       'No capture for an active article is omitted. Four full images and one table edge for the two withdrawn 悌 articles are excluded from current coverage. The original fifty images and round-zero records remain preserved.')
change('"kind": "Retrospective author rubric judgments on the two preserved drafts and actual render evidence, not independent review.",',
       '"kind": "Retrospective author rubric judgments on seventeen active scopes; nineteen-scope originals and the six-member drafts remain preserved. Not independent review.",\n'
       '    "deferredScopes": sorted(deferred_articles),')
change('Target met for all nineteen assigned article scopes', 'Target met for all seventeen active article scopes')
change('"warnings": 31', '"warnings": 24')
change('"errors": 12, "warnings": 15', '"errors": 10, "warnings": 15')
change('Each of six new kanji', 'Each of five new kanji')
change('b209-author-v2-reverse-kanji.json', 'b209-author-v3-bound-reverse-kanji.json')
change('"rubric": {"file": "b209-document-final.json", "sha256": final_sha},',
       '"rubric": {"file": "b209-document-final.json", "sha256": final_sha},\n'
       '    "currentNativeEvidence": [binding(name) for name in (\n'
       '        "b209-native-kanji-v3/reading-five/report.json", "b209-native-kanji-v3/meaning-five/report.json",\n'
       '        "b209-native-words-v3/reading-five/report.json", "b209-native-words-v3/meaning-five/report.json",\n'
       '        "b209-native-type-five-v3/report.json")],\n'
       '    "toolsTests": {"count": 520, "exitCode": 0, **binding("b209-final-tools-tests-v3.txt")},\n'
       '    "acceptedBase": binding("b209-live-base-confirmation-v3.json"),\n'
       '    "deferral": binding("b209-pre-deferral/deferral.json"),')
change('"rulings": [\n', '"rulings": [\n'
       '        "Defer unpublished 悌 after the full-pin reverse screen and controlled native partial-pool exposure. The five surviving cards are not affected by its removal. No claim of invalid Japanese, production UI reachability, or a repaired selector.",\n')
change('"rareHan": rare, "independentReview": "pending", "published": False}',
       '"rareHan": rare, "activeArticles": 17, "carriedImageHeaderVersion": render["contentVersion"], "independentReview": "pending", "published": False}')
effective = F / "b209-finish-author-v3-effective.py"
assert not effective.exists()
effective.write_text(source, "utf-8", newline="\n")
exec(compile(source, str(effective), "exec"))
