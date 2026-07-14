---
topic: <kebab-case-slug, matches the folder name>
title: "<the question as a title>"
question: "<the one question this topic answers>"
date: <YYYY-MM-DD — when the work was run>
logged: <YYYY-MM-DD — when this record was written>
session: <branch or session identifier>
authors: [CKR (direction), <who implemented>]
status: <complete | ongoing | superseded by <topic>>
version-context: "<corpus version when run> → <version it fed, if any>"
scripts: [<file.py>, ...]
runs: [run-YYYY-MM-DD.txt, ...]
requires: [python3, numpy, scipy]
ground-truth: [<the known answers the solver was validated against>]
verdict: "<one-sentence answer to the question>"
canon: [<files/§ this fed or drew from — both directions>]
register: <rigorous (numerical validation) | exploratory | ...>
---

# <Title>

## Question

What exactly was being asked, and why it came up.

## Method

The setup in a paragraph: model, basis, units, what the script builds
and diagonalizes/evolves. Enough that a reader can judge the approach
without opening the code.

## Ground truth & validation

What known answer the solver reproduced first, and to what precision.
**No novel number is quoted until this section passes.**

## Key results

The load-bearing numbers, in a small table. The full output lives in
the run capture.

## Interpretation

What the numbers mean — and, separately marked, what they do *not*
show. Keep the honest-caveat line explicit.

## Canon disposition

What (if anything) changed in `content/` because of this: rows,
sections, sources, version. Link both ways.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/<topic>/<script>.py
```
