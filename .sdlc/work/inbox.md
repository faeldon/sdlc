# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-29-6] [idea] A survey of tests and structure the retrospective points at

The retrospective's pruning pass names at most ten slow cases and reads no test or code. Add one
read-only skill that reads the costliest test files, the test harness and the functions the tests
pay for, has a second reader try to refute each finding, and writes one report with a Tests list
and a Code list, printing the seeds for the person to file. One question prices its agent runs
first, and the retrospective names the command when a deeper look is due.
Scope, evidence and what was turned down are in its design notes, from the research of 2026-12-29.
After: 2026-12-29-5
Theme: retro
Raised 2026-12-29.

## [2026-12-29-10] [idea] Fold the docs pass's file listing into the shared diff reading

Left undone by 671-sdlc-commands-read-git-once, carried forward when it landed: `_docs_applies()` lists every file in the change's checkout (`ls-files --cached --others`) once in each `preflight` and `ship`, beside the diff those commands now read once. It answers another question than the diff's, so 671 left it; a reading that holds both could fold it in.
See .sdlc/work/671-sdlc-commands-read-git-once/notes.md in its commit.
Raised 2026-12-29.

## [2026-12-30-1] [idea] Print status's Next up section whenever seeds are in progress

Left undone by 675-seed-filters-say-where-each-seed-is, carried forward when it landed: `status` prints its `■ Next up` section only when there are ranked items, themes, finished milestones or warnings. If every open idea and bug is being built and no nit is open, it prints nothing, so the `Not started: 0 · In progress: N` line never shows, though the board's drawer still lists the held rows under In progress. A small follow-up could print the section whenever `in_progress` is non-zero.
See .sdlc/work/675-seed-filters-say-where-each-seed-is/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-2] [idea] Drop the id-less entry fallbacks in seed_command and _next_themes

Left undone by 675-seed-filters-say-where-each-seed-is, carried forward when it landed: No register heading the parser reads (`ENTRY_RE`) can give an entry with no id. R2's test injects one through `inbox_entries` to pin the `rule != "nits"` filter in `_next_themes()`. If id-less entries are gone for good, the `r["id"] or r["title"]` fallbacks in `seed_command()` and `_next_themes()` could go too.
See .sdlc/work/675-seed-filters-say-where-each-seed-is/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-3] [bug] A base config that won't parse lets a pull-request repo land locally

Close reads `[git] land` from the base branch's committed config and falls back to `local` when
that config won't parse. On a repo set to `land = "pr"`, a broken config lets anyone land with a
plain local close. Release, publish, the retrospective's commit, setup's commit and the register
move share the fallback. To see it: commit a config with a TOML error on a `pr` repo, then close.

Severity: high
Paths: scripts/closing.py, scripts/sdlc.py
Theme: landing

## [2026-12-30-4] [idea] Opening a change and ship's base start from the remote's base

`new`, `base` and `resolve` read only the local base branch, so a clone that hasn't fetched builds
and gates on a stale base and learns of it at landing. One shared step fetches the remote base and
fast-forwards the local one when it is only behind, never forced. It also covers the factory's
`fresh`, `open-seed` and a train's bring-up, which call those commands.
Theme: landing
Raised 2026-12-30.

## [2026-12-30-5] [idea] A local landing reads the remote before its merge

Under `land = "local"` close never fetches, pushes last, and a push refused because the remote
moved leaves a diverged base that no command repairs. Close and release call the shared sync first:
a base that is behind is brought up and the change refused as behind, a diverged base is refused,
an unreadable remote is a note.
After: 2026-12-30-4
Theme: landing
Raised 2026-12-30.

## [2026-12-30-6] [idea] A qualifying account may land directly under land = "pr"

A team wants owners to land directly while everyone else goes through pull requests, in one repo.
A new opt-in key on the base branch names the GitHub role that may also land directly. For such an
account, close's question keeps `yes` (propose) and adds `yes, land it directly`, which pushes the
built Close commit to the remote base before anything local moves. Everyone else is unchanged.
After: 2026-12-30-3
Theme: landing
Raised 2026-12-30.

## [2026-12-30-7] [idea] A train's begin syncs the base instead of asking for a hand pull

Under `land = "pr"` a train refuses to begin on a base that is behind and tells the person to run
`git pull --ff-only`; an autopilot run stops there. Give the shared sync a command of its own and
call it before the train reads its tip.
After: 2026-12-30-4
Theme: landing
Raised 2026-12-30.

## [2026-12-30-8] [idea] A factory train may land directly under land = "pr"

The owner of a mixed repo lands through factory trains, so a direct landing that only works by hand
leaves them on pull requests. A train takes the landing way at its yes, records it in its state and
passes it to each close. Only a person's chosen yes lands directly; a self-approved batch and
autopilot always propose.
After: 2026-12-30-6, 2026-12-30-7
Theme: landing
Raised 2026-12-30.

## [2026-12-30-10] [bug] The static set's CPU-budget test fails under load

`test_the_set_passes_within_its_budget` asserts the static set's run spends under 5.0 CPU seconds
(`BUDGET_S`), on the premise that load stretches wall-clock time but never CPU. On a loaded machine
the same eight passing tests spent about 44 CPU seconds, nearly all system time, so the test fails
for reasons unrelated to the code and can turn a gate red. To see it: run `pytest --static` under
`/usr/bin/time -p` while the machine is under memory or disk pressure.

Severity: med
Paths: tests/test_static_gate.py, tests/static_gate.py
Introduced by: 670-tests-fewer-launches-one-parse-no-clock-waits
Theme: tests
