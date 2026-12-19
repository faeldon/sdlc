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

## [2026-12-19-20] [idea] An owed deploy lists the person's steps, and its card opens on them

A landed change whose deploy needs the person reads on the board as one sentence on a card that can't be opened, and a host step that is the person's reads "deploy failed" unless its last stdout line is `SDLC-OWED: <command>`, which holds one command when the real way on is often several (an attended setup, an admin deploy with a statement run by hand, `sdlc.py deployed <NNN>`, then ending the landing train stopped on it). The deploy contract should take several `SDLC-OWED:` lines, in order, as the owed steps, and keep the tail of the deploy's output beside its exit. The board's deploy card should open a drawer like a change's: the state in plain words (your steps, or failed), each owed step as a command to copy, the command that ran with its exit and the output's tail, and the way on (`sdlc.py deployed <NNN>`, then `/sdlc-factory:land` when a train stopped on it). A failed card should say how a host marks a step as the person's, so an exit the host means as "your turn" stops reading as a fault. `status` should say the same steps. Found using the plugin in another repo, where a deploy that handed the person four steps showed as failed with no way to open it.
Theme: board
Origin: host
Raised 2026-12-19.

## [2026-12-19-21] [bug] The Machine strip's CPU bar stops short of the slot meter on a machine with more than ten slots

The CPU-load bar under the Machine strip's slot meter has a fixed `max-width: 286px` (`.cpu-bar` in `scripts/board.html`), wide enough for about ten slots, while the meter's cells each grow up to 28px, so on a machine with 18 slots the meter is about 538px wide and the bar stops near its middle; its full width no longer lines up with the last slot, so the load reads as smaller than it is. The bar should be exactly as wide as the meter, its cap set from the slot count the meter draws (`m.slots`), and a test should pin that the two end together at 10 and at 18 slots. Seen on a board with `cpu 50.6/18`.

Severity: low
Paths: scripts/board.html
Introduced by: 455-board-reads-at-a-glance
Theme: board

## [2026-12-19-22] [idea] Read memory as CPU is read: what is wanted over what the machine has, with a unit and a ratio

The Machine strip shows CPU as demand, `cpu <load>/<cores>`, the runnable threads over the cores, which passes the cores when work waits (43.4/10), but memory only as `mem ok` or `mem pressure`, a yes-or-no from the kernel's level; neither has a unit, and a used-over-total memory figure would never pass its total, since the machine compresses and swaps the excess, so it would hide the overflow the CPU figure shows. Both should read the same way, as what is wanted over what the machine has, where memory wanted is memory in use plus what was pushed out of it (macOS wired, anonymous and the compressor's stored pages from `vm_stat`, plus swap used; Linux `MemTotal − MemAvailable` plus swap used; Windows the commit charge) and has is physical memory. The strip stays one compact line: the heading on the left and the two ratios right-aligned to the slot meter's right edge, `cpu 4.3× · mem 1.1×`, each muted under 1× and in the wait colour past it, memory's stronger at the kernel's critical level, the age shown only once the reading is stale; each figure's hover gives its units and parts (`42.7 threads runnable on 10 cores`, `36.0 GB wanted of 32: 16.5 in use, 19.3 compressed into 10.5, 0.2 swapped`) and when it was read. Under the meter, one thin bar, as wide as the meter and full at 1×, filled to the higher of the two ratios and coloured by the resource that binds, its hover naming it; the meter is what the factory handed out, the bar what the machine carries. The wait rule stays the kernel's pressure level, never a ratio of ours. A later step could record each step's peak memory in the machine history beside its measured cores, so the board can say what each running gate or agent holds.
Theme: board
Raised 2026-12-19.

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
