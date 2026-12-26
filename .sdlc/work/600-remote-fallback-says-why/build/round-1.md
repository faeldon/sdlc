I built the change, left it uncommitted, and the full `check` passed (10298 passed, 89 skipped). The remote gate fell back during that run, as expected: the mirror's copy of `gate.yml` doesn't match this tree's yet.

**Slices built**
1. **The `Fallback:` line.** In `factory.py`, a new `remote_reason()` finds the last line of the remote's output that starts "The remote gate couldn't run: ". It keeps the text after that phrase up to " The gate to run here", drops the closing `.`, and gives `no reason printed` when there is no such line. On a clean 75, `_gate_step()` passes the reason through `_placeholders()`, adds it to the end of the JSON's `why`, and writes `Fallback: <why>` where `Remote:` would stand, just before `Build:`. A remote that decided the attempt gets no such line.
2. **The install step's timeout.** `gate.yml`'s playwright install step now has `timeout-minutes: 4`. `verdict()` already treats any step outside the gate steps that doesn't succeed as 75.
3. **Docstring and docs.** `tests/remote_gate.py`'s docstring now says a gate step cancelled by a job timeout, or a setup step that timed out, is also 75, and names the line the factory reads. I also updated `cmd_gate()`'s docstring.

**Tests added or changed**
- `test_a_remote_fallback_says_why`, two cases: a reason that is not the first such line, and no reason printed.
- `test_a_fallbacks_reason_names_no_path_here`: the reason goes through `_placeholders()`.
- `test_the_install_step_times_out_before_the_job`.
- `test_a_remote_round_gate_decides_on_its_own_exit` now also asserts there is no `Fallback:` line.
- `test_a_remote_fallback_is_one_attempt` now allows exactly one extra `Fallback` key. Its old rule (567 R5) said a fallback has the same lines as a plain round attempt, and the new outcome contradicts that.
- Three tests that checked the old `why` word for word (landing, bisect, weighed) now expect `: no reason printed`. The bisect test's line order now includes the `Fallback:` line.

**Proof each test can fail**
- Fallback line: I flipped `if reason is not None` to `is None`, and `test_a_remote_fallback_says_why` failed on its assertion (`Changed:` found where `Fallback:` was expected). Restored, green.
- Last line, not first: I changed `said[-1]` to `said[0]`, and `test_a_remote_fallback_says_why` failed on its assertion (`why` ended "an older try"). Restored, green.
- No path from this machine: I removed `_placeholders()` from the reason, and `test_a_fallbacks_reason_names_no_path_here` failed on its assertion (the temp path appeared in the line). Restored, green.
- Install timeout: the test failed before `timeout-minutes` was added (`assert 0 < 0`).
- The docstring outcome is prose, so no test covers it.

**Named runs:** `tests/test_factory_gate.py` and `tests/test_remote_gate.py`, 308 passed. `ruff check` and `ruff format --check` are clean.

**`plan.md`:** I wrote it because the change touches four files. Since then I added the placeholder test and the list of updated tests to it. Nothing is left in `notes.md`.

**Docs that restate the gate record's lines:** I searched with `git grep` for "a fallback's says none", `Remote:` and "15 minutes spent". I updated `docs/REFERENCE.md` (it said a fallback's attempt has no such line), `plugins/factory/README.md` (same), and two places in `docs/CONTRIBUTING.md`: the list of reasons the remote couldn't run, and the line about what the gate record names.

- PERSON: update the mirror's `gate.yml` to this tree's copy right after landing, by the step in `docs/CONTRIBUTING.md`, *The round gate off this machine*. Until then every remote gate falls back. The maintainer does this.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_factory_gate.py tests/test_remote_gate.py
$ uv run --group dev ruff check --output-format concise .
$ git grep -n "a fallback's says none\|Remote: <key>\|no \`Remote:\` line\|15 minutes spent\|timeout-minutes" -- docs README.md plugins/factory/README.md tests/remote_gate.py plugins/factory/scripts/factory.py
```

I can't cite the full `factory.py check 600` run above: I ran it with `; echo "exit $?"` after it, and that's the form the citation rule excludes. It exited 0, with 10298 passed and 89 skipped.
