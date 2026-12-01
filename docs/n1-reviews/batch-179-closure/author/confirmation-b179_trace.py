"""Verify B179 identities, serial tools and exact full or paginated returns."""
from pathlib import Path


def matching_span(content, returned, requested):
    if not isinstance(requested, list) or len(requested) != 2:
        return None
    lines = content.replace("\r\n", "\n").splitlines()
    start, end = requested
    if not all(isinstance(value, int) for value in requested) or start < 1:
        return None
    end = len(lines) if end == -1 else min(end, len(lines))
    if end < start:
        return None
    expected = "\n".join(lines[start - 1:end]).strip()
    if expected != returned.replace("\r\n", "\n").strip():
        return None
    return [start, end]


def covers_all(spans, count):
    return {line for start, end in spans for line in range(start, end + 1)} == set(range(1, count + 1))


files = Path(__file__).parent
adapter = (files / "b177_trace.py").read_text("utf-8").rsplit("exec(compile(", 1)[0]
adapter = adapter.replace("B177", "B179").replace("b177", "b179")
exec(compile(adapter, str(files / "b179-trace-adapter.py"), "exec"))
old = '    active, max_active, starts, reads = set(), 0, {}, []'
assert source.count(old) == 1
source = source.replace(old, old + '\n    verified_ranges = {}')
old = '                    item["completeReturnedTextMatches"] = expected == text.replace("\\r\\n", "\\n").strip()'
assert source.count(old) == 1
source = source.replace(old, old + '''
                    span = matching_span(path.read_text("utf-8"), text, args.get("view_range"))
                    if data["success"] and span:
                        item["exactReturnedLineRange"] = span
                        verified_ranges.setdefault(item["path"], []).append(span)''')
old = '    full = sorted({row["path"] for row in reads if row.get("completeReturnedTextMatches")})'
assert source.count(old) == 1
source = source.replace(old, '''
    full_set = {row["path"] for row in reads if row.get("completeReturnedTextMatches")}
    joined = {name: spans for name, spans in verified_ranges.items()
              if name not in full_set and covers_all(
                  spans, len((PACKET / name).read_text("utf-8").splitlines()))}
    full = sorted(full_set | joined.keys())''')
old = '           "reads": reads,'
assert source.count(old) == 1
source = source.replace(old, '           "completeByJoinedRanges": joined,\n' + old)
exec(compile(source, str(files / "b179-trace-effective.py"), "exec"))
