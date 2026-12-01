"""Keep corrected and committed final B179 diagnostics exactly accountable."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b178_integrated_equality.py").read_text("utf-8")
source = source.replace("b178", "b179").replace("B178", "B179")
source = source.replace("b179-gates-review-fixes", "b179-gates-reconciled")
source = source.replace('("review-fixes", "integrated-committed")',
                        '("reconciled", "integrated-committed")')
source = source.replace(
    "Nine inherited errors and 39 warnings remain. The older かす superset flag is resolved only for the exact tested pools; the printed 香水 flag predates the batch. No native or arbitrary-pool acceptance is inferred.",
    "37 inherited errors and 54 surviving warnings remain. The older 漆/しち superset flag is distinct from nondrawability in the exact tested pools. No new word-reading collision; no native or arbitrary-pool acceptance is inferred.")
exec(compile(source, str(files / "b179-integrated-equality-effective.py"), "exec"))
