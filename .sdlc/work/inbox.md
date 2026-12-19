# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-10-24-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding `main` locally, and only publish pushes. A team that
reviews through pull requests would want ship to push the branch and open a PR (its body carrying
`Closes #N`), close to wait for the merge on GitHub and then fast-forward from the remote, and the
PR's review to stand alongside ship's. An opt-in way of landing, not a default, and an exception
to "only publish pushes" made on purpose. It builds on the issue closing when its `Close` commit
reaches the remote. Raised 2026-10-24.
Theme: landing
Priority: low

## [2026-11-21-33] [idea] Autopilot levels 2–4: releases, retrospectives, direction

Beyond building (level 1): level 2 plans and cuts releases and files new seeds from what the
retrospective finds; level 3 runs the retrospectives themselves; level 4 proposes direction from
strategy, which only the person holds today. Hypothetical for now: context for how level 1's run
record, budget and summary should be built so later levels can reuse them.
After: 2026-11-21-32
Theme: factory
Priority: low
Raised 2026-11-21.

## [2026-12-19-31] [bug] A gate waiting for cores and a builder's own check wait on each other until both time out

A builder ran `factory.py check` inside a shell command. The command held one slot, counted as
about 5.8 cores, the measured fit every agent command now gets. A gate ahead in the queue,
admitted by fit and needing about 5.7 cores, waited for cores (5.8 + 5.7 > 10) and, while it
waited, kept a free turn from the steps behind it (370 D1). The check behind it needed that turn,
so it waited on the gate, and the gate waited on the command that was waiting on the check. Both
sat for 21 minutes on a near-idle machine (load 4 of 10, 73% of memory free), heading for
SLOT_WAIT, and every other agent command queued behind them waiting for cores, so every change
looked stalled. Stopping the gate freed it at once. A check inside an agent's session should
never wait behind a step that counts that session's own hold as busy: either the gate ahead
keeps no turn from a nested check (one whose session holds slots), or the cores a session's hold
declares don't count against a gate while that session is itself waiting on a check. The
measured 5.8 cores for any agent command, most of the machine, also makes this likely whenever
two changes build at once. To see it: one builder runs `factory.py check` while another change's
gate is queued ahead of it and the cores in use plus the gate's own exceed the machine's.

Severity: high
Paths: plugins/factory/scripts/factory.py, scripts/factory_records.py
Theme: factory

## [2026-12-19-32] [bug] A citation with an ANSI-C escape never matches the call that ran it

A behaviour reviewer ran a command holding `$'\u00a0'` and cited it as it typed it. The evidence
check refused it as never run, quoting the call back with the escape as the character itself:
the tool call's JSON had already decoded `\u00a0`, so the shell ran `$'<NBSP>'`, and the
comparison (each side's words joined on single spaces) also reads that NBSP as whitespace. The
two spell one shell word two ways, so the mend repeated it, and the round stopped at `reask` for
a reply whose verdict and evidence were right. The check should compare a `$'…'` word on both
sides by what the shell makes of it (`\uXXXX`, `\xHH`, `\t`, `\n` and the rest decoded), and keep
a non-breaking or other non-ASCII space inside quotes as itself rather than as a word break; a
citation of a command the session never ran still fails. To see it: have a reviewer run a
command containing `$'\u00a0'` and cite it verbatim.

Severity: med
Paths: plugins/factory/scripts/evidence.py
Issue: #474
Theme: factory
Origin: host

## [2026-12-19-33] [idea] Skip autopilot's snapshot after a parked agent step

Left undone by 468-park-under-outside-memory-pressure, carried forward when it landed: After an `agent` that parked, autopilot's `build`/`fix`/`rework` steps still run their `snapshot` (`AUTOPILOT_STEPS`), which writes `build/round-<N>.files` for a round nothing built yet. It is harmless, since the next real build snapshots over it, but it is a write a parked step needn't make; `autopilot.py` is left unchanged here, as the spec says (R17).
See .sdlc/work/468-park-under-outside-memory-pressure/notes.md in its commit.
Raised 2026-12-19.

## [2026-12-19-34] [nit] Check for a gate park before `_gate_step()` removes `runs/parked.md`

Left undone by 468-park-under-outside-memory-pressure, filed as a nit when it landed: A gate attempt that isn't busy removes `runs/parked.md` whatever its step (`_gate_step()`), so it would also remove an agent park. They can't both be live, since an agent park stands only in front of a step that starts a session, but the gate could check `PARKED: gate` first.
See .sdlc/work/468-park-under-outside-memory-pressure/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 468-park-under-outside-memory-pressure

## [2026-12-19-35] [idea] Keep an agent park's ATTEMPTS when reviewers start together

Left undone by 468-park-under-outside-memory-pressure, carried forward when it landed: Reviewers start together: one that reads no outside pressure removes the agent park a sibling just wrote (`drop_agent_park()`). The next `verdicts` names `review` with that role missing, and its `agent` reads memory again, so nothing is lost, but the park's `ATTEMPTS` restarts at 1.
See .sdlc/work/468-park-under-outside-memory-pressure/notes.md in its commit.
Raised 2026-12-19.

## [2026-12-19-36] [idea] Remove the gate-jobs shim before the next release

`/sdlc:release` refuses every version from 1.16.0 on while the deprecated `gate_jobs` key of `.sdlc/factory.toml` is still read: `.sdlc/deprecations.toml` says the gate-jobs shim is removed in 1.16.0, and the next release (1.15.0 to 2.0.0, with 428's major) is past it. Remove its readers (`_gate_jobs()` and `_machine()` in `plugins/factory/scripts/factory.py`, `_machine_at()` in `scripts/sdlc.py`), its `DEPRECATED_KEYS` entry and core's pinned `FACTORY_KEYS` copy as their comments say, its test `tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read`, the docs that still name it, and its `.sdlc/deprecations.toml` entry, and settle what a host that still sets the key is told once it is no longer read.
Theme: factory
Raised 2026-12-19.

## [2026-12-20-1] [idea] An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen

`needs_of()` (`scripts/sdlc.py`) turns each open `- FINDING:` line into `read finding D<n>` (378 R9), so a change moves to Needs you on the board and in `status` while an agent's note waits to be read, though a finding stops nothing and asks nothing (476's D3, a builder saying why half its intent's Approach needed no code). A finding is information, never a decision: leave it out of `needs_of()`, so a change whose only open ledger lines are findings stays where its work puts it, and at `stage: test` with nothing else open reads as Ready and lands with no `/sdlc-factory:decide` first. The landing's question lists every unread finding, by id, who raised it and its words, as it lists the approver's `- SHOWN:` notes, and its yes records each as seen, in the ledger and on the change's commit, so landing it is acknowledging it. The approver never escalates on an unread finding alone, and `/sdlc-factory:decide` still offers one to a person who wants to answer it first.
Theme: factory
Raised 2026-12-20.
