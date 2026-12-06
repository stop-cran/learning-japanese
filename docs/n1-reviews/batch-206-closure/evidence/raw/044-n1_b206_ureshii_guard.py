"""Prove whether the actual B206 嬉 header can reach the static inspector's fallback tier."""
import io
import json
import struct
from pathlib import Path

import yaml

from n1_b206_word_check import app, content, files, git, repo, root, rows_to_tsv, run_core, save, sha, writer

source = writer/"b206-native-installed-reading-v1"
record = json.loads((source/"report.json").read_bytes())
binary = (source/"kanji.bin").read_bytes()
assert record["observedAppMain"] == app and record["contentVersion"] == "fe852281482f0166"
assert sha(binary) == record["inputSha256"] == "9d69ca7f9562c8493fb663cd9040c7c0c0f44c92eb7068b274c32c24d272884a"
stream = io.BytesIO(binary)
integer = lambda:struct.unpack(">I",stream.read(4))[0]
field = lambda:stream.read(integer())
count = integer()
assert count == 2050
rows = []
seen = {}
for i in range(count):
    name, raw = field().decode(), field()
    path = f"kanji/{name}.md"
    assert path not in seen
    seen[path] = sha(raw)
    h = yaml.safe_load(raw.decode("utf-8-sig").split("---",2)[1])
    assert h["kanji"] == name
    rows.append([name,*[",".join(a) for a in [h["onyomi"],h["kunyomi"],h.get("quizOnyomi",h["onyomi"]),
                                              h.get("quizKunyomi",h["kunyomi"]),h["distractors"],h["tags"]]]])
assert not stream.read(1) and seen == record["allKanjiHashes"]
static = writer/"b206-gates-author-v1"/"reading_options.txt"
assert "HIT (can be drawn): unlisted reading うつくしい (--extra list) is offered by card(s) 美" in static.read_text(encoding="utf-8")
alg = git(repo,"show",content+":docs/n1-handoffs/2026-11-25/code/lean/reading_options.py")
assert b"need = 3" in alg and b"allowed.update(ks)" in alg
kotlin = git(root/"kca-153-verify","show",app+":core/src/main/kotlin/io/github/stopcran/kanji/core/reading/KanjiReadings.kt")
report = run_core(root/"N1UreshiiReachability.kt","N1UreshiiReachabilityKt",rows_to_tsv(rows))
report.update(installedContentVersion=record["contentVersion"],installedStreamSha256=sha(binary),
              installedKanjiSha256=seen["kanji/嬉.md"],installedManifestSha256=record["manifestSha256"],
              staticReportSha256=sha(static.read_bytes()),archivedInspectorSha256=sha(alg),
              nativeReadingKtSha256=sha(kotlin),runnerSha256=sha(Path(__file__).read_bytes()),
              limits=["The static report remains a real exit 1. It unions the top three fallback keys/tiers with curated keys regardless of whether a fallback slot remains.",
              "The preferred triples fill every wrong slot in all built-in pools containing 嬉, plus Starter padding retaining the original donors. Three deliberate full-pool control variants omit one preferred slot, not one holder from the deck.",
              "Uses the production Kotlin selector with fields from the manifest-bound installed Markdown. Does not change the card, archived inspector, source readings, review policy or app. Not a free-form/sparse-pool, UI or device claim."])
save("n1-b206-ureshii-preferred-proof-fe852281.json",report)
