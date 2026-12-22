- KEPT: test: C1: tests/test_release_pull_request.py:551: R9 has no test that `--unit` naming another release gives a different plan, asks again, and is refused without that question's key
- KEPT: test: C2: tests/test_release_pull_request.py:617: no test covers either refusal in `_release_landed()` (scripts/closing.py:3642-3650) that stops a tag on a commit the remote's base doesn't hold on its own line
- KEPT: docs: C3: AGENTS.md:83-84: the rule for what lives in `closing.py` leaves out a release through a pull request, whose entry `sdlc.cmd_release()` calls
- KEPT: docs: C4: docs/REFERENCE.md:1896: "only `Release …` commits after it" is stated without the `[git] land = "pr"` exception

## Notes

- I read `spec.md`, the new test file's waiting, finishing and what-is-said tests, the release ending in `scripts/closing.py`, `_tag_may_trail()` and `_publish_unit()` in `scripts/sdlc.py`, and the relevant parts of `AGENTS.md`, `docs/REFERENCE.md`, `tests/test_modules.py` and `tests/test_release_lifecycle.py`. I also read `checks.md` and the green gate record. I ran no tests.
- **C1:** the only `unit=` calls in the two new release test files propose or keep a unit (lines 554, 700, 891). None names a different one while a release is waiting. The `checks.md` section covers only the docs (R22).
- **C2:** a search of the release and proposal lifecycle tests found nothing that asserts either refusal. The guard is the spec's "Always" boundary rather than a numbered requirement. I kept it because removing it could let a tag go on a commit the remote's base doesn't hold.
- **C4:** the exception is already described at about line 1962, under *Through a pull request*. The unqualified sentence in the units paragraph contradicts it, so a short pointer there is enough.
