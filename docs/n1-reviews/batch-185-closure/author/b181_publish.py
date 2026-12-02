"""Publish accepted B181 with exact captured bytes and package-aware receipts."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_publish.py").read_text("utf-8")
source = source.replace("b171", "b181").replace("B171", "B181")
source = source.replace("batch-171", "batch-181").replace("batch 171", "batch 181")
source = source.replace('"--batch", "171"', '"--batch", "181"')
assert "171" not in source
marker = '"contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed"):'
assert source.count(marker) == 1
source = source.replace(marker, '"contributorEvidenceExcluded", "perFileLimitsAndSafePathsPassed",\n'
                        '                "legacyZipWithinOldClientLimits", "legacyZipWarnings"):')
marker = 'def sign(message):'
assert source.count(marker) == 1
source = source.replace(marker, '''
def check_staged():
    inventory = json.loads((ROOT / CLOSURE / "capture-inventory.json").read_bytes())
    paths = subprocess.check_output(
        ["git", "-c", "core.longpaths=true", "diff", "--cached", "--name-only", "-z"],
        cwd=ROOT).decode("utf-8").strip("\\0").split("\\0")
    authored = []
    checked = 0
    for path in paths:
        relative = path.removeprefix(CLOSURE + "/")
        if path.startswith(CLOSURE + "/") and relative in inventory["files"]:
            payload = subprocess.check_output(
                ["git", "-c", "core.longpaths=true", "show", ":" + path], cwd=ROOT)
            assert hashlib.sha256(payload).hexdigest() == inventory["files"][relative]["sha256"], path
            checked += 1
        else:
            authored.append(path)
    if authored:
        run("git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check", "--", *authored)
    print(json.dumps({"capturedFilesStagedByteExact": checked, "authoredPathsWhitespaceChecked": len(authored)}))


''' + marker)
marker = 'run("git", "-c", "core.whitespace=cr-at-eol", "diff", "--cached", "--check")'
assert source.count(marker) == 2
source = source.replace(marker, "check_staged()")
source = source.replace('args = ("git", "-c", "core.longpaths=true", *args[1:])',
                        'args = ("git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", *args[1:])')
exec(compile(source, str(files / "b181-publication-effective.py"), "exec"))
