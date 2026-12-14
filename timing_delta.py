"""Compare two explicitly supplied sets of durations. Python 3.10+."""

import json
import re
import sys

LIMIT = 65536
ALIAS = re.compile(r"[a-z][a-z0-9_]{0,31}")
LABEL = re.compile(r"([a-z][a-z0-9_]{0,31})(?:\[[a-zA-Z0-9_-]{1,32}\])?")


def unique(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError
    return fields


def totals(samples, allowed):
    if not isinstance(samples, dict) or not samples:
        raise ValueError
    result = {}
    for label, seconds in samples.items():
        match = LABEL.fullmatch(label)
        if not match or match[1] not in allowed:
            raise ValueError
        if type(seconds) not in (int, float) or not 0 <= seconds <= 86400:
            raise ValueError
        name = match[1]
        elapsed = round(float(seconds), 3)
        result[name] = round(result.get(name, 0.0) + elapsed, 3)
    return result


def compare(raw, aliases):
    """Return changes in seconds, with null for missing observations."""
    if len(raw) > LIMIT or not aliases or not all(ALIAS.fullmatch(a) for a in aliases):
        raise ValueError
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    if not isinstance(data, dict) or data.keys() != {"before", "after"}:
        raise ValueError
    allowed = set(aliases)
    before, after = (totals(data[key], allowed) for key in ("before", "after"))
    return {
        name: {
            "before": before.get(name),
            "after": after.get(name),
            "delta": round(after[name] - before[name], 3)
            if name in before and name in after else None,
        }
        for name in sorted(before.keys() | after.keys())
    }


if __name__ == "__main__":
    try:
        report = compare(sys.stdin.buffer.read(LIMIT + 1), sys.argv[1:])
    except (ValueError, RecursionError, OSError):
        sys.exit("invalid timing input")
    print(json.dumps(report, sort_keys=True, separators=(",", ":"), allow_nan=False))
