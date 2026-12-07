"""Run retained audit code with this writer's explicit repository and source pin."""
from pathlib import Path
import hashlib
import importlib.util
import os
import runpy
import sys

root = Path.cwd()
files = Path(__file__).parent
lean = root / "docs" / "n1-handoffs" / "2026-11-25" / "code" / "lean"
spec = importlib.util.spec_from_file_location("n1lib", lean / "n1lib.py")
module = importlib.util.module_from_spec(spec)
sys.modules["n1lib"] = module
spec.loader.exec_module(module)
module.REPO = root
module.INPUTS = files / "n1-inputs"
module.LEAN = lean
module.CACHE = files / "n1-cache"
module.JMDICT_GZ = module.INPUTS / "JMdict_e.gz"
module.KANJIDIC_GZ = root / "docs" / "n1-sources" / "kanjidic2-selected.xml"
assert hashlib.sha256(module.JMDICT_GZ.read_bytes()).hexdigest() == "b73d8e46647f8183fa92ebe419f016b278223fb4db2b7458edfffc2bb0a86417"
os.environ.update(N1_REPO=str(root), N1_LEAN=str(lean))
sys.path.insert(0, str(lean))
target = Path(sys.argv[1])
sys.argv = [str(target), *sys.argv[2:]]
runpy.run_path(str(target), run_name="__main__")
