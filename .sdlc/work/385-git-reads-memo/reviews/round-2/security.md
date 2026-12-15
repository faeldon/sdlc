VERDICT: PASS

## Notes

- NIT: tests/test_git_reads.py:216: the AST check accepts `_git_forget()` anywhere in a function that starts a child; checking that it comes before the `subprocess.run`/`Popen` call would match R2's "before it starts" {tests M low}

The line number is the one from round 1. This round the anywhere-in-the-function check is `_forgets(calls)` at line 215, used at line 280. The new `_forget_after_popen()` (line 252) checks only that a forget comes after the `Popen`. Nothing yet checks that one comes before the start.

**Trust boundaries in this round.** The rework changed only `tests/test_git_reads.py`. It adds two things:
- **AST checks.** `_unfollowed()` and `_forget_after_popen()` parse the factory's own scripts. They run nothing from those files.
- **Runtime tests.** `_Child` and `_stand_in_children()` stand in for `subprocess.Popen`. They let real `git` calls through, and every repo they commit to is under pytest's `tmp_path`. The raising-step test moves `HEAD` in a temporary repo too.

None of this takes input from outside the test, writes anything to the real repo or touches the network. It contains no secrets and runs nothing through a shell. `run_probe(tree, "probe {checkout}")` reaches the stand-in `Popen`, so no host command actually runs.

**Kept changes.** Those three kept changes came from the correctness and test passes, not from security, so I didn't re-check them. Reading the diff, each one is addressed: the forget-after-`Popen` walk plus a forget required right after `_stop`, a runtime test for `_run_group()` and `run_probe()`, and a case where the step raises. The production code at `landing.py:1029/1049/3776/3799` and `factory.py:11655/11668/11730-11731` matches what the walk expects.

**What I checked.**
- `git status`
- `build/round-2.files`
- `build/round-2.gate.md` (green, `Scope: round`)
- `decisions.md` (D1 answered; D2, D3 and D4 open, none of them security)
- `grep` for the `Popen`, `_git_forget` and `_stop` sites in `landing.py` and `factory.py`

I didn't run the gate or any tests.
