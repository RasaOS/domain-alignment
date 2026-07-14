---
name: calc
description: Log math/calculation/script work into the calculations/ lab notebook — one topic folder per question with a stamped metadata record, the exact script, and the captured run. Invoke whenever a session runs or writes any calculation, numerical test, validation, simulation, or math script for this domain; when asked to "log/track this calculation"; or by "/calc". Also handles backfilling a calculation that was run without being logged.
---

# /calc — log calculations into the lab notebook

Every calculation this domain runs must land in `calculations/` as a
**topic**: record + script + captured run. This skill is the
enforcement layer for the contract in `calculations/README.md` — read
that ledger first; it is the authority if the two ever disagree.

```
calculations/<topic-slug>/
  README.md            <- stamped record (copy calculations/TEMPLATE.md)
  <script>.py          <- the exact code that produced the numbers
  run-YYYY-MM-DD.txt   <- env-stamped captured output
```

## Behavior contract

- **One topic = one question.** Slug the folder from the *question*
  (`projected-schrodinger`), not the method. A follow-up question is a
  new topic that cross-links, not a pile-on.
- **No orphan numbers.** If a numerical claim is about to be quoted in
  conversation, canon, or a commit message, its script and run capture
  must exist here first. Scratchpad scripts get promoted into the topic
  folder — never referenced in place.
- **Validate before interpreting.** The record's Ground-truth field is
  mandatory: the solver must reproduce a known answer (closed form,
  scipy special function, a theorem) before novel numbers are quoted.
  A record with no ground truth is marked `exploratory` in `register`.
- **Stamp everything.** Fill every TEMPLATE.md metadata field — date,
  logged, session, version-context, scripts, runs, requires,
  ground-truth, verdict, canon, register. An unfilled field is a hole
  in provenance.
- **Honest caveats live in the record.** The Interpretation section
  separates what the numbers show from what they do not (validation ≠
  confirmation of physics — cf. both founding topics).

## Process

1. **Create the topic:** `calculations/<slug>/`; copy
   `calculations/TEMPLATE.md` → `<slug>/README.md`.
2. **Commit the exact script(s)** beside it — runnable as-is, no
   scratchpad or absolute paths, deps consistent with
   `calculations/requirements.txt` (extend it if needed).
3. **Capture the run** with the env stamp header, then the full output:

   ```
   # calculations run capture — topic: <slug>
   # date: YYYY-MM-DD | corpus: v<VERSION> | session branch: <branch>
   # python X.Y.Z | numpy A.B.C | scipy D.E.F
   # cmd: python3 <script>.py
   ```

   Save as `run-YYYY-MM-DD.txt`. Re-runs on later dates are new
   captures, added to the record's `runs:` list — never overwritten.
4. **Fill the record** — all frontmatter fields, all body sections
   (Question / Method / Ground truth / Key results / Interpretation /
   Canon disposition / Reproduce).
5. **Add the ledger index row** in `calculations/README.md` (newest
   first): topic, date, status, question, verdict.
6. **Canon coupling:** if the result touches `content/` (a new
   equation, a re-statused row, a ruling), follow the ingestion
   protocol in `CLAUDE.md` — EQUATIONS.md row, source record if it is a
   ruling, CHANGELOG, version bump — and link record ↔ canon **both
   ways**. A calculation alone does not bump the version.
7. **Commit** the topic folder with the work it belongs to.

## What NOT to do

- **Don't leave scripts in the scratchpad** once their numbers are
  quoted anywhere durable — promote them the same turn.
- **Don't quote a number the run capture doesn't contain.**
- **Don't edit a past run capture.** New run, new file, new `runs:`
  entry; supersede a wrong record by `status: superseded by <topic>`,
  never by deletion.
- **Don't skip ground truth silently** — mark `exploratory` instead.
- **Don't put calculations in `content/`** — the lab is repo-side, like
  `reference/`; canon only receives the *conclusions*, via the
  ingestion protocol.

## Done when

The topic folder holds record + script(s) + capture with every metadata
field filled; the ledger row exists; any canon the result touched links
back to the topic; and a fresh clone could re-run the script and get
the recorded numbers.
