# .galt/crew/ - the Physics Lead and its researchers

Crew cards for [galt](https://github.com/Vehicle-Safety-Inspections/galt) crews working on this repo. They are
repo-side configuration, like `calculations/`: not part of `content/`, not installed to consumers, no version bump.

- `leads/physics.md` - the Physics Lead: the one session Chazz talks to. It runs each ask through survey, question,
  calculate, reproduce, challenge and canon, and ends at a committed branch (it never pushes).
- `members/` - the researchers: `calculator` (overrides galt's; logs to `calculations/`), `validator`, `theorist`,
  `literature`, `scribe`. The team also hires galt's own `adversary`.
- `standards.md` - the research standard. It replaces galt's software standard here.

Start a crew from a session in this repo:

    galt crew start --lead physics "<goal>"

These cards need galt with ADR 0052 (galt#1105 plus the leads PR). Older galt will not read the lead card.
