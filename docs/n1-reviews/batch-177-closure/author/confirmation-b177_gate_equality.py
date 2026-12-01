"""Compare B177 diagnostics without mistaking notes or print order for quiz changes."""
import hashlib
import json
from pathlib import Path

files = Path(__file__).parent
names = ("quiz_safety", "reading_exposure", "reading_options", "meta_scan",
         "word_quiz", "grammar", "lint")


def compare_initial():
    rows = []
    for name in names:
        old = (files / "b177-gates-corrected" / (name + ".txt")).read_bytes()
        new = (files / "b177-gates-review-fixes" / (name + ".txt")).read_bytes()
        before = old.decode("utf-8").replace("\r\n", "\n")
        after = new.decode("utf-8").replace("\r\n", "\n")
        kind = "byte-identical"
        detail = "No output change."
        if name == "quiz_safety":
            line = "WARN  没 (sink; disappear; die): exclusion 沈 is not mentioned in Notes\n"
            assert after.count(line) == 1 and line not in before
            after = after.replace(line, "").replace("0 error(s), 31 warning(s)", "0 error(s), 30 warning(s)")
            kind = "quiz-results-identical; one note-location warning added"
            detail = "沈む moved from Notes into the reading table; the exclusion and teaching comparison remain. No choice or reachability result changed."
        elif name == "meta_scan":
            line = "   没.md:23: 没す 2410480 not listed part of 没する\n"
            assert after.count(line) == 1 and line not in before
            after = after.replace(line, "").replace(
                "-- whole-run gaps: 44; part-of-run matches not listed: 31",
                "-- whole-run gaps: 44; part-of-run matches not listed: 30")
            kind = "whole-word results identical; one substring observation added"
            detail = "The added 没する is sourced by 2013080; its 没す substring is not a second lexical example. The archaic 2410480 family was already inspected."
        elif name == "lint":
            before, after = sorted(before.splitlines()), sorted(after.splitlines())
            kind = "identical diagnostic multiset"
            detail = "Only line order changed; four inherited errors and 57 warnings remain (55 inherited plus two qualified spelling-reuse warnings)."
        else:
            assert old == new, name
        assert before == after, name
        rows.append({"output": name, "initialSha256": hashlib.sha256(old).hexdigest(),
                     "correctedSha256": hashlib.sha256(new).hexdigest(),
                     "comparison": kind, "detail": detail})
    return rows


if __name__ == "__main__":
    print(json.dumps(compare_initial(), ensure_ascii=False, indent=2))
