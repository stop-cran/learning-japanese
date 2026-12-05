"""Recheck the unpaired sickle word against the corrected committed global pool."""
import subprocess
from pathlib import Path

F = Path(__file__).parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()
assert subprocess.check_output(["git", "rev-parse", "HEAD^"]).decode().strip() == \
    "181eda62b441b4be3b8df5c191a7a81acfed2cc5"
source = (F / "b196_unguarded_meaning.py").read_text("utf-8")
source = source.replace("batch-196", "batch-198").replace("b196", "b198")
source = source.replace("e153f59b6357bb07226ff50cff7ff4c9e723d236", head)
source = source.replace('["発酵", "邦人", "酵素"]', '["鎌"]')
source = source.replace('"totalDraws": 300', '"totalDraws": 100').replace('"draws": 300', '"draws": 100')
source = source.replace("These three new words have", "This new word has").replace("they are absent", "it is absent")
namespace = {"__name__": "__main__", "__file__": str(F / "b198-review-checks" / "unguarded-effective.py")}
exec(compile(source, namespace["__file__"], "exec"), namespace)
