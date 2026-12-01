"""Reuse signed exact-commit publication, including the adopted legacy warning receipt."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_publish.py").read_text("utf-8")
assert 'LEDGER = "docs/n1-sources/batch-171-progress.json"' in source
assert '"--batch", "171"' in source
source = source.replace("b171", "b174").replace("B171", "B174")
source = source.replace("batch-171", "batch-174").replace("batch 171", "batch 174")
source = source.replace('"--batch", "171"', '"--batch", "174"')
old = '"contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed"):'
assert source.count(old) == 1
source = source.replace(old, '"contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed",\n'
                       '                "legacyZipWithinOldClientLimits", "legacyZipWarnings"):')
assert "171" not in source
exec(compile(source, str(files / "b171_publish.py"), "exec"))
