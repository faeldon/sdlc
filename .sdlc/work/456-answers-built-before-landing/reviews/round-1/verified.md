- KEPT: test: C1: tests/test_land.py: the spec's R7 check `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself` has no test. Nothing under `tests/` asserts the "answers the build doesn't follow" signal. The landing review's kept-lines signal has no test either. The one test of `unbuilt_signals()`, in `test_patch_round.py`, covers only the carried-fix bullet.

## Notes
I read `landing.py`'s `unbuilt_signals()`, `spec.md` R7 and a grep of `tests/`. I ran no tests. `spec.md` names the missing test as R7's check, and no `checks.md` section proves it.
