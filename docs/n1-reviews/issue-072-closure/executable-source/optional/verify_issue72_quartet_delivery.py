"""Verify that every sampled seed can be mapped to its displayed four IDs and titles in the #72 evidence."""

import json
from pathlib import Path
import sys


def verify(records):
    assert len(records) == 10
    expected_pools = {"All", "Starter+target"}
    assert {r["pool"] for r in records} == expected_pools
    assert len({(r["kanji"], r["pool"]) for r in records}) == 10
    for r in records:
        key = (r["kanji"], r["pool"])
        if not r.get("quartets"):
            raise ValueError(f"{key}: no complete seed-to-quartet evidence")
        mapped = {}
        identities = set()
        for quartet in r["quartets"]:
            labels = {opt["kanji"]: opt["title"] for opt in quartet["choices"]}
            assert len(quartet["choices"]) == len(labels) == len(set(labels.values())) == 4 and r["kanji"] in labels, key
            assert all(labels.values()) and tuple(sorted(labels)) not in identities
            identities.add(tuple(sorted(labels)))
            for ordering in quartet["orders"]:
                assert len(ordering["kanji"]) == 4 and set(ordering["kanji"]) == labels.keys()
                for seed in ordering["seeds"]:
                    assert seed not in mapped
                    mapped[seed] = [(c, labels[c]) for c in ordering["kanji"]]
        assert len(identities) == r["sampledQuartets"] and mapped.keys() == set(range(64)), key
    return sum(len(r["quartets"]) for r in records)


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_bytes())
    records = data["meaning"] if "meaning" in data else data["stages"]["withUnpublishedPatch"]["meaningResults"]
    print(verify(records), "target/pool quartets; actual ordered choices with titles preserved for 640 seeds")
