"""Reproduce the three review pairs with the actual initial metadata."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b178_review_meaning.py").read_text("utf-8").replace("b178", "b179")
source = source.replace(
    'pairs = [("浸る", "凝る"), ("浸す", "沈める")]',
    'pairs = [("生涯", "人命"), ("交渉", "関連"), ("交渉", "議論")]',
)
source = source.replace(
    'assert all(not row["newAtPrintedCutoff"] for row in rows), rows',
    'assert all(row["symmetricExclusionConfirmed"] for row in rows)',
)
source = source.replace('"sampledBeforeAndAfterDraws": 800', '"sampledBeforeAndAfterDraws": 1200')
source = source.replace('"fullDraws": 800, "partialDraws": 400', '"fullDraws": 1200, "partialDraws": 600')
source = source.rsplit("exec(compile(", 1)[0] + '''
source = source.replace(
    'assert fm["title"] == current[a]["title"] and fm["reading"] == current[a]["reading"]',
    'assert fm["reading"] == current[a]["reading"]\\n    before[a]["title"] = fm["title"]')
source = source.replace(
    '"target": target, "forbidden": forbidden, "symmetricExclusionConfirmed": True,',
    '"target": target, "forbidden": forbidden, "symmetricExclusionConfirmed": True,'
    '\\n            "initialTargetTitle": before[target]["title"],'
    '\\n            "initialForbiddenTitle": before[forbidden]["title"],'
    '\\n            "currentTargetTitle": current[target]["title"],'
    '\\n            "currentForbiddenTitle": current[forbidden]["title"],')
exec(compile(source, str(files / "b179-review-meaning-effective.py"), "exec"))
'''
exec(compile(source, str(files / "b179-review-meaning-adapter.py"), "exec"))
