"""Check B210's new reading holders against retained baseline pools."""
from pathlib import Path

files = Path(__file__).parent
source = (files / "b171_reverse_kanji.py").read_text("utf-8").replace("B171", "B210")
source = source.replace("batch-171-progress.json", "batch-210-progress.json").replace("b171-reverse-kanji.json", "b210-integrated-v3-bound-reverse-kanji.json")
source = source.replace("import json", "import io\nimport json\nimport subprocess\nimport tarfile")
source = source.replace(
    "baseline = [card for card in cards if card.kanji not in new]",
    '''current_baseline = [card for card in cards if card.kanji not in new]
base_data = subprocess.check_output(["git", "-c", "core.longpaths=true", "archive", ledger["baseCommit"], "kanji"])
baseline = []
with tarfile.open(fileobj=io.BytesIO(base_data)) as archive:
    for member in archive:
        if member.isfile() and member.name.endswith(".md"):
            metadata, _ = n1lib.parse(archive.extractfile(member).read().decode("utf-8").replace("\\r\\n", "\\n"))
            baseline.append(exposure.PCard(metadata["kanji"], metadata))
baseline_by_id = {card.kanji: card for card in baseline}
assert set(baseline_by_id) == set(by_id) - new''')
source = source.replace("for target in baseline:", "for target in current_baseline:")
source = source.replace(
    "before = exposure.reach(target, kind, answer, baseline, excluded_keys)",
    "before = exposure.reach(baseline_by_id[target.kanji], kind, answer, baseline, excluded_keys)")
source = source.replace(
    'before_small = exposure.reach(target, kind, answer, small, excluded_keys)["reachable"]',
    'old_target = baseline_by_id[target.kanji]\n            old_small = exposure.starter_pool(starter, old_target)\n            before_small = exposure.reach(old_target, kind, answer, old_small, excluded_keys)["reachable"]')
source = source.replace(
    '"limits": "Retained ports, not a live Android run.',
    '"baselineMethod": "Exact accepted-base Git blobs, not corrected retained-card counterfactuals.",\n          "limits": "Retained ports, not a live Android run.')
exec(compile(source, str(files / "b210-reverse-kanji-effective.py"), "exec"))
