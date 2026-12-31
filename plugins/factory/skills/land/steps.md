# Land — what the loop does

Read when the loop's exit JSON or the train's reading names a step to report, or the person asks
what one does. A reference to `SKILL.md`'s Step 3: `train --run` takes each of these steps itself,
and no command here is the session's to run.

## The steps

**What the loop does.** It reads the train, takes the one step the reading names through the
command the script pins for it, and reads again, writing each step to the change's
`runs/land-step.md` for the board. It never commits, rebases or pushes but through those
commands, and only one loop runs at a time (the run lock). The steps:

- **`commit`**: `land <NNN> --by`, in the change's worktree. It refuses, before writing anything,
  a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
  person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
  ticked `→ seed: <id>`; a bug held there with its `Severity:` and `Paths:`, ticked `→ bug: <id>`;
  an approver's nit held there as a `[nit]` with its `Theme:`, `Paths:`, `Cost:`, `Value:` and
  `Raised by: <change>`, ticked `→ nit: <id>`, in its `filed_nits`;
  a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with
  the same lines (its `filed_nits`, ids from the same `next-entry` call; one already filed for the change is never filed twice), holds each look
  the person answered `file as …` there too, a seed as an `[idea]` and a bug with its `Severity:`
  and `Paths:` (a bug with a severity the process doc doesn't name, or no paths, held as a seed
  saying why; one already held for the change and its `D<n>` never held twice; each named with
  its entry id under `Carried forward:`), and ticks each assumed decision confirmed. Then it sets the impact the person gave, else the approver's, runs `sdlc.py ship` (stamped
  shipped, the change's files staged; an untracked file the newest build round's snapshot doesn't
  name, or any with no snapshot, refuses, naming it, as a ship by hand does; one the base
  branch's ignore rules ignore is left in the worktree, neither staged nor counted, here or at
  the record's amend), adds a `Retire`
  line to `entries.md` for each open nit on a `Nits taken in:` line in its intent's Approach or
  spec's Requirements (its `retired_nits`; an id anywhere else retires nothing), and commits with the change's composed message
  (`Retired nits:`, `Carried forward:`, `Dropped:` and `How to recover:` in it, as ship's). The
  change's branch never edits the register: close files what `entries.md` holds, and retires the
  seed, the bugs and the nits, in its `Close` commit.
- **`stack`**: `resolve <NNN> --onto <onto>`, the change rebased onto the stacked commit of the
  change before it (the base branch's tip for the first), its records amended in first;
  `.sdlc/last-id` settles itself (the higher number).
- **`resolve`**: the stack conflicts. The resolver, an agent of its own in a fresh session, told
  every change in the train, its spec and its diff, resolves the files (`agent <NNN> --task
  train-resolve`); the script stages them with the agent's reply and continues the rebase
  (`resolve <NNN> --continue`). A change the gate ejected keeps its resolution: when its next
  stack meets the same conflict, the script writes that resolution again and the reading says
  `replayed`, so only `resolve <NNN> --continue` runs. A resolved conflict is reviewed again by
  every reviewer at the run's depth, and **a change in a batch that passed itself closes only once that review
  passes**.
- **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip, a
  train of one included, on the commit that lands, before any review, recorded in the change's
  `build/land-<n>.gate.md`; `commands.land_remote` first, 75 runs `check` (a `Remote:` line). A red
  tip is bisected to the change at fault by `commands.bisect_check` where set
  (`commands.bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the
  base whose round gate passed on the tree that lands, but for the register and its own folder, is
  never named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
  reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`, and
  `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
  `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
  its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing run (`Exit:
  leak`) while a change folder it covers or a file it pushes holds a line the leak scan refuses,
  named by file and line; `factory.py defuse NNN` fixes a folder's.
- **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
  stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
  path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
  sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
  `build/land-<n>.build.md`. Never bisected: a red build stops the train.
- **`patch`**: as the yes approved, a red bisected to a change, or changes only its
  landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to
  `patch-end`, amending it in: `land <NNN> --patched`); the rest re-stack and are gated again.
  Up to 3 rounds a change; a fourth, a loop or changed terms stop the train. A marshal's `FAULT`
  proving two changes pairs their rounds: one `train --patch <NNN>` opens both, the upper's step
  under the reading's `with`, taken beside the lower's; neither is amended until both are done,
  and the tip is gated once. `patch-aside` (`train --aside <NNN>`) sets aside an upper round that
  changed a path the lower's did, to run again once the lower is amended in.
- **`marshal`**: the marshal's ruling, two or more changes live (`agent <NNN> --task marshal`),
  acted on once checked: reorder, put back (`eject`, `cause` `marshal`, the loop's own) or stop.
- **`eject`** with `cause` `gate`, in a train of autopilot's alone: the change at fault leaves the
  train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;
  the `undo` is kept in the loop's output), with the reason and the gate file amended into its
  commit; the rest re-stack and the new tip is gated again. When the first change is at fault
  twice in a row, the base branch's own check is the likelier fault: the train stops.
- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
  each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the
  arbiter when one asks for changes (`--task land-arbitrate`), or each role a mend names, once a
  round (`--task land-mend --role <role>`).
- **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
  only while the reading clears them, read again from `checks.md` just before the run; a check
  that fails is the landing round's to read, an ejection with `cause` `review`. One only
  out of time stops there too, for the person to run again (`resume.md`).
- **`checks`**: a `checks.md` changed since the yes whose every added or edited command passes the
  read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
  land-checks`), its reply filed in `build/land-<n>.checks.md` under the hash
  of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
- **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base
  past the `Close` commits before it, its `runs/land-train.md` and the landing's record amended
  in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
  `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
  not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
  only the register it rebases each change as it closes, with no new gate or review.
- **`finish`**: `land <NNN> --close` for a change whose `Close` reached the base branch while its
  close stopped, its worktree standing, before any other step: `sdlc.py close <NNN>` again on the
  yes, resuming from its own record and pushing nothing twice (`resume.md`); refused, nothing
  merged or closed again, while the base no longer holds its `Close`.
