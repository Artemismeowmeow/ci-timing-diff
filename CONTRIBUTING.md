# Contributing

Keep each pull request small and use a topic branch. Install the optional
[pre-commit](https://pre-commit.com/) tool, then run:

```sh
pre-commit install
pre-commit run --all-files
python3 -I -B -S test_timing_delta.py
```

First verify that a maintained tool does not already solve the problem. New tools
must run from a clean checkout with public or synthetic fixtures. Explain when
they help and how to remove them. Keep dependencies optional when possible.

Do not import another repository's history, CI receipts or data. Public code
must be independently useful, licensed for redistribution, and free of private
identifiers, infrastructure details and research or model logic. Use synthetic
examples. Review the whole staged diff before pushing: a public branch is public
even when its PR is a draft.
