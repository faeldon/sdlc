# Build report: 565 remote round gate, round 2 (rework)

The one kept change is done: the remote gate now pushes only to a mirror GitHub says is private. If the mirror is public, or GitHub won't say, the round gate falls back to running here before anything is committed or pushed.

## The KEPT change
- **security, `tests/remote_gate.py`: the mirror's privacy is never checked.**
  - **The check:** once the mirror is read, and before the scratch commit, `attempt()` asks `gh api repos/<mirror> --jq .private`. Unless it prints exactly `true`, it raises `Fallback("the gate mirror is not a private repo, or `gh` can't say it is")` and exits 75. A failed call or an empty answer refuses too, so a mirror the gate can't read never gets the push.
  - **The test:** `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed` runs three cases: `false`, an empty answer, and an HTTP 404. Each exits 75 with the message, and neither the bare mirror nor `origin` receives a ref. Nothing is dispatched, the question asked is exactly `--jq .private`, and the output doesn't name the mirror.
  - **Test plumbing:** the stand-in `gh` answers this call as `private` (`true` by default). The R7 test now counts only `/contents/` calls. The R13 test gained a scenario where the privacy call fails and echoes the mirror's name.
  - **Docs:** step 3 of *The round gate off this machine* in `docs/CONTRIBUTING.md` now says the mirror must be private and why, and that the gate asks GitHub first and falls back for one that isn't private or can't be read. The fallback list there names the case too, and the helper's docstring says it.

**Broken run:** I changed the check to `if private.returncode and private.stdout.strip() == "never":`. `test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[public]` then went red on its assertion: the run passed with exit 0 and pushed to the public mirror. After restoring the line with Edit, that test file passed in full (36 tests).

## Tests run
- `test_remote_gate`, `test_nothing_local`, `test_windows`: 386 passed.
- Lint, the format check and the four `checks.md` checks passed.

## Changes to `plan.md`
`plan.md` now records the privacy check and its test among the build's departures from the spec's Design. Nothing is left in `notes.md`.

No decisions raised this round.

- PERSON: put this tree's `.github/workflows/gate.yml` on the mirror's `main` by the step in `docs/CONTRIBUTING.md`, *The round gate off this machine*. It replaces the pilot's copy. The maintainer.
- PERSON: make sure the mirror is private and its `main` protected (no force pushes or deletions), then run `git config gate.mirror <owner>/<name>` in the clone. The maintainer.
- PERSON: run Verification steps 2–5 against the real mirror: a passing run, a deliberately red run, the fallback with the key unset, and a factory round's record after landing. The maintainer.

## Evidence

```
$ uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_remote_gate.py
$ uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_remote_gate.py tests/test_nothing_local.py tests/test_windows.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 565 >/dev/null
$ git grep -n "private" -- docs/CONTRIBUTING.md .sdlc/SDLC.md .sdlc/config.toml
```
