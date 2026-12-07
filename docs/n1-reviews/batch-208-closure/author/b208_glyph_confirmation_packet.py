"""Create an additive final packet, retaining the initial and first correction packets."""
from pathlib import Path

F = Path(__file__).parent
source = (F / "b208_confirmation_packet.py").read_text("utf-8")
replacements = {
    'SHA = "1c4b43ec20bf4cf672aff57f9086c703fcd7511e"':
        'SHA = "905d3f665706fcb7c2172ce1d04af9e6022f32f0"',
    "b208-review-freeze-corrected-v1.json": "b208-review-freeze-glyph-v1.json",
    "b208-review-checks-v5": "b208-glyph-checks",
    'changed = sorted(json.loads((F / "b208-draft-v5" / "review-correction.json").read_bytes())["changedArticles"])':
        'changed = sorted(ledger["sources"]["glyphCorrection"]["changedSinceInitial"])',
    "len(all_articles) == 20 and len(changed) == 12": "len(all_articles) == 21 and len(changed) == 13",
    "corrected-v1": "glyph-v1",
    "b208-native-type-final-v1": "b208-native-type-final-final-v2",
    "b208-gates-review-v5": "b208-gates-glyph-v1",
    "b208-review-final-render-bindings.json": "b208-glyph-final-render-bindings.json",
    "len(fresh_images) == 30": "len(fresh_images) == 33",
    'chunks("fresh-render-index"': 'chunks("changed-render-index"',
    '"freshImages": 30, "carriedImages": 23,':
        '"changedArticleImages": 33, "unchangedArticleImages": 23, "latestRoundFreshImages": 6, "earlierRoundCarriedImages": 50,',
    "All30 fresh captures were inspected by the writer. Earlier23 observations apply only to eight byte-identical article bodies. These are not independent confirmation observations.":
        "Writer inspections cumulatively cover all56 bound images: six freshly inspected for this glyph correction and50 carried for19 byte-identical bodies. Of the56,33 depict13 articles changed since the initial candidate;23 depict eight unchanged articles. Not independent confirmation observations.",
    "seven retained kanji plus the newly scoped retained word 俊足 =20 articles.":
        "eight retained kanji plus the retained word 俊足 =21 articles; 包 is newly scoped for its coupled mnemonic/citation delta.",
    "12 article bodies changed since the original review": "13 article bodies changed since the original review",
    "eight modified, zero removed": "nine modified, zero removed",
    "then-dirty initial HEAD": "then-dirty first-correction HEAD1c4b43ec",
    "legacy lint13 errors/30 warnings": "legacy lint13 errors/33 warnings",
}
for old, new in replacements.items():
    assert old in source, old
    source = source.replace(old, new)
marker = 'put("inventory.json", json_text(inventory))'
assert source.count(marker) == 1
addition = r'''
PREVIOUS = "1c4b43ec20bf4cf672aff57f9086c703fcd7511e"
glyph_names = ["kanji/包.md", "kanji/巴.md"]
assert set(subprocess.check_output(git + ["diff", "--name-only", PREVIOUS, SHA, "--", "kanji", "words"]).decode().splitlines()) == set(glyph_names)
put("glyph-diff.txt", subprocess.check_output(git + ["diff", "--no-ext-diff", PREVIOUS, SHA, "--"] + glyph_names))
chunks("glyph-articles", [
    f"=== {name}; commit {SHA} ===\n" +
    "\n".join(f"{i}: {line}" for i, line in enumerate(blob(SHA, name).decode("utf-8").splitlines(), 1)) + "\n\n"
    for name in glyph_names
])
put("glyph-correction.json", json_text(ledger["sources"]["glyphCorrection"]))
put("glyph-probe.json", (F / "b208-glyph-adjudication" / "receipt.json").read_bytes())
put("official-pdf-source.json", (F / "b208-glyph-adjudication" / "official-pdf-source.json").read_bytes())
prior_c1 = F / "b208-review-runs" / "correctness" / "confirmation-v1"
put("prior-correctness-confirmation.txt", (prior_c1 / "report-1.md").read_bytes())
prior_receipt = json.loads((prior_c1 / "receipt.json").read_bytes())
put("prior-correctness-confirmation-delivery.json", json_text({
    key: prior_receipt[key] for key in (
        "snapshot", "observedResponseModels", "observedUsageModels", "commonMissing",
        "completeTextFiles", "partialTextFiles", "reports", "limits")
}))
glyph_images = []
for row in visual["captures"]:
    if row["article"] in glyph_names:
        glyph_images.append({"article": row["article"], "viewport": row["viewport"],
                             "path": row["path"], "sha256": row["screenshotSha256"]})
        for edge in row["rightEdgeImages"]:
            glyph_images.append({"article": row["article"], "viewport": "mobile table-right edge",
                                 "path": edge["path"], "sha256": edge["sha256"]})
for name in ("joyo-p140-match01.png", "notes-default.png", "notes-enlarged-same-font.png"):
    path = F / "b208-glyph-adjudication" / name
    glyph_images.append({"sourceEvidence": name, "path": str(path), "sha256": sha(path.read_bytes())})
assert len(glyph_images) == 9
put("glyph-image-index.json", json_text(glyph_images))
'''
source = source.replace(marker, addition + "\n" + marker)
exec(compile(source, str(F / "b208-glyph-confirmation-packet-effective.py"), "exec"))
