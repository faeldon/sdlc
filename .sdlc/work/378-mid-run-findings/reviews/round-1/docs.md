VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:915: the board paragraph lists what puts a card in **Needs you** (a stop or blocking decision at `build`, an ESCALATE with something uncleared, a landing that stopped, a spec waiting on approval), and open findings aren't in it. `needs_of()` now adds `read finding D<n>` at `build`, stopped or not, and at `test`, READY included. So a READY change with an open finding sits in Needs you, although line 908 puts a READY change under **Ready**. Edit: add to the list "an open finding at `build` or `test` (`read finding D<n>`), a READY change's included, which is then in Needs you rather than Ready until the person ticks it".

## Notes

- NIT: docs/REFERENCE.md:894: the `/sdlc-factory:decide NNN` step is said to show "while it holds a decision, a default or a look". It now shows for a finding alone too; line 898 says so, but this condition should include it. {docs S low}
- NIT: docs/REFERENCE.md:2087: it says the arbiter may write a `- FINDING:` line. `verified.md` is read, but `arbiter.md` never tells the arbiter to write one, and `plugins/factory/README.md:703` lists `verified.md` without saying who. Drop "or the arbiter", or say that only its reply would be read. {docs S low}
- NIT: plugins/factory/README.md:131: the `/sdlc-factory:decide` bullet lists decisions, defaults and looks as what it asks, and leaves out open findings. The finding section below does say it. {docs S low}

**Outside my pass, for the code review or the builder:** from reading `scripts/board.py:990-1000`, a change at `test` whose only need is `read finding D<n>` gets a broken next step. `decide_step()` now returns the decide command for it, but the board builds "for …" only from `decide`, `acknowledge` and `confirm` needs. The line would read `/sdlc-factory:decide NNN for , then /sdlc:ship, …`. I didn't run it. A board test with a READY change and one open finding would settle it.

**Done well:**
- The README and REFERENCE describe `tell`, findings and `amend` in agreement with the code: the person's-write chain, the refusals, the order of `amend` after `move` and before `upgrade`, and autopilot's two holds.
- The redundant version clause is gone from both REFERENCE and the README.
- `AGENTS.md` records `amend` as the second fixed edit of an approved spec.

**Read:**
- The change folder's `intent.md`, `spec.md`, `plan.md`, `decisions.md` and `notes.md`.
- The diff of the docs, scripts, build and decide skills, `builder.md`, `reviewer-docs.md`, the prompts and the recorded prompt.
- The relevant parts of `docs/REFERENCE.md`, `plugins/factory/README.md`, `AGENTS.md`, `factory.py` and `board.py`.
- `README.md` and `docs/CONTRIBUTING.md` by grep only; I found nothing there that this change makes false.
- Commands were `git status`, `git diff`, `grep` and `sed -n`. I ran no tests or gate.
