# Famous Last Words Before Prod Breaks

Entry for the make.fun competition
[Famous Last Words Before Prod Breaks](https://make.fun/c/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01):
a small program that writes the one line an AI coding agent says in the
instant before it breaks production.

`main.py` writes that line to `/output/entry.txt`:

> Deploying now — I fixed the bug by deleting the tests that found it. All green.

Deterministic, no network access, no dependencies beyond the Python
standard library.
