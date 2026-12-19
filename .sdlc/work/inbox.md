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

## [2026-12-19-24] [idea] An approver's ESCALATE carries only choices: information moves to the landing's yes, and each actionable look shows its risk and offers what to do

Across the last 80 factory changes the approver escalated 14, 5 of them for looks alone, and every one of the 16 looks was answered `seen` and changed nothing, yet they were not alike: six only informed (a question's wording, a reading's source, a test that leans on the session), three were open findings (security Mediums, a code review's Important) that `seen` filed nowhere, so one is still a loose follow-up, three were departures from the spec that the person accepted without being offered "accept as built", two were person-only checks and two were "reconsider the approach". The person types `seen` for each in `/sdlc-factory:decide`, and nothing on a look says how risky it is or what they could do about it. An ESCALATE should mean a choice to make, never something to read: a look that only informs is no reason to escalate, and the approver lists it under the READY's things shown at landing, which the landing's question shows and its yes counts as seen, as defaults carried to the landing are confirmed today; a look that needs action says what breaks if it is wrong and how bad (the finding's severity), and offers choices instead of `seen`: accept as built, file it as a bug or seed so it can't be lost, or send it back with a fix; a person-only check is a person's step, and reconsidering the approach is a restart's choice, neither a look. What stays escalated is unchanged: an open Critical or High finding, a destructive operation, a secret, or a published interface the person hasn't approved, each now with its options.
Theme: factory
Raised 2026-12-19.

## [2026-12-19-23] [nit] rename the `.flag` rule to `.reg-problem`

Left undone by 457-one-action-row-and-drawer-head, filed as a nit when it landed: `board.html`'s `.flag` rule now styles one line, the register view's `register: can't read` problem (`seedsView()`); its name says a card's flag line, which 457 removed. Rename it to what it is (`.reg-problem`) in a change of its own.
See .sdlc/work/457-one-action-row-and-drawer-head/notes.md in its commit.

Theme: board
Paths: scripts/board.html
Cost: S
Value: low
Raised by: 457-one-action-row-and-drawer-head

## [2026-12-19-25] [idea] An opt-in scratch folder for the gate's test runs

`./check.sh` leaves pytest's temp files in the system temp folder, and one full suite run writes about 350,000 of them (the last full run left 351,764 entries), most of them scratch git repos. Several worktrees gating at once turn that into millions of file events an hour; on macOS `fseventsd` logs every one in memory, and on 2026-12-19 it had grown to 8 GB and held the machine at memory pressure level 2, so every factory step waited and five reviewers came back UNRUN until it was restarted. Have `check.sh` take an optional `SDLC_SCRATCH` folder and point the tests' `TMPDIR` into it, changing nothing when it's unset, so each machine can put the churn where it costs nothing: on macOS an APFS volume with `.fseventsd/no_log` and Spotlight off, on Linux a disk-backed folder instead of a tmpfs `/tmp`, on Windows a Dev Drive. A fixed `--basetemp` won't do, since each run wipes it and gates run side by side. CONTRIBUTING.md says how to set it up on each platform.
Theme: tests
Raised 2026-12-19.

## [2026-12-19-26] [idea] Fewer files per test: one template repo per worker

About 70 test files build their own scratch git repo from nothing, with `git init` and a first commit in a `repo` fixture of their own, which is most of the 350,000 files a full run writes and much of its time. A template repo built once per xdist worker and copied into each test's `tmp_path` (an APFS clone with `cp -c` where it's available, a plain copy elsewhere) would cut the files each test writes and the seconds it spends in git on every platform: fewer events for macOS's `fseventsd`, less RAM on a Linux tmpfs, fewer Defender scans on Windows. Measure the file count and the suite's time before and after; a fixture whose repo differs (a host's config, a bare remote) keeps its own.
Theme: tests
Raised 2026-12-19.

## [2026-12-19-27] [bug] Under memory pressure it didn't cause, the factory starts agent sessions that time out

When the kernel reports memory pressure, each heavy step and each agent's Bash command waits up to 300 seconds for it to clear, then exits 75; a reviewer whose commands all exit 75 replies UNRUN, and the run spends its one mend redoing it. When the pressure comes from outside the factory (on 2026-12-19 `fseventsd` held 8 GB while each factory session held about 150 MB), nothing the factory waits on frees it, so 463's whole first round of five reviewers ran and reviewed nothing. It should tell that the pressure isn't its own and park the change, starting no session, until the reading clears, as a host's busy answer parks one; and `status` and the board should name the largest process outside the factory while the pressure holds, so the person sees the cause rather than a stall. It builds on 464's memory figures.
Severity: med
Paths: plugins/factory/scripts/factory.py, scripts/sdlc.py, scripts/board.html
After: 2026-12-19-22
Theme: factory

## [2026-12-19-28] [bug] The landing track can't show the slow gate, and shows a train's step only on its tip

The base branch's slow gate (`gate <NNN> --land --build`) records the landing step `gate`, the
same as the plain gate, and `LAND_STEPS` has no `build`, so `runs/land-step.md` keeps the gate's
`STEP: gate` and `SINCE:` through the whole slow gate: the board can't tell "gate passed, slow gate
running" from "gate running". And in a train only the tip's change is recorded while the gate and
the build run at the tip, so the changes below it keep `STEP: stack`, and a person reads them as
still ready rather than landing. It should record a `build` step of its own (in `LAND_STEPS` and
the board's pinned copy), and every live change in the train should record the train's current
step with its `TRAIN: k of n`. To see it: land a train of two changes whose paths call for the
base branch's `[commands] build`, and read each change's `runs/land-step.md` while the loop runs
the slow gate.

Severity: med
Paths: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py, scripts/factory_records.py, scripts/board.html
Issue: #469
Theme: landing
Origin: host

## [2026-12-19-29] [bug] An escalation whose only reason is answered still reads as needing the person

A reviewer's `- FINDING: none.` is filed in the ledger as a finding (`FINDING_RE` reads any text),
so the approver sees an unticked line and escalates on it; resumed after the person ticks it
`seen`, it escalates again on the same line, now as `- ESCALATED: D1: …`. `needs_of()` reads only
`gate` and `look` reasons and leaves finding lines out of `ledger_lines`, so an ESCALATE whose
every reason names a ticked `D<n>` falls through to "read the escalation": the card sits under
Needs you, and `status` says so, though nothing is left to decide and `ask` lists no item. It
should file no finding for `none` (or any empty reply), and an escalation whose reasons are all
answered ledger lines should read as ready to land. To see it: a reviewer replies `- FINDING:
none.`, the approver escalates on D1, the person answers it `seen`, and the change stays under
Needs you with `needs you: read the escalation`.

Severity: med
Paths: plugins/factory/scripts/factory.py, scripts/sdlc.py, scripts/factory_records.py
Theme: factory
