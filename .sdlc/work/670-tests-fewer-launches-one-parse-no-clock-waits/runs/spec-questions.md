
Resolved:
- **Are the five wrapper tests in `tests/test_modules.py` kept?** Yes. The intent's Outcome rules out
  deleting, merging or renaming any test, so they stay. The memo makes them nearly free (R10).
- **Where does the boundary set for the newly converted files live?** In the one
  `REAL_PROCESS_TESTS`. `test_the_boundary_set_is_named` reads every test file that names
  `real_processes`, not two fixed files (R3), so a mark in a new file is always checked. This
  follows the notes' recommendation; the code (`tests/test_land.py`'s reader of two fixed files)
  shows the gap it closes.
- **How does `tests/test_evals.py` call `sdlc.main()`?** Through one public helper,
  `in_process.run_main()` (R6), which `test_factory_agent.py`'s argparse test also uses for
  `factory.main()`. `sdlc_stand_in()` alone would do for evals: its environment drops
  `VIRTUAL_ENV`, as the test's does. But it brings the factory's contract into core's tests and
  can't run `factory.main()`. Touching `in_process.py` costs no extra rounds, since the change
  already edits it for `REAL_PROCESS_TESTS`.
- **Do the slot-expiry tests keep a grace?** Yes, as the notes recommend: `SLOT_POLL` 0.02 with
  `SLOT_WAIT` 0.26, `SLOT_GRACE` untouched (R18). Say so if you'd rather not; the skeptics refused
  dropping the grace to 0.
- **Is the static set's budget read as CPU time?** Taken as the notes recommend (R16): the child's
  user and system time from `os.times()`. It no longer sees a set made slow by waiting, but
  `offenders()` already keeps fixtures, and so waits, out of the set. If you want wall-clock kept,
  strike R16's last item, and `test_the_set_passes_within_its_budget` stays exposed to a busy
  machine.

Left for you:
- **One change or three?** The intent drafts one, with the parts kept apart; the notes recommend
  three, each landing on its own. This spec is one change, with its requirements grouped by part.
  - As one change: a part that misbehaves holds back the others. If that happens, its requirements
    can be moved out (`move`) and the rest still land.
  - As three: each part gets its own re-measurement, and a timing rewrite can't hold back the
    in-process saving. But the parts share files (`tests/test_land.py`, `tests/test_factory_seed.py`,
    `tests/test_windows.py`, `tests/test_factory_gate.py`, `tests/test_hand_gate.py`), so each
    would rebase on the others. No test is renamed, so a red train tip would still bisect exactly
    either way.
- **Do the two findings outside the three parts ride along?** Not taken.
  - `check.sh`'s stand-in `uv` starting an interpreter on every step would need `check.sh` to pass
    a variable through. `check.sh` is a `[review] sensitive` path, which would bring the deep review
    to a test-speed change, and R22 keeps it untouched.
  - The three browser tests (`tests/test_board_browser.py`) waiting out the page's 2 s poll are
    test-only, and the saving is a guess (0.2 confidence). Say yes and they become one requirement
    in part (c), with no other effect.

Not taken from the notes, and why:
- `tests/test_autopilot.py`'s 0.05 s step sleep: the skeptic's caution that a shorter sleep hides a
  wrongly concurrent step (under Alternatives rejected).
- The evals finding's "two fixtures scaffolded twice": that is a merge, which belongs with test
  merges.
- `tests/test_resolve.py`, the `uv` per-path environments, the round gate's nested collections,
  autopilot's digest and the autouse fixtures that search every module: each is left by the
  notes' own verdict.
- Dropping `@needs_uv` from tests that no longer need `uv` isn't in the intent. They are left as
  they are.

Unread: the research report the notes point to (`.sdlc/reports/test-speed-2026-12-29/`, its
`README.md`, the appendices, `data/` and `spawnprof.py`). The spec relies on the notes' quotes of
it and on the code at the base branch, which I checked for the files and tests each requirement
names. Line numbers left in the spec (`tests/test_remote_gate.py:741`,
`tests/test_factory_park.py:404`, `tests/test_machine.py`'s) are the base branch's, as the notes
give them.

Notes and intent disagree:
- The notes recommend three changes; the intent asks for one, and the spec follows the intent.
- The notes recommend the two ride-alongs; the intent's Outcome doesn't name them, so they are left
  as a question.

No nits were offered, so no `Nits taken in:` line.
