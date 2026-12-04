"""Replay non-name reading collisions across published additions, not just the newest batch."""

import argparse
import collections
import gzip
import hashlib
import io
import itertools
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml


def starter_bounds(ro, cards, starter, target, kind, correct, alternate, holders, excluded):
    eligible = lambda c: [key for _, key in c.usable(kind)]
    best_holders = [k for k in holders if ro.best_reading(cards[k], kind, correct)[0] == alternate]
    cutoff = ro.closeness(alternate, correct) if best_holders else -1
    higher = {}
    obligatory = []
    curated_providers = []
    for k in target.distractors:
        if k not in cards or k == target.kanji:
            continue
        keys = eligible(cards[k])
        if alternate in keys:
            curated_providers.append(k)
        if k in starter and keys:
            obligatory.append((k, keys))
    for k, c in starter.items():
        if k == target.kanji or not c.usable(kind):
            continue
        key, score = ro.best_reading(c, kind, correct)
        if key not in excluded and key != correct and score > cutoff:
            higher.setdefault(key, k)
    needed = 3
    minimum = min(len(higher.keys() | (set(outcome) - excluded - {correct}))
                  for outcome in itertools.product(*(keys for _, keys in obligatory)))
    return {"kanji": target.kanji, "kind": kind, "prompt": correct, "alternate": alternate,
            "blocked": not curated_providers and minimum >= needed,
            "optionalOrMandatoryCuratedProviders": curated_providers, "bestProviders": best_holders,
            "closenessIfBest": cutoff if best_holders else None,
            "mandatoryHigherBestKeyCount": len(higher), "mandatoryBestExamples": list(higher.items())[:needed],
            "mandatoryCuratedOptions": obligatory, "minimumPrecedingDistinctKeys": minimum}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("repo", "crosswalk", "dictionary", "output"):
        parser.add_argument(arg)
    parser.add_argument("--overlay", help="Unpublished comparison only: replace named distractor lists in memory")
    parser.add_argument("--add-practice", nargs=3, metavar=("KANJI", "KIND", "READING"),
                        help="Unpublished trial: enable one already-listed, currently unpracticed reading")
    parser.add_argument("--targets", help="Optional subset of the established crosswalk")
    parser.add_argument("--include-nanori", action="store_true", help="Also report name-only informational overlaps")
    args = parser.parse_args()
    cross = json.loads(Path(args.crosswalk).read_bytes())
    rev, who = cross["commit"], cross["assignments"]
    if args.targets:
        who = {k: who[k] for k in args.targets}
    sha = lambda data: hashlib.sha256(data).hexdigest()
    overlay = json.loads(Path(args.overlay).read_bytes()) if args.overlay else None
    trial = None
    if args.add_practice:
        char, kind, reading = args.add_practice
        if len(char) != 1 or kind not in ("on", "kun") or not reading or overlay:
            parser.error("--add-practice needs one kanji, on or kun, and a reading; run separately from --overlay")
        trial = {"kanji": char, "kind": kind, "reading": reading}
    if overlay:
        assert overlay["baseCommit"] == rev

    def git(*args_, data=None):
        return subprocess.check_output(["git", "-C", args.repo, *args_], input=data)

    def blobs(paths):
        paths = sorted(set(paths))
        data = io.BytesIO(git("cat-file", "--batch", data="".join(f"{rev}:{p}\n" for p in paths).encode()))
        out = {}
        for p in paths:
            hdr = data.readline().split()
            assert len(hdr) == 3 and hdr[1] == b"blob", (p, hdr)
            out[p] = data.read(int(hdr[2]))
            assert data.read(1) == b"\n"
        assert not data.read(1)
        return out

    assert git("rev-parse", rev + "^{commit}").decode().strip() == rev
    cpaths = [p for p in git("ls-tree", "-r", "-z", "--name-only", rev, "--", "kanji").decode().split("\0")
              if re.fullmatch(r"kanji/[^/]+\.md", p)]
    lpaths = sorted({v["path"] for v in who.values() if v.get("batch")})
    leandir = "docs/n1-handoffs/2026-11-25/code/lean/"
    modules = [leandir + name + ".py" for name in ("reading_exposure", "reading_options", "n1lib")]
    kdpath = "docs/n1-sources/kanjidic2-selected.xml"
    pinpath = "docs/n1-sources/continuation-20261201-inputs.json"
    raw = blobs(cpaths + lpaths + modules + [kdpath, pinpath])
    pin, = json.loads(raw[pinpath])["inputs"].values()
    db = Path(args.dictionary).read_bytes()
    assert sha(db) == pin["sha256"]
    xml = gzip.decompress(db)
    assert sha(xml) == pin["xmlSha256"]

    with tempfile.TemporaryDirectory() as td:
        for p in modules:
            (Path(td) / Path(p).name).write_bytes(raw[p])
        sys.path.insert(0, td)
        import reading_exposure as rx
        import reading_options as ro

        cards = {}
        for p in cpaths:
            text = raw[p].decode("utf-8-sig").replace("\r\n", "\n")
            fm = yaml.safe_load(text.split("---\n", 2)[1])
            k = fm["kanji"]
            assert p == f"kanji/{k}.md" and k not in cards
            if overlay and k in overlay["cards"]:
                v = overlay["cards"][k]
                assert sha(raw[p]) == v["baseSha256"] and fm["distractors"] == v["old"]
                fm["distractors"] = v["new"]
            if trial and k == trial["kanji"]:
                field = "onyomi" if trial["kind"] == "on" else "kunyomi"
                ask = "quiz" + field.capitalize()
                before = fm.get(ask, fm[field])
                if trial["reading"] not in fm[field] or trial["reading"] in before:
                    parser.error(f"{k}: {trial['reading']} must be present in {field} and absent from practice")
                after = [r for r in fm[field] if r in before or r == trial["reading"]]
                trial.update(before=before, after=after, articleSha256=sha(raw[p]))
                fm[ask] = after
            cards[k] = rx.PCard(k, fm)
        assert who.keys() <= cards.keys()
        if trial and "after" not in trial:
            parser.error("--add-practice target does not have a kanji card in this snapshot")
        if trial:
            offered = cards[trial["kanji"]].quiz_readings(trial["kind"])
            if trial["reading"] not in offered:
                parser.error("--add-practice reading is not offered under the selector's stem and count limits")
        if overlay:
            assert overlay["cards"].keys() <= cards.keys()
        pools = dict(rx.pools_of(list(cards.values())))
        pools["N2 stack"] = [c for c in cards.values() if set(c.tags) & {f"jlpt-n{i}" for i in range(2, 6)}]
        starter = [c for c in cards.values() if "starter" in c.tags]
        holders = {kind: collections.defaultdict(set) for kind in ro.KINDS}
        for k, c in cards.items():
            for kind in ro.KINDS:
                for _, key in c.usable(kind):
                    holders[kind][key].add(k)
        att = {k: collections.defaultdict(set) for k in who}
        skipped = []

        def add(k, reading, source):
            key = ro.key(reading)
            if not re.fullmatch(r"[ぁ-ゖー]+", key):
                skipped.append([k, reading, source])
                return
            att[k][key].add(source)

        kd = ET.fromstring(raw[kdpath])
        covered_kd = set()
        for node in kd.findall("character"):
            k = node.findtext("literal")
            if k not in who:
                continue
            covered_kd.add(k)
            for rd in node.findall("reading_meaning/rmgroup/reading"):
                kind = rd.get("r_type")
                if kind in ("ja_on", "ja_kun"):
                    add(k, rd.text, "KANJIDIC2:" + kind)
            for rd in node.findall("reading_meaning/nanori"):
                add(k, rd.text, "KANJIDIC2:nanori")
        assert covered_kd == who.keys()
        for _, entry in ET.iterparse(io.BytesIO(xml), events=("end",)):
            if entry.tag != "entry":
                continue
            kanji = {x.findtext("keb") for x in entry.findall("k_ele")
                     if "search-only kanji form" not in [f.text for f in x.findall("ke_inf")]}
            for k in kanji & who.keys():
                for r in entry.findall("r_ele"):
                    restrictions = [x.text for x in r.findall("re_restr")]
                    if (restrictions and k not in restrictions) or r.find("re_nokanji") is not None:
                        continue
                    if "search-only kana form" in [i.text for i in r.findall("re_inf")]:
                        continue
                    rd = r.findtext("reb")
                    senses = [i for i, s in enumerate(entry.findall("sense"), 1)
                              if (not s.findall("stagk") or k in [x.text for x in s.findall("stagk")])
                              and (not s.findall("stagr") or rd in [x.text for x in s.findall("stagr")])]
                    if senses:
                        add(k, rd, "JMdict:" + entry.findtext("ent_seq") + ":" + ",".join(map(str, senses)))
            entry.clear()
        fields = ("on", "kun", "readings", "outside", "outsideTable", "additionalOutsideTable")
        kpcards = set()
        for p in lpaths:
            d = json.loads(raw[p])
            s = d.get("sources", {})
            if not isinstance(s, dict):
                continue
            for k, v in s.get("characterEntries", {}).items():
                if k not in who or not isinstance(v, dict):
                    continue
                for key in fields:
                    if isinstance(v.get(key), list):
                        for val in v[key]:
                            if isinstance(val, str):
                                add(k, val, "characterEntry:" + str(d["batch"]))
                                kpcards.add(k)
            for k, readings in s.get("readingSafetyAdditions", {}).items():
                if k in who:
                    assert isinstance(readings, list)
                    for rd in readings:
                        add(k, rd, "extra:" + str(d["batch"]))
        hits = []
        padded_bounds = []
        starter_by_id = {c.kanji: c for c in starter}
        assert all(ord(ch) <= 0xffff for c in cards.values() for kind in ro.KINDS
                   for _, key in c.usable(kind) for ch in key), "Check Kotlin UTF-16 closeness before using this bound"
        counts = collections.Counter()
        for k in sorted(who):
            target = cards[k]
            excluded = ro.excluded_keys(target)
            usable = {v: sorted(s) for v, s in att[k].items()
                      if v not in excluded and (args.include_nanori or s != {"KANJIDIC2:nanori"})}
            applied = {name: pool for name, pool in pools.items() if target in pool}
            spool = rx.starter_pool(starter, target)
            for kind in ro.KINDS:
                collisions = {v: sorted(holders[kind][v] - {k}) for v in usable if holders[kind][v] - {k}}
                for prompt in target.quiz_readings(kind):
                    correct = ro.key(prompt)
                    counts["prompts"] += 1
                    if not collisions:
                        continue
                    counts["promptsWithInventoryOverlap" if args.include_nanori else "promptsWithNonNameInventoryOverlap"] += 1
                    current = {name: rx.reach(target, kind, correct, pool, excluded)["reachable"]
                               for name, pool in applied.items()}
                    current["Starter + target"] = rx.reach(target, kind, correct, spool, excluded)["reachable"]
                    for v, offered in collisions.items():
                        counts["potentialPromptReadingPairs"] += 1
                        padded_bounds.append(starter_bounds(ro, cards, starter_by_id, target, kind, correct,
                                                            v, offered, excluded))
                        drawn = [name for name, values in current.items() if v in values]
                        extra_holders = []
                        if not drawn:
                            for h in offered:
                                c = cards[h]
                                if c not in spool and v in rx.reach(target, kind, correct, spool + [c], excluded)["reachable"]:
                                    extra_holders.append(h)
                        if drawn or extra_holders:
                            hits.append(dict(kanji=k, batch=who[k].get("batch"), kind=kind, prompt=correct,
                                             alternate=v, sources=usable[v], pools=drawn, oneHolder=extra_holders,
                                             offeredBy=offered))
                        else:
                            counts["latentPromptReadingPairs"] += 1
        report = {"commit": rev, "crosswalkSha256": sha(Path(args.crosswalk).read_bytes()),
                  "dictionaryGzipSha256": pin["sha256"], "dictionaryXmlSha256": pin["xmlSha256"],
                  "checkerModuleSha256": {p: sha(raw[p]) for p in modules}, "frozenCharactersSha256": sha(raw[kdpath]),
                  "poolSizes": {**{k: len(v) for k, v in pools.items()}, "Starter": len(starter)},
                  "targets": len(who), "characterEntryOverlayTargets": len(kpcards), "counts": dict(counts),
                  "hits": hits, "skippedNonKanaOrAnnotatedStrings": skipped,
                  "starterSupersetBounds": {
                      "counts": dict(collections.Counter("blocked" if r["blocked"] else "notCertified"
                                                         for r in padded_bounds)),
                      "cases": padded_bounds,
                      "scope": ("Sufficient condition for every pool containing all Starter cards and this target "
                                "with any extra cards from this same snapshot, count=4. No curated provider may "
                                "produce the alternate. Three distinct allowed keys must precede it in every "
                                "mandatory curated outcome plus the Starter best keys strictly ahead of it. If no "
                                "card picks the alternate as its best, all eligible Starter best keys precede the "
                                "deep fallback. Extra distinct choices can fill the three slots sooner but cannot "
                                "displace a mandatory choice without filling a slot. Not certified does not imply "
                                "a possible draw. This is not a proof for reduced/custom pools or unknown readings.")},
                  "limits": ("Static source-matched Python selector; no emulator or phone. The deep fallback is a "
                             "superset. Nanori alone do not count as ordinary readings. Includes available structured "
                             "per-batch character entries/safety additions, not every historical free-text note. "
                             "Single-kanji JMdict spellings can be obscure, name-like or represent whole words. "
                             "A hit needs source/sense and delivery-history review; arbitrary multi-borrower pools "
                             "are not exhausted. One-holder search is used only when no checked base pool hits.")}
        if overlay:
            report["unpublishedCandidate"] = {"sha256": sha(Path(args.overlay).read_bytes()), **overlay}
        if trial:
            report["unpublishedPracticeTrial"] = trial
        if args.targets or args.include_nanori:
            report["filter"] = {"targets": args.targets, "includeInformationalNameOnly": args.include_nanori}
        Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({key: report[key] for key in ("targets", "poolSizes", "characterEntryOverlayTargets", "counts")}))
        print(json.dumps({"hits": len(hits), "affectedTargets": len({v["kanji"] for v in hits}),
                          "takeoverTargets": sorted({v["kanji"] for v in hits if (v["batch"] or 0) >= 171}),
                          "skippedStrings": len(skipped)}))


if __name__ == "__main__":
    main()
