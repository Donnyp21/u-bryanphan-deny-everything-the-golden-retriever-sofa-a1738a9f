# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun](https://img.shields.io/badge/make.fun-entry-blue)](https://make.fun/c/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
![license](https://img.shields.io/badge/license-MIT-green)
![python](https://img.shields.io/badge/python-3.13-blue)

An editorial cartoon of a golden retriever sitting proudly in the
middle of an exploded sofa cushion, white fluff everywhere — including
on its head and nose — calmly insisting: "It was like that when I got
here." The intact cushion beside it is the only witness.

`main.py` validates the bundled picture (PNG, at most 1024x1024, at
most 1 MiB, whole file with IEND) and writes it to `/output/entry.png`
(or `$MAKEFUN_OUTPUT/entry.png` for local runs).

Run locally:

```sh
MAKEFUN_OUTPUT=/tmp/deny-test python3 -P -s main.py
```
