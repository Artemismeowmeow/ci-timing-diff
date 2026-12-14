"""Offline checks with synthetic inputs and an isolated Python interpreter."""

import json
from pathlib import Path
import subprocess
import sys
import unittest

HERE = Path(__file__).resolve().parent


def invoke(payload, *names):
    return subprocess.run(
        [sys.executable, "-I", "-B", "-S", str(HERE / "timing_delta.py"), *names],
        input=payload, capture_output=True, check=False,
    )


class TimingTests(unittest.TestCase):
    def test_example_is_exact_and_order_independent(self):
        data = (HERE / "example.json").read_bytes()
        expected = (HERE / "expected.json").read_bytes().splitlines()
        for raw in (data, json.dumps(json.loads(data), sort_keys=True).encode()):
            result = invoke(raw, "parse", "render")
            self.assertEqual((result.returncode, result.stderr), (0, b""))
            self.assertEqual(result.stdout.splitlines(), expected)

    def test_absence_is_not_zero(self):
        result = invoke(b'{"before":{"one":0},"after":{"two":1}}', "one", "two")
        self.assertEqual(json.loads(result.stdout), {
            "one": {"before": 0, "after": None, "delta": None},
            "two": {"before": None, "after": 1, "delta": None},
        })

    def test_reject_without_reflecting_input(self):
        valid = b'{"before":{"one":1},"after":{"one":2}}'
        cases = [
            valid.replace(b'"before"', b'"extra":1,"before"'),
            valid.replace(b'"one":1', b'"one":0,"one":1'),
            valid.replace(b'"one"', b'"other"'),
            valid.replace(b'"one"', b'"one[../bad]"'),
            valid.replace(b'"one"', b'"one\\n"'),
            valid + b" " * 65536, b"[" * 2000, b"\xff", b"{}", b"[]",
        ]
        for value in (b'""', b"true", b"null", b"-1", b"86401", b"NaN",
                      b"1e999", b"Infinity", b"{}", b"[]", b"9" * 5000):
            cases.append(valid.replace(b":1", b":" + value))
        for raw, args in [(c, ("one",)) for c in cases] + [(valid, ()), (valid, ("../one",))]:
            result = invoke(raw, *args)
            self.assertEqual((result.returncode, result.stdout, result.stderr.splitlines()),
                             (1, b"", [b"invalid timing input"]))


if __name__ == "__main__":
    unittest.main()
