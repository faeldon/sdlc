VERDICT: PASS

## Notes

The end-to-end path does what the spec says.

**Older retrospective.** I ran the change's script on a scratch clone of this repo, against the 2026-12-11 retrospective:
- `follow_through.intents` is `None`.
- `missing` holds one line: "the retrospective of 2026-12-11 didn't record its intent titles".
- The report's sentence ends "intents unread".

In that clone I removed `[retro]`, so no host command or test suite ran, and set `archive.target` to `none`.

**Round trip on a scratch host.**
- `retro-commit` recorded `I1`–`I7` under `## Proposed intents`, and `status --json` listed them under `direction.intents`.
- A change naming `I1` on `proposed:`, shipped and closed, scored `done`.
- A change naming `I2`, dropped and closed, scored `dropped`.
- A line struck Done scored `done`, a line struck Dropped scored `dropped`, a removed line scored `vanished` and an untouched line scored `carried`.
- A change whose title matched `I7` but had no `proposed:` line left it `carried`, with `same_title`.
- The report gave `intents 4 of 7`.
- `retro-commit` refused the edited doc for dropping the open `I5` and `I6`. It also refused because that day's retrospective and report already existed.
- `seeds unread` there is because my scratch host has no register.

**Drift.** `drift` in the change's worktree reports nothing under `breaking`, `refresh` or `report`.

**Gate.** `build/round-1.gate.md` records a pass with `Scope: round`. The whole suite is left to the landing's gate.

**checks.md.** The change has none, so there is nothing to predict.

**Spec wording.** The spec's Verification names `retro --json`. `scripts/sdlc.py` declares only `--metrics`, `--report` and `--insights` for `retro`, which prints JSON by default, so I ran it without the flag.

**Not run.** I didn't run the `/sdlc:retro` or `/sdlc:intent I<n>` skills, which need a model session and a person's yes. The spec leaves that to the person, along with `run-cases`.

D1 and D2 are already in `decisions.md` as defaults, so I haven't raised them again.

## Evidence

$ bash <tmp>/tmp.DjQC33iXso/old.sh

$ bash <tmp>/tmp.DjQC33iXso/run.sh

$ uv run --quiet --script scripts/sdlc.py drift
