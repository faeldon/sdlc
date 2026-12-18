---
id: 445
slug: round-gates-skip-the-slow-scratch-repo-tests
tier: 1
impact: none
stage: shipped
created: 2026-12-18
opened: 2026-12-18T10:31Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-18-15
depends_on:
serves: [O3]
origin: self
---

# 445 — Round gates skip the slow scratch-repo tests unless the round touches their code

## Problem

Every factory build round in this repo gates on the whole `./check.sh`, about 404 s on 10 cores
(measured 2026-12-18 on main `24bd114d`: 404 s and 402 s, 6,860 tests). About 160 s of that is
808 tests that take a `tmp_path` fixture in `tests/test_train.py`, `tests/test_land.py` and
`tests/test_retro.py`, which build scratch git repos and run trains and retrospectives in them.
Most rounds never touch the code those tests cover, but each round still pays for them. With
those 808 tests left out, the suite took 247 s and 242 s. At about 1.45 round gates a change,
that is roughly 4 minutes a change, and about an hour across twelve changes, with the cores
those tests hold kept from the other gates and agents running beside them (2026-12-18-15).

Leaving them out of a round loses nothing, it only finds a fault later: the landing gate keeps
running the full `./check.sh`. Across the 42 changes since 399, no round would have missed a red
that only these tests caught. The three reds in the skip set (403, 414, 421) were the git
maintenance flake from before 420, which 444 confirmed is gone.

Nit 2026-12-18-13 is taken in too: `test_no_prompt_assertion_guards_a_word_a_slug_can_hold`
(`tests/test_prompt_paths.py`) reads only a prompt that a test names `prompt`, `prompts` or `told`.
`seen` and `sent` also hold prompts in a few tests, so a guard on those is never checked.

## Outcome

- This repo's `.sdlc/config.toml` sets `[commands] round_check`. A build round's gate runs every
  step `./check.sh` runs (ruff, the format check, pytest and both plugin validates), but leaves
  out the `tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and
  `tests/test_retro.py`.
- A round still runs a file's tests when `SDLC_CHANGED` names one of that file's trigger paths:
  - for `test_train.py` and `test_land.py`: the test file itself,
    `plugins/factory/scripts/landing.py`, `tests/in_process.py` and `tests/train_driver.py`;
  - for `test_retro.py`: the test file itself and `scripts/retro.py`.

  With no `SDLC_CHANGED` at all, nothing is left out.
- The trigger list lives in one place. A test fails when it names a path that no longer exists,
  or when a skipped file's tests come to import or load repo code the list doesn't name.
- `./check.sh` run plainly is unchanged and still runs every test. So do the landing gate, ship,
  the hand gate and `factory.py check`.
- A test proves both cases: with a trigger path in `SDLC_CHANGED` the round runs that file's
  tests, and with no trigger path it leaves them out.
- `tests/test_prompt_paths.py`'s guard also reads prompts held in `seen` or `sent`, wherever those
  names hold an agent's prompt, and never where they name something else (`test_machine.py`,
  `test_push.py`).
- **Moves O3:** a build round gates in about 245 s rather than 404 s, so changes wait less on the
  gate without landing any less checked.

## Adds or removes

It adds a round-only selection: one `round_check` setting, one trigger list, and the tests that
pin it. Removing something instead would not do the job. The tests are slow because they build
real repos and run real trains, which is what they are for. 416 already built the train setups
once, and the re-measure shows that didn't shrink this cost.

## Affected

- **Area:** this repo's own gate configuration and test tooling. No plugin code that a host runs.
- **Files & components:** `.sdlc/config.toml` (`[commands] round_check`); `check.sh` (a round mode),
  or a script beside it that `round_check` names; a small pytest plugin or conftest hook in
  `tests/` that holds the trigger list and reads `SDLC_CHANGED`; a new test of the selection;
  `tests/test_prompt_paths.py`; and `docs/CONTRIBUTING.md` under *The gate*, which says what a
  round's gate leaves out and why.
- **Downstream:** the factory's build rounds in this repo only. A host never reads this repo's
  config, and the `round_check` key itself is unchanged.
- **Contracts:** `check.sh` is in `[review] sensitive`, so the run goes to full depth if it is
  edited. `check.sh` alone, run with no arguments, must stay the full gate, which CI and
  AGENTS.md's *Commands* rely on.

## Constraints

- The landing gate's check never leaves a test out. `round_check` is read only for build rounds,
  as REFERENCE.md says.
- One list of gate steps: a round gate must not drift from `./check.sh` (a step added to one is
  in the other).
- A round with no `SDLC_CHANGED` (the factory falls back to `check` then anyway), or one whose
  changed paths include a trigger, runs the skipped tests.

## Open questions

- Should a round mode of `check.sh` (`./check.sh --round`) or a separate script be what
  `round_check` names? The Approach prefers the flag, so there is one list of steps. The builder
  settles it.

## Approach

Add a round mode to `check.sh`, for example `./check.sh --round`. It runs the same steps but
passes pytest `-p <plugin>`, a small plugin under `tests/`. That plugin holds the trigger map:
each test file to skip, and the paths that bring its tests back. In `pytest_collection_modifyitems`,
it deselects the `tmp_path` tests of each file none of whose triggers is in `SDLC_CHANGED`, the
way the measurement's `optb_skip.py` did. Set `round_check = "./check.sh --round"`. Test the
selection by running the hook on collected items with `SDLC_CHANGED` set and unset, and pin the
trigger map's paths to files that exist. Widen `PROMPT_NAMES` in `tests/test_prompt_paths.py` to
`seen` and `sent` only in the files where they hold a prompt, by a per-file allowance or by
reading what the name is assigned from. Update `docs/CONTRIBUTING.md`'s *The gate*.

Nits taken in: 2026-12-18-13.
