"""Publish accepted B188, retaining exact CI discovery when the filtered list omits a run."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b181_publish.py").read_text("utf-8")
source = source.replace("b181", "b188").replace("B181", "B188").replace("181", "188")
needle = 'exec(compile(source, str(files / "b188-publication-effective.py"), "exec"))'
assert source.count(needle) == 1
source = source.replace(needle, '''
start = source.index("    for _ in range(20):")
end = source.index('    run("gh", "run", "watch"', start)
source = source[:start] + """    from b188_ci_run import discover_ci
    discovery = discover_ci(gh, REPO, commit)
    runid = str(discovery["run"]["id"])
    discovery_path = FILES / ("b188-ci-discovery-" + commit[:12] + ".json")
    if discovery_path.exists():
        prior = json.loads(discovery_path.read_bytes())
        assert prior["commit"] == commit and prior["run"]["id"] == discovery["run"]["id"]
    else:
        discovery_path.write_text(json.dumps(discovery, indent=2) + "\\\\n", "utf-8", newline="\\\\n")
""" + source[end:]
''' + needle)
exec(compile(source, str(files / "b188-publication-adapter.py"), "exec"))
