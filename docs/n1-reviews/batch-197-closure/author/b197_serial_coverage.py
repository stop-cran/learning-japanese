"""Audit cumulative B197 correctness reads without erasing the initial failure."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b196_serial_coverage.py").read_text("utf-8")
source = source.replace("b196", "b197")
source = source.replace("b5cdcfb0-cf73-4dd4-9f3f-6d80f5e3fee0",
                        "9cd3bb49-566c-4c8f-83bf-a9c82ad43e33")
source = source.replace("e153f59b6357", "76d44067bd16")
source = source.replace('"quiz-readingDispositions-", "stroke-evidence-",',
                        '"quiz-readingDispositions-", "stroke-evidence-", "frozen-", "external-", "source-record-",')
exec(compile(source, "B197 cumulative serial coverage", "exec"))
