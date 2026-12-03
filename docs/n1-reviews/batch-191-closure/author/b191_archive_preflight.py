"""Exercise the actual closure capture guard without running closure."""
import ast
import hashlib
import re
import tempfile
from pathlib import Path, PurePosixPath

files = Path(__file__).parent
script = files / "b191_close.py"
tree = ast.parse(script.read_text("utf-8"))
definitions = [node for node in tree.body
               if isinstance(node, ast.FunctionDef) and node.name in {"sha", "plan"}]
assert len(definitions) == 2
scope = {
    "FILES": files, "captures": {}, "PurePosixPath": PurePosixPath,
    "hashlib": hashlib, "re": re,
}
exec(compile(ast.Module(body=definitions, type_ignores=[]), str(script), "exec"), scope)
failures = []
for relative in (
    "b191_close.py",
    "b191-evidence/final/strokes/0895f.svg",
    "b191-semantic-delta-6addb7535f4e/printed-word-audit.diff",
):
    try:
        scope["plan"](files / relative, "author/" + relative)
    except AssertionError as error:
        failures.append({"source": relative, "error": str(error)})
with tempfile.NamedTemporaryFile(dir=files, prefix="b191-preflight-", suffix=".txt", delete=False) as fixture:
    fixture_path = Path(fixture.name)
    fixture.write(b"<" + b"developer" + b">\nSynthetic disallowed-wrapper fixture.\n")
try:
    rejected = False
    try:
        scope["plan"](fixture_path, "author/synthetic-private-wrapper.txt")
    except AssertionError:
        rejected = True
    assert rejected, "A raw private-instruction wrapper must still be rejected."
finally:
    fixture_path.unlink()
assert failures == [], failures
assert len(scope["captures"]) == 3
print("Closure guard accepts its own source and licensed stroke evidence, and rejects raw instruction wrappers.")
