# Land — where the base branch lands through pull requests

Read where the base branch's `[git] land` is `"pr"`. Its sections add to `SKILL.md`'s Steps 0, 2
and 3; everything else there holds as it says.

## Before the question

`land-check` runs `sdlc.py pr-check` first, and answers only `refusals` while any prerequisite
isn't `met`: each names the prerequisite and pr-check's way on (rebase merging turned on, `gh`
signed in). Say each, and stop. A local base branch only behind the remote's is no refusal: the
question goes on, its preview saying `train --begin` pulls the base first. `train --begin` runs
`sdlc.py pull-base`, then pr-check, and refuses the same way on what is still unmet; a base the
pull left as it is (ahead, diverged, a dirty main checkout) is refused with the pull's line beside
it.

## The question

The script words both texts for proposing; quote them as it gives them. The short form opens
`Yes proposes <n> changes in this order, <NNN-slug, NNN-slug>: each committed, stacked on <base>,
gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges
it.` `details` opens `Propose`, and in place of the close and its push ends `and proposed one at a
time in this order, each through its own pull request into <base>, which GitHub merges by rebase
once its rules pass, the next proposed only once the one before has merged and been finished, each
finished as it merges (<base> fast-forwarded to the remote's, archived, its worktree and branch
removed); the plugin never merges a pull request, and <base> is never pushed`. The yes covers
proposing, waiting and finishing each change, its deploy and cleanup included. Where the base
branch names `[git] pr_checks`, both texts say `its local remainder (<pr_rest>) run once at the
tip`, the base branch's `commands.pr_rest` or the leak scan alone, and that each change is gated by its pull request's named checks, which the base requires,
in place of `gated once at the tip`; `land-check` refuses until pr-check's `required checks` is
`met`.

**`yes, land directly`** is offered only where the base branch's `[git] direct` names a role the
signed-in account holds (`land-check`'s `direct`, read by `sdlc.py pr-check`), and never on a clear
batch. For two or more changes on a base branch that names a `[commands] check`, the dialog then
holds `yes, land directly`, `yes`, `yes, with a change` and `show the details`; for one change, or
on a base that names no `[commands] check`, it holds `yes`, `yes, with a change`, `yes, land
directly` and `show the details`. Either way `leave one out` is typed, and the opening carries the
script's `Recommended:` sentence, naming the recommended answer and why, which you quote as given:
it approves nothing. Its terms end `details`: `Or, on yes, land directly: …`. On
that answer Step 3 begins the train with `--way direct` added: `train --begin <NNN…> --by person
--way direct`, which begin refuses unless this question offered it for every change named and
pr-check still does. Each change it didn't add then closes with no pull request, through `sdlc.py
close <NNN> --way direct`, whose push of its `Close` to the remote's base is the one the answer
approved; a change the marshal adds is proposed and waited on as on `yes`.

## The train's steps

- **`close`**: `land <NNN> --close`, as `SKILL.md` says, up to the close: the change's own commits
  rebased past the ones before it and its records amended in. Then it runs `sdlc.py pr-check`
  again, `sdlc.py close <NNN> --check`, and `sdlc.py close <NNN>`, which pushes the change's own
  branch with its `Close` commit and opens its pull request. Nothing is merged, and the base branch
  is never pushed. A remote base that moved since the gate stops it, with `git pull --ff-only` as
  the way on; the next run restacks and gates again, as for any move. A close that would ask about
  another deploy or cleanup than the yes named, or about a teammate's commits to fold, stops it for
  `/sdlc:close <NNN>`, which asks. In a direct train it runs `sdlc.py close <NNN> --way direct`
  instead, and the next change follows with no `wait`. One the remote refused, or that lost the race
  for the base, stops with nothing landed, `git pull --ff-only` its way on; one stopped after its
  push is finished by the next run, and `train --stop` leaves it for `/sdlc:close <NNN>` (its
  `left_direct`). It never falls back to proposing.
- **`wait`**: `land <NNN> --close` again, for the change waiting on its pull request. It reads the
  pull request once through `close --check` and writes nothing in the change's worktree. Once
  GitHub has merged it, `sdlc.py close <NNN>` finishes it (the base branch fast-forwarded to the
  remote's, archived, worktree and branch removed, deploy and cleanup run), and the next change is
  proposed. The loop reads it every 60 seconds for up to an hour, then stops at `wait` with exit 0
  (`resume.md` says how to report it). Where the base names `[git] pr_checks`, the step reads
  close's `pr_gate`: a merge is finished only at `passed`, and any other merge stops for
  `/sdlc:close <NNN>`. A named check failing on the open pull request ends the step `state: red`:
  the change is back in line with a `Scope: pr` FAIL in its gate record, and the train patches it
  and proposes it again to the same pull request; autopilot's train stops instead, naming the red
  checks, the pull request, `/sdlc:close <NNN>` and `train --stop`.

## The loop's exit

Its JSON also has `proposed`: each change waiting on its pull request, with its `number` and `url`.
Report each as waiting on GitHub, with its link, and that `/sdlc-factory:land` again finishes it
once it merges. The holds a change releases are reported only by the run that finishes it, never by
the one that proposes it. A bug its close recorded as `unknown` (`fixes_unknown`) is reported by the
run that proposes it and again by the one that finishes it.
