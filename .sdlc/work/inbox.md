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

## [2026-12-18-13] [nit] Widen the exposed-guard scan to prompts held under other names

Left undone by 443-sweep-prompt-assertions-and-two-nits, filed as a nit when it landed: `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` reads only a prompt a test names `prompt`, `prompts` or `told`. `seen` and `sent` also hold prompts in a few tests, but name other things in `test_machine.py` and `test_push.py`. Today no `seen`/`sent` prompt guard holds a word a slug could hold.
See .sdlc/work/443-sweep-prompt-assertions-and-two-nits/notes.md in its commit.

Theme: tests
Paths: tests/test_prompt_paths.py
Cost: S
Value: low
Raised by: 443-sweep-prompt-assertions-and-two-nits

## [2026-12-18-14] [bug] Scratch-repo git calls in tests still fail intermittently with exit 128

Scratch-repo git calls in tests still fail intermittently with exit 128 ("error: unable to create temporary file: No such file or directory", "failed to insert into database"), even after 420-scratch-repos-never-gc-and-git-failures-say-why. Round gates went red on it in 403, 414 (twice) and 421, the same test three times (tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo, which writes 200 files into a tmp_path repo) and once test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones. Each red passed on its next attempt with no code change, and each costs a builder fix cycle and a full regate (~7½ min); at the landing gate the same flake bisects and can eject a change. It should never fail for a reason in the machine rather than the code. To see it: the FAIL attempts in those changes' build/round-*.gate.md in their commits.

Severity: high
Paths: tests/conftest.py, tests/test_git_harness.py, tests/test_retro.py
Theme: tests

## [2026-12-18-15] [idea] Build-round gates skip the slow scratch-repo tests unless the round touches their code

Option B: build-round gates skip the slow scratch-repo tests unless the round touches their code. Set this repo's [commands] round_check to a small script that runs ./check.sh's steps but deselects the tmp_path tests of tests/test_train.py, tests/test_land.py and tests/test_retro.py, unless SDLC_CHANGED names one of their trigger paths (test_train/test_land: the test file itself, plugins/factory/scripts/landing.py, tests/in_process.py, tests/train_driver.py; test_retro: itself, scripts/retro.py). The landing gate keeps running the full ./check.sh, so nothing deferred is lost, only found later. Measured 2026-12-18 on main 24bd114d, 10 cores: the full suite takes 404 s and 402 s, with the skip set left out 247 s and 242 s (808 tests skipped), so about 160 s saved per round gate, roughly 4 minutes per change at ~1.45 rounds a change, and the cores freed for other gates and agents. Across the 42 changes since 399 it would have caused no late reds: the 3 reds in the skip set were the pre-420 git-maintenance flake, which 444 confirmed is gone. The trigger list lives in one place, with a test that fails when a skipped test file's code moves and its triggers aren't updated.
Theme: tests
Raised 2026-12-18.
