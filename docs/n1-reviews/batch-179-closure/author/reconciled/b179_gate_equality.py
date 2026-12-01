"""Verify the exact B179 review delta, without accepting unrelated diagnostics."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent


def compare_initial():
    rows = []
    for name in ("quiz_safety", "reading_exposure", "reading_options", "lint", "meta_scan", "word_quiz"):
        old = (files / "b179-gates-corrected" / (name + ".txt")).read_bytes()
        new = (files / "b179-gates-reconciled" / (name + ".txt")).read_bytes()
        expected = old.decode("utf-8").replace("\r\n", "\n")
        changes = []
        if name == "meta_scan":
            changes = [
                ("添.md:45: 添う 1440810 not listed\n", ""),
                ("-- whole-run gaps: 58; part-of-run matches not listed: 38",
                 "-- whole-run gaps: 57; part-of-run matches not listed: 37"),
                ("   添.md:23: 添う 1440810 not listed part of 寄り添う\n", ""),
            ]
        elif name == "word_quiz":
            assert '"life; lifetime"' in expected
            expected = expected.replace('"life; lifetime"', '"a person\'s whole lifetime"')
            changes = [
                ('quiz_exclusions (6): 一生 "a lifetime; all one\'s life"; 人生 "one\'s life; lifetime"; 命 "life"; 生命 "life; living existence"; 寿命 "lifespan; service life"; 生 "life; raw"',
                 'quiz_exclusions (7): 一生 "a lifetime; all one\'s life"; 人生 "one\'s life; lifetime"; 命 "life"; 生命 "life; living existence"; 寿命 "lifespan; service life"; 生 "life; raw"; 人命 "human life"'),
                ('quiz_exclusions (3): 相談 "consultation; asking for advice"; 関係 "relationship; connection"; 交流 "exchange; interaction; AC"',
                 'quiz_exclusions (5): 相談 "consultation; asking for advice"; 関係 "relationship; connection"; 交流 "exchange; interaction; AC"; 関連 "connection; relevance"; 議論 "discussion; argument"'),
                ("scored slots needed: 3; last-slot score 7; 1 candidates above it, 35 tie at it",
                 "scored slots needed: 3; last-slot score 7; 1 candidates above it, 34 tie at it"),
                ("scored slots needed: 3; last-slot score 7; 0 candidates above it, 327 tie at it",
                 "scored slots needed: 3; last-slot score 7; 0 candidates above it, 326 tie at it"),
                ('  7  人命 (じんめい) "human life"  shared tags=[kango, noun, life]\n', ""),
                ('  7  関連 (かんれん) "connection; relevance"  shared tags=[kango, noun, suru-verb]\n', ""),
                ("### meaning quizzes: 1608 (target, drawable listed word) pairs",
                 "### meaning quizzes: 1606 (target, drawable listed word) pairs"),
                ('  生涯 (しょうがい) "a person\'s whole lifetime"  shown for  人命 (じんめい) "human life"  [score 7, tie of 7]\n', ""),
                ('  交渉 (こうしょう) "negotiation; dealings"  shown for  議論 (ぎろん) "discussion; argument"  [score 5, tie of 3]\n', ""),
            ]
        else:
            assert old == new, name
        for before, after in changes:
            start, end = 0, len(expected)
            if name == "word_quiz" and before.startswith("  7  関連 "):
                start = expected.index('## 交渉 (こうしょう) "negotiation; dealings"')
                end = expected.index("\n## ", start + 1)
            section = expected[start:end]
            assert section.count(before) == 1, (name, before)
            expected = expected[:start] + section.replace(before, after) + expected[end:]
        assert expected == new.decode("utf-8").replace("\r\n", "\n"), name
        rows.append({
            "output": name, "initialSha256": hashlib.sha256(old).hexdigest(),
            "correctedSha256": hashlib.sha256(new).hexdigest(),
            "comparison": {
                "meta_scan": "Only the newly cited 添う ID removes two metadata warnings.",
                "word_quiz": "Only three direct pairs and the 生涯 title change.",
            }.get(name, "byte-identical"),
        })
    return rows


if __name__ == "__main__":
    print(json.dumps(compare_initial(), ensure_ascii=False, indent=2))
