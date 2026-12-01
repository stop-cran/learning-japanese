"""Preserve bounded source observations, attribution and provisional reconciliation."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import shutil

root = Path.cwd()
files = Path(__file__).parent
closure = root / "docs/n1-reviews/batch-174-closure"
author = closure / "author"
author.mkdir(parents=True, exist_ok=True)
(closure / ".gitattributes").write_text("* -text\n", "ascii", newline="\n")

def preserve(source, destination):
    payload = source.read_bytes()
    if destination.exists():
        assert destination.read_bytes() == payload
    else:
        destination.parent.mkdir(exist_ok=True, parents=True)
        destination.write_bytes(payload)


for name in ("b174_content.py", "b174_render.py", "b174_external_evidence.py",
             "b174_prepare.py", "b174_gates.py", "b174_local_proofs.py",
             "b174_word_reading_proof.py", "b174_reverse_kanji.py",
             "b174_panel.py", "b174_manifest_evidence.py", "b174_trace.py",
             "b174_review_sources.py", "b174_review_comparisons.py",
             "b174_review_update.py", "b174_meaning_regressions.py", "b174_review_evidence.py"):
    preserve(files / name, author / name)
for folder in ("b174-review-sources", "b174-quiz-comparison-sources"):
    for path in (files / folder).iterdir():
        preserve(path, author / folder / path.name)
for path in (files / "b174-gates-initial").iterdir():
    preserve(path, author / "initial-gates" / path.name)
for name in ("b174-local-proofs.json", "b174-word-reading-proof.json", "b174-reverse-kanji.json"):
    preserve(files / name, author / ("initial-" + name))
native = files / "b172-native-Words.kt"
assert hashlib.sha256(native.read_bytes()).hexdigest() == "bc809b348125c56d88ee454965ac316c76d2091e35cd25631d082569fb36c311"
lines = native.read_text("utf-8").splitlines()
text = "SOURCE stop-cran/kanji-cards-android@7b547e97af1ed611681a2ae58f92f34ddc352f8e\n"
text += "core/src/main/kotlin/io/github/stopcran/kanji/core/words/Words.kt\n"
text += "\n".join(f"{i + 1}: {lines[i]}".rstrip() for i in [*range(168, 210), *range(255, 269)]) + "\n"
(author / "native-word-options.txt").write_text(text, "utf-8", newline="\n")
record = {
    "initialSnapshot": "c3afa2adf7c44b6e73caa31276a04f6c40fd7db5",
    "recordedAt": datetime.now(timezone.utc).isoformat(),
    "recheckedPublicEntries": [
        {"form": "勇敢", "source": "Digital Daijisen via Weblio",
         "url": "https://www.weblio.jp/content/%E5%8B%87%E6%95%A2",
         "heading": "よう‐かん【▽勇敢／▽勇×悍】",
         "observation": "The actual separately headed entry gives reading ようかん, classical na-adjectival morphology and an equivalence to ゆうかん, illustrated by a citation to Okagami. The modern ゆうかん entry is separately present. The article now names this dictionary explicitly instead of saying dictionaries.",
         "quizClarification": "The supplemental proof checks whether historically attested strings can appear as wrong options. It does not add accepted app answers. The frozen target reading stays ゆうかん."},
        {"form": "旺", "source": "Kanjipedia", "url": "https://www.kanjipedia.jp/kanji/0000517200",
         "heading": "漢字一字 旺 / 意味, sense 2",
         "shortClause": "光を放って美しく輝く",
         "observation": "This clause explicitly supports shining beautifully. The initial author observation was supported; no learner-text change is needed."},
        {"form": "昆", "source": "Kanjipedia", "url": "https://www.kanjipedia.jp/kanji/0002423100",
         "heading": "漢字一字 昆 / 意味, sense 1",
         "shortClause": "むし。「昆虫」",
         "observation": "The entry explicitly illustrates the insect sense with 昆虫. The separately displayed formation section discusses 日 and 比 and does not invalidate this modern lexical sense. No crowd-based historical account is adopted from the reviewer's unsupported suggestion."},
        {"form": "敢えて", "source": "Digital Daijisen via Weblio",
         "url": "https://www.weblio.jp/content/%E6%95%A2%E3%81%88%E3%81%A6",
         "heading": "あえ‐て〔あへ‐〕【▽敢えて】, sense 2(a)",
         "observation": "Read the actual Daijisen section at simplified-text offset 19500, not the preceding long Practical Japanese Expressions Dictionary article. Sense 2(a) describes absence of particular need, with the surprise example now used in the article. The historical emphatic-negative sub-sense is separate.",
         "example": "敢えて驚くには当たらない",
         "teachingSenses": "Pinned JMdict 1212850 senses 1 and 2; historical sense 3 is acknowledged but not selected as a teaching target."},
        {"form": "排斥", "source": "Digital Daijisen via Weblio",
         "url": "https://www.weblio.jp/content/%E6%8E%92%E6%96%A5",
         "heading": "はい‐せき【排斥】",
         "observation": "The actual dictionary example uses foreign-made goods as the rejected object. The revised original sentence uses that attested object in a passive construction; its unspecified country/time are example context, not a claimed historical event.",
         "adjudication": "The initial proposal/committee example was not demonstrated ungrammatical. A focused search found no exact authoritative attestation, and it was replaced with better-grounded object choice. No universal ban on 提案 or passive から is claimed."},
    ],
    "wordQuizPairs": [["旺盛", "健康"], ["擁護", "警備"], ["敢えて", "必ずしも"], ["敢えて", "別に"], ["敢えて", "大して"]],
    "wordQuizDistinction": "First two pairs were reported reachable in All. The last three are author-added partial-pool safeguards for the newly explicit negative sense, whose labels are supported by complete pinned comparison families. They are not represented as All-pool findings.",
    "kanjiQuizCorrection": "擁's curated 雇 (employ/hire) conflicts with the ordinary 擁する sense 3 in JMdict 1545740. Replace it with 唯 (only/solely/merely), add direct 雇 exclusion, retain the visual comparison in explanatory prose and cite the source identity.",
    "sourceExtension": "Ten complete additional families, 97 total. Alternate 枚/ひら, 枚/びら and 一枚/ひとひら identities are retained but are not the bread-slice comparison reading.",
    "tenShoReading": "The original じっしょう was not proved wrong. An exact-source search did not obtain a direct reading citation; Weblio 十升 returned 404. The example now uses the sourced approximately-18-litre equivalence. The ten-sho relation remains explained in prose; no uncertain compound pronunciation is taught.",
    "optionalDecisions": {
        "implemented": ["Explicit source naming for historical 勇敢", "Adverb wording on 敢", "Glosses for 斗 outside-table kun forms",
                        "Partial-list wording for 斗 senses", "Accurate spider-example scope", "Explicit セイ-only curation on 盛",
                        "Per-card 一斗 and 一斤 citations"],
        "notExpanded": ["Additional 擁 embrace words", "Outside-inventory 擬える", "昆布 expansion", "Traditional-mass example on 斤",
                        "Full rare-reading table restructuring", "Additional 排斥 boycott/ostracism examples"],
        "reason": "No actionable scoped omission established. Character meaning is not restricted to frozen reading selections; dictionary loaf usage does not imply a fixed packaged mass."
    },
    "limits": [
        "These are the author's actual public-source rechecks; initial reviewers' denied fetches remain disclosed and are not relabeled fresh inspections.",
        "Only short cited source clauses/headings and English observations are published, not complete copyrighted entries.",
        "Bounded ports, source review and local archives are not native-speaker, Android or phone acceptance.",
        "Confirmation of the revised snapshot remains pending."
    ],
}
path = author / "supplemental-evidence.json"
assert not path.exists()
path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
print("Preserved source observations and bounded correction evidence; reviewer confirmation pending.")
