# Research tools

Small, reusable engineering utilities with synthetic examples. See
[Contributing](CONTRIBUTING.md) for the public-content boundary.

## Timing delta

Compare two sets of elapsed times in seconds. This is an offline summary for a
person to read. It does not decide whether a job passed or establish that two
workloads were comparable.

Use Python 3.10 or later. No installation or third-party packages are needed.

```sh
python3 -I -B -S timing_delta.py parse render < example.json
python3 -I -B -S test_timing_delta.py
```

The first command prints the single line in `expected.json`. For example,
`parse` took 0.040 seconds before and 0.046 after, an increase of 0.006.
The second checks the example and refusal behavior. The CLI and its tests need
only these files and Python. No credentials or network are required.

## Input and output

Supply trusted, non-sensitive aliases as arguments. Choose short generic names.
Only those names may appear in the output. Supply one UTF-8 JSON object on
standard input, at most 65,536 bytes. The only fields are `before` and `after`,
both non-empty maps from labels to seconds. Duplicate keys are invalid.

* A label is an alias matching `[a-z][a-z0-9_]{0,31}` and optionally one
  bracketed variant matching `[a-zA-Z0-9_-]{1,32}` inside the brackets.
  Use a distinct label for each observation within a map.
* Seconds are finite JSON numbers from 0 through 86,400 per observation.
  Values use Python floating-point rounding to three decimal places before
  summing and after each addition. Variants of an alias are summed together.
* Output is compact sorted JSON. Delta is after minus before in seconds.
  A missing observation and its delta are null. Check that both sides measure
  the same work before interpreting a change. Variant names are discarded.
* Invalid input exits 1 with a fixed diagnostic and no report. Input cannot
  specify paths, commands or destinations. Do not use sensitive labels or
  values. The caller controls the input stream and any redirection.

## License

MIT. See LICENSE for copyright and permission notices.
