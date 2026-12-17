I've built both fixes, uncommitted. New and nearby tests pass: 484 in the first run and 257 in the run after the last docstring edit. I didn't run the full suite or `./check.sh`; the gate will run the full check. This is a Tier 1 change touching two source files plus tests, so I wrote no `plan.md`.

**Slice 1: a blank line ends a part** (`evidence.py`)
- In `command_parts()`, lines holding only whitespace are now dropped after an unquoted newline, after a heredoc's closing line, after a comment-only line, and at the start of a call. So `cd wt\n\npython3 x` splits into `cd wt` and `python3 x`.
- A blank line inside a heredoc's body or inside quotes is kept.
- Calls that were kept whole are still whole: `a;\n\nb`, `a &&\n\nb`, `a | \n\nb`, and a command substitution.
- I updated the rule in the module docstring's *Parts of a call* and in `command_parts()`'s own docstring.

**Slice 2: a filed reply is redacted as its record is** (`factory.py`)
- A new helper, `_host_redacted()`, applies the patterns from `evidence_redact()`, the one reader of `[evidence] redact`, and writes each match as `<redacted>`, just as the record does.
- The reply `agent` files goes through it after `_placeholders()`. A reply with no match is filed byte for byte as before.
- `forbidden_lines(folder, root)` now also names a host match left in a reply that has an evidence record. This catches a reply filed before the pattern was set, and the approve step reports it. Other files in the folder are not checked against host patterns.
- `defuse` redacts those reply lines too, so the fix that approve's problem message points to actually works.
- The module docstring now says the reply is redacted the same way.

**Tests added** (`tests/test_evidence_record.py`). The first three failed before the fix for the reason I expected:
- `test_a_blank_line_ends_a_part`: how calls split at blank lines, including the heredoc, quote and comment cases and the calls still kept whole.
- `test_a_command_after_a_blank_line_counts_as_run`: a citation of the command after a blank line passes, and a red exit is still reported.
- `test_a_reply_is_filed_redacted_as_its_record`: the reply is filed redacted and its citation still matches its run. `forbidden_lines` names a host match left in a reply but not one in `notes.md`, and `defuse` redacts it.
- `test_no_host_pattern_leaves_the_record_as_it_was` now also checks the reply is filed unchanged.

**Left in `notes.md`:** autopilot's own replies and the seed path's spec draft still go through `_placeholders()` only.

- DECISION: [default] Redact every reply `agent` files, a Tier 2 spec draft included, with the host's patterns, but have `forbidden_lines()` check host patterns only in replies that have an evidence record? Going ahead with this unless told otherwise.
  - OPTION: every filed reply redacted; only evidence replies checked — one line at the filing point, and no committed reply carries host text; a spec draft could show `<redacted>` at approval
  - OPTION: only evidence replies (builder reports, behaviour checks) redacted — exactly the intent's examples; reviewer and approver replies quoting the build could still carry host text
  - WHY: the host's check refuses the text in any committed file, and checking only evidence replies keeps `defuse` away from intent, spec and plan files the person wrote or approved

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py -k "blank_line or filed_redacted or host_pattern or comment or heredoc or part_of_a_call or before_the_pattern"
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence.py tests/test_modules.py tests/test_factory_gate.py tests/test_factory_agent.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py
$ uv run --group dev pytest -q tests/test_modules.py tests/test_factory_docs.py tests/test_evidence_record.py
```

I changed no code for this red gate: the two failures are unrelated to 414 and look like flakes under machine load. A full rerun of the check through the gate slot passed: 6383 passed, 76 skipped, ruff clean, and both plugins validated.

**What failed in round 1:**
- `tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[a case not an object]` failed with `timed out after 0.5s`. The test sets `CASE_SCOPE_TIMEOUT` to 0.5s, and on a busy machine the scope command hit that timeout before it could fail in the way the test expects.
- `tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths` failed when `git add -A` exited 128 in its scratch worktree. The gate record keeps only the output's tail, so git's own error message wasn't there to read.

**Why I left them:** neither test reaches `command_parts()`, `_host_redacted()`, `forbidden_lines()` or `defuse`. Run on their own by name, both pass (14 passed, counting the parametrised cases).

**Possible follow-up:** the 0.5s timeout in that host-cases test is tight on a shared machine. I haven't added it to `notes.md`; say if you want it there.

The DECISION from my round-1 report still stands; nothing new to raise this time.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q "tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths" "tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty"
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 414
```

I changed no code: gate attempt 2 failed on a test 414 doesn't touch. My full check passed again afterwards: 6383 passed, 76 skipped, ruff clean, both plugins validated.

**What failed:** `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo`. It writes 200 small files into a fresh scratch repo, and `git add -A` exited 128 there. This test covers core `sdlc.py`'s retro, which 414 doesn't change, and it passes run on its own.

**This is the second time:** attempt 1 failed on the same `git add -A` exit 128, in an unrelated `test_factory_seed.py` test. Each time it hit a different test, and each passes alone. The tests' `_git` helpers raise without git's stderr, so the gate's output never says why git failed. Disk space is fine (217 GiB free) and the global git config has nothing that would fire in a scratch repo.

I added a line to `notes.md` suggesting the helpers show git's stderr when it fails.

- FINDING: the gate has failed twice on a scratch repo's `git add -A` exiting 128, each time in a different test unrelated to 414, and each passing alone and in a full check. Something on the machine makes git fail intermittently while several builds run, and because the tests don't show git's stderr, no gate record says what. A third red gate on this would stop the change for a fault outside it.

The DECISION from round 1 still stands; nothing new to raise.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 414
```
