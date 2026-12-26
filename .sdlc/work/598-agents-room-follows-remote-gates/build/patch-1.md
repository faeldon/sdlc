I fixed the landing gate's failure, and the full check is green on the stacked tree. I raised the train's git-process bound from 532 to 533. It's a guard the repo keeps, so you should know about it.

- FIXED: tests/test_train.py::test_the_step_memos_change_no_step

**Cause.** Round 1 made every `load_config()` read the base branch's `.sdlc/config.toml` to decide whether the wide room is open. A driven train of two then started 539 git processes against a bound of 532. Locally the same tree also counts 539, so local counts match CI. This tree is the stack below the change (593 and 597) plus 598.

**What changed:**
- **A shared cached reader.** In `factory.py`, the per-commit cache `_base_factory()` already used is now its own function, `_base_file(root, path, by_name=False)`. `_base_factory()` calls it, with the same behaviour as before.
- **`_round_remote()` reads through it.** It now reads the base branch's config once per commit per process, by the branch's name, so a command shares the read other readers already make. That brought the count from 539 to 533. The answer is the same as before: both keys must be non-blank strings, and a file that won't parse, or no base branch, means not remote-first.
- **The bound, 532 → 533.** Without the wide-room read the stack is at 531. The last two processes only happen where nothing else in that process reads the file, so no memo can save them. The comment above `TRAIN_GIT_BOUND` records the measurements, as 558 did when it raised the bound for its own base-branch read. If you'd rather hold 532, the other way is to work out `wide` only where it's used, which changes R7 (`_machine()` returning it) and needs your call.
- **Proving the test still bites.** With the config read by commit id instead (`by_name=False`), the test failed on `537 git processes`. With the fix back it passes.
- `plan.md` gains a line on `_base_file()` and the measured bound.

The 976 tests I ran by name passed: the bound test, R2, R3, R7, and all of `test_land.py`, `test_git_reads.py` and `test_machine.py`.

## Evidence

```
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_train.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_train.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py::test_the_step_memos_change_no_step tests/test_machine.py::test_only_a_small_command_takes_the_wide_room tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does tests/test_land.py tests/test_git_reads.py tests/test_machine.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598
```

The patch-round gate's one failure was a timing flake in a test this change doesn't touch. I gave that test more time, and the full check is now green.

- FIXED: tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit

**Why it isn't this change.** The test checks that a step admitted by CPU fit waits while its cores don't fit, then starts once they do. The CPU readings it feeds always end at a load that fits, so the step can only fail by running out of its 0.5 s `SLOT_WAIT` first. On the remote runner it did: the step was still waiting for cores at 0.5 s. That wait loop has no new git call, no config read and nothing slow from this change, and the test passed in round 1's gate. Locally it passed 15 of 15, each in about 0.28 s.

**The fix.** The test now sets its own `SLOT_WAIT` to 10 s, with a comment saying why. It expects the step to start, never to give up, so a longer limit costs nothing when it passes. Its checks are unchanged: it waited, the ticket said `cpu`, five readings were taken, and the waiting line was printed once. The other tests built on `_fit_pool()` keep their 0.5 s limit. I didn't break the code to prove this one: the edit only loosens the time limit and leaves its checks as they were. `plan.md` is unchanged, since the build doesn't depart from it.

## Evidence

```
$ uv run --group dev ruff check tests/test_machine.py
$ uv run --group dev ruff format --check tests/test_machine.py
$ uv run --group dev pytest -q tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598
```
