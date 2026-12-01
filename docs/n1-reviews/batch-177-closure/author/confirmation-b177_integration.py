"""Recheck B177 against live main without manufacturing an integration merge."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b175_integration.py").read_text("utf-8")
source = source.replace("b175", "b177").replace("B175", "B177").replace("batch-175", "batch-177")
source = source.replace("len(paths) == 45", "len(paths) == 38")
source = source.replace("counts[upstream] == 768 and counts[head] == 778",
                        "counts[upstream] == 788 and counts[head] == 798")
exec(compile(source, str(files / "b177-integration-effective.py"), "exec"))
