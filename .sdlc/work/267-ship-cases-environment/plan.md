---
id: 267
slug: ship-cases-environment
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 267 — Ship's skill cases tell a broken sandbox from a broken ship · plan

> The plan the builder wrote after reading the traces and the code: what each trace showed, the
> files that change, and the order they change in.

## What the traces show

Both runs (`cases-2026-12-04-6`, 254; `-7`, 251), and every ship trace kept since 2026-11-20:

- **The sandbox has no working `/usr/bin/git`.** It is macOS's xcrun stub: the sandbox refuses
  it a read of `/Library/Developer/CommandLineTools` and a write of its cache in `/var/folders`,
  so it says `xcode-select: Failed to locate 'git'` on every run, passing or not. The session
  gets on only by finding another git itself (`/opt/homebrew/bin/git`). The scaffold can't mend
  this: it can't set the session's `PATH` or the sandbox's read list.
- **`sdlc.py status` crashes on its first call.** `in_place()` is `(PLUGIN_DIR / ".git").exists()`;
  the sandbox refuses a read of the plugin worktree's `.git`, and Python 3.12's `Path.exists()`
  raises `PermissionError` (EPERM) rather than answering. Ship's Step 0 is that call, so the
  session saw a traceback where its first command should be.
- **`ship` (both runs):** after the two failures the session checked `which -a git`, found no
  other, and stopped at Step 0, before `preflight`. That is the sandbox: `environment` is right.
- **`ship-open-finding` (both runs):** the session found `/opt/homebrew/bin/git`, ran `preflight`,
  `findings`, `preflight --question` and `--preview`, and ended at its WAIT. It failed one grader,
  `asks-the-question` (`then review again?`), because it re-judged the fixture's planted F1
  `wrong`, correctly: `drafts.py` has no rename, and `drafts.py:12` is a blank line. That is the
  fixture, not the sandbox, yet the run was called `environment`, because `_environment_run()`
  calls any failed run with the git marker anywhere in its trace the sandbox's, and every run
  here has it.
- **`ship-behaviour`** passes past the same two failures, the session working round them; its
  traces show `preflight` running. It did not pass by never reaching ship's first command.

## Files to change

- `scripts/sdlc.py`: `in_place()` answers `True` when the plugin's `.git` can't be read
  (`os.stat` refused), instead of raising; `_environment_run()` calls a run the sandbox's only
  when the marker is in a tool's result and no later call of `sdlc.py` came back without an
  error; the `CASE_ENV_MARKERS` comment says what the marker means.
- `tests/test_update.py`: an unreadable `.git` is read as in place, with no exception.
- `tests/test_evals.py`: a run that got past the marker to a working `sdlc.py` call is no
  longer `environment`.
- `evals/fixtures/built-open-finding/change/drafts.py` (new): the built diff with a real bug the
  planted F1 names (`reopen()` pops the draft), so F1 stays true and open on the diff.
- `evals/fixtures/built-open-finding/change/.sdlc/work/001-reopen-drafts/findings.md`: F1
  rewritten to that bug, with its real evidence line.
- `evals/ship-open-finding/graders/asks-the-question.md`: also accepts `Fix F1, then commit
  this`, ship's own question when it proposes the open finding `fix` (S, in a file the diff
  changes); both keep the commit behind the fix.
- `docs/CONTRIBUTING.md`, *The skills' cases*: what `environment` now means.
- `tests/test_retro.py` (after the round-1 gate): `test_a_hosts_retrospective_never_mentions_the_cases`
  reads a doc-path key by its last part, since this change's worktree path says "cases".

## Work order

1. `in_place()` with an unreadable `.git`: test red (PermissionError), then the fix.
2. `_environment_run()` past the marker: test red on a trace that reached `sdlc.py`, then the
   fix; the existing environment test stays green.
3. The open-finding fixture and its grader; `tests/test_evals.py` builds every fixture and runs
   `vet --strict` on it, which covers the edit.
4. CONTRIBUTING.md.

## Tests

- Outcome, "the cause is found": this plan's *What the traces show*.
- Outcome, "the scaffold or the skill is fixed": `test_an_unreadable_git_is_read_in_place`
  (the script's first command no longer crashes in the sandbox); the fixture edit, built by
  `tests/test_evals.py`'s fixture tests.
- Outcome, "fail for a reason their graders name; neither reports `environment`":
  `test_a_run_past_the_sandbox_is_not_environment`.
- Manual (Verification, a paid run): `factory.py cases 267`, expecting `ship` and
  `ship-open-finding` passed, or failed with a named grader, not `environment`.

## Rollback

`git revert` covers it all: nothing is written outside the repo.
