"""Bind short source clauses to successful author fetches, without page dumps."""
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote

files = Path(__file__).parent
characters = json.loads((files / "b184-evidence" / "kanjipedia-readings.json").read_bytes())
urls = {row["url"] for row in characters.values()} | {
    "https://www.kanjipedia.jp/kotoba/0005844000",
    "https://www.kanjipedia.jp/kotoba/0003384800",
    "https://www.kanjipedia.jp/kotoba/0004148500",
    "https://kotobank.jp/word/%E7%A5%A5-508856",
    "https://kotobank.jp/word/%E7%A6%85-87959",
    "https://kotobank.jp/word/%E7%A7%B0-530339",
    "https://kotobank.jp/word/%E8%AA%B2%E7%A8%8E-462892",
    "https://kotobank.jp/word/%E5%BA%A7%E7%A4%81-510643",
}
canonical = {unquote(url): url for url in urls}
starts, responses = {}, {}
for line in (files.parent / "events.jsonl").open(encoding="utf-8-sig"):
    event = json.loads(line)
    data = event.get("data", {})
    if event.get("type") == "tool.execution_start" and data.get("toolName") == "web_fetch":
        url = unquote(data.get("arguments", {}).get("url", ""))
        if url in canonical:
            starts[data["toolCallId"]] = (canonical[url], event["timestamp"])
    elif event.get("type") == "tool.execution_complete" and data.get("toolCallId") in starts:
        if not data.get("success"):
            continue
        url, timestamp = starts[data["toolCallId"]]
        text = data["result"]["content"]
        plain = re.sub(r"!?\[([^\]]*)\]\([^)]+\)", r"\1", text)
        plain = plain.replace("\\[", "[").replace("\\]", "]")
        responses.setdefault(url, []).append((timestamp, text, plain))
assert set(responses) == urls
records = []


def receipt(url, heading, clauses, section=None):
    for timestamp, raw, plain in reversed(responses[url]):
        if section:
            at = plain.find(section)
            if at < 0:
                continue
            end = plain.find("\n## ", at + len(section))
            scope = plain[at:end if end >= 0 else None]
        else:
            scope = plain
        if all(clause in scope for clause in clauses):
            records.append({
                "url": url, "heading": heading, "shortQuotes": clauses,
                "authorFetchTimestamp": timestamp,
                "toolResultSha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
                "provenance": "Verified against a successful author fetch. Markdown links/images are reduced to their visible labels and escaped brackets unescaped for these short quotations. Not fresh reviewer retrieval.",
            })
            return scope
    raise AssertionError((url, heading, clauses))


for ch, row in characters.items():
    url = row["url"]
    _, _, plain = responses[url][-1]
    reading = re.search(r"\*\s+音[\s\S]*?(?=\*\s+####\s+意味)", plain)
    assert reading, (ch, url)
    quote = reading.group().split("*   *   旧字", 1)[0].strip()
    assert len(quote) < 220
    assert all(value in quote for value in row["readings"] + row["additionalOutsideTable"])
    receipt(url, f"Kanjipedia character {ch}, reading header", [quote])
receipt(characters["租"]["url"], "Kanjipedia 租, renting sense",
        ["金銭をはらって借りる", "みつぎ。ねんぐ。税。"])
receipt("https://www.kanjipedia.jp/kotoba/0005844000", "Kanjipedia 碑, lexical heading",
        ["いしぶみ"])
receipt("https://www.kanjipedia.jp/kotoba/0003384800", "Kanjipedia 祥い, lexical heading",
        ["△祥い\n\nさいわい"])
receipt("https://www.kanjipedia.jp/kotoba/0004148500", "Kanjipedia 禅る, lexical heading",
        ["ゆず－る"])
receipt("https://kotobank.jp/word/%E7%A5%A5-508856", "Jitsu 祥, historical glosses",
        ["詳と通じ、つまびらか", "ヨシ・ツバビラカニ"], "## 普及版 字通")
receipt("https://kotobank.jp/word/%E7%A6%85-87959", "Jitsu 禅, historical gloss",
        ["静慮の意。しずか。"], "## 普及版 字通")
url = "https://kotobank.jp/word/%E7%A7%B0-530339"
plain = responses[url][-1][2]
section = plain[plain.index("## 普及版 字通"):]
glosses = re.search(r"\[字訓\]\s*([^\n]+)", section).group(1).strip()
assert len(glosses) < 100
receipt(url, "Jitsu 称, character gloss list and scales sense",
        [glosses, "はかり、つりあう。", "ほどあい、かなう、そろう、たる。"],
        "## 普及版 字通")
receipt("https://kotobank.jp/word/%E8%AA%B2%E7%A8%8E-462892",
        "Seisenban Nihon Kokugo Daijiten 課税, imposed-tax noun sense",
        ["また、割り当てた租税"], "## 精選版 日本国語大辞典")
receipt("https://kotobank.jp/word/%E7%A6%85-87959",
        "Digital Daijisen 禅, lexical noun heading, distinct from the character entry",
        ["### ぜん【禅】"], "## デジタル大辞泉")
receipt("https://kotobank.jp/word/%E7%A6%85-87959",
        "Seisenban Nihon Kokugo Daijiten 禅, noun including historical succession",
        ["### ぜん【禅】", "天子が位をゆずること。譲位。禅譲。"],
        "## 精選版 日本国語大辞典")
receipt("https://kotobank.jp/word/%E5%BA%A7%E7%A4%81-510643",
        "Seisenban Nihon Kokugo Daijiten 座礁, broader grounding definition",
        ["船舶が暗礁や浅瀬にのりあげること。"], "## 精選版 日本国語大辞典")
record = {
    "sourceClauses": records,
    "attestation": {
        "url": "https://home.hiroshima-u.ac.jp/nharano/Ishibumiwo.pdf",
        "sha256": "fbaca161a51b6048512d0923415e59fccf910ac28a65a8dc912a87ad9dd6dd31",
        "bytes": 293105, "pages": 5, "inspectedPage": 1,
        "shortQuote": "碑（いしぶみ）を読む",
        "method": "Author downloaded the actual PDF and inspected a bounded page-1 excerpt with the existing local PyMuPDF extractor.",
        "claim": "A university-hosted essay explicitly gives this as a lecture title about reading inscribed stones. It attests this reading and construction, not relative frequency or every invented sentence.",
    },
    "boundaries": [
        "The reviewed Daijisen and Seisenban lexical noun entries read 禅 as ぜん; the latter also gives historical succession under that reading. Character セン alone does not establish a lexical alternative. This bounded evidence is not a universal proof of nonexistence.",
        "Kanjipedia outside-table notation is not by itself a rarity or literary-register label.",
        "Seisenban includes shallow water for 座礁. The same page's MyPedia distinguishes a narrower rock-grounding term from 座洲 for sand; the learner statement is therefore qualified as broader dictionary usage.",
        "The three reviewers could not fetch public pages in their initial runs. None of these author fetches is attributed to independent reviewer retrieval.",
    ],
}
target = files / "b184-review-evidence" / "source-clauses.json"
if target.exists():
    previous = json.loads(target.read_bytes())
    for row in previous["sourceClauses"]:
        row["shortQuotes"] = [q.split("*   *   旧字", 1)[0].strip()
                              for q in row["shortQuotes"]]
    assert previous == record, "Unexpected change beyond trimming irrelevant old-form details"
target.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                  "utf-8", newline="\n")
print(json.dumps(record, ensure_ascii=False, indent=2))
