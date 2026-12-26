# Plan

> Tier 1, written because the Approach touches four files. The Approach is the spec.

## Files to change

- `plugins/factory/scripts/factory.py`: `_gate_step()` (what `cmd_gate()` runs), the
  `REMOTE_FALLBACK_EXIT` branch. A new helper `remote_reason(output)` takes the last line of the
  remote's output that holds `REMOTE_SAID` ("The remote gate couldn't run: ") and returns the text
  after it, up to " The gate to run here", its trailing `.` dropped, or `no reason printed`. The
  reason goes through `_placeholders()`, as the tail does, into a `Fallback: <why>` line written
  where `Remote:` would stand (after `Weighed:`, before `Build:`), and is appended to the JSON's
  `why`. `cmd_gate()`'s docstring names the line.
- `.github/workflows/gate.yml`: `timeout-minutes: 4` on the playwright install step.
- `tests/remote_gate.py`: the docstring says a run whose gate step was cancelled, by a job timeout
  or otherwise, is 75.
- Docs restating the record's lines: `docs/REFERENCE.md` ("a fallback's says none"),
  `plugins/factory/README.md`, `docs/CONTRIBUTING.md` (*The round gate off this machine*).

Reused: `_placeholders()`, the test helpers `_remote_config()`, `_gate()`, `_attempt_lines()`,
`_attempt_keys()` in `tests/test_factory_gate.py`; `GATE_YML` in `tests/test_remote_gate.py`.

## Work order

1. The `Fallback:` line: test, then the helper and the record line.
2. The install step's timeout: test, then `gate.yml`.
3. The docstring and the docs.

## Tests

- `test_a_remote_fallback_says_why` (test_factory_gate.py): a remote printing the reason line and
  exiting 75 gives a record whose `Fallback:` line is the reason and a `why` holding it; a remote
  printing none gives `Fallback: no reason printed`; the line sits right before `Build:`.
- `test_a_fallbacks_reason_names_no_path_here`: the reason goes through `_placeholders()`.
- `test_a_remote_fallback_is_one_attempt` is updated: a fallback's keys are a plain round
  attempt's plus `Fallback`. A remote that decided has no `Fallback:` line
  (`test_a_remote_round_gate_decides_on_its_own_exit` gains the assertion). The tests pinning the
  old `why` word for word (the landing's, the bisect's and the weighed fallback's) and the
  bisect's line order now expect `: no reason printed` and the `Fallback:` line.
- `test_the_install_step_times_out_before_the_job` (test_remote_gate.py): gate.yml's playwright
  step sets a `timeout-minutes` below the job's.

## Rollback

Nothing outside git: `git revert` undoes it all. The mirror's copy of `gate.yml` is updated by
hand after landing (a person's step); a revert needs the same by hand, or remote gates fall back.
