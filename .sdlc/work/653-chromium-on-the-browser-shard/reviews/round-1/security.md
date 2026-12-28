VERDICT: PASS

## Notes

I found no Critical or High findings. The change doesn't add a trust boundary or widen one: it edits a workflow that only reads, its test harness, and a test fixture.

**Trust boundaries checked (STRIDE)**
- **`gate.yml`, the new shell guard** (`if [ "$SHARD" = 1 ]; then … fi`): `$SHARD` comes from `matrix.shard`, a fixed list of `[1, 2, 3, 4]`, and is passed in through `env:`. It is not written into the `run:` line as `${{ … }}`, so neither dispatch inputs nor the commit's content can put text into the script. The ruff steps already use the same quoted form. The permissions are unchanged (`contents: read`). No step gets a secret, `persist-credentials: false` is still set, and no action pin changed. Tampering and elevation of privilege: nothing new.
- **Using a shell guard instead of an `if:` key** keeps every step on `success`, so `verdict()` still reads a green run correctly. The change doesn't weaken the gate's own judgment. It makes it stricter: before, a runner without Chromium skipped the browser tests and still passed; now `SDLC_BROWSER=required` makes those tests fail, which closes a hollow green.
- **`SDLC_BROWSER`** is set only inside `shard_command()`, which runs only through `shard()` on a runner. On a person's machine, `./check.sh` never sets it, so its behaviour there is as before. The variable can only make a skip into a failure, never a pass, so a test can't use it to hide anything.
- **Dependencies:** none were added or bumped. In `pyproject.toml` only a marker's description changed, and `uv.lock` is untouched. Three of the four shards no longer run `apt` through `playwright install --with-deps`, so fewer runners fetch from outside each run.
- **Secrets and data:** none in the diff, the tests or the change folder. The new tests use neutral fixture names.
- **Destructive operations:** none.

**What I checked:** I read `intent.md`, `decisions.md` (D1 and D2 are about scope, not security), the whole of `gate.yml`, the diff in all six files, and how `shard_command()` and `shard()` call each other in `tests/remote_gate.py`. I also confirmed that no dependency or lockfile changed. The gate record (`build/round-1.gate.md`) shows a PASS of `./check.sh`. I ran no tests.

**Done well:** the workflow comment says why the guard is in the shell and not an `if:`. `test_only_shard_one_installs_chromium_in_the_shell` pins both that there is no `if` key and that the step keeps its own timeout. `test_every_browser_file_is_pinned` makes the pin fail early: a new browser test file added outside `BROWSER_FILES` fails the suite before it reaches a runner without Chromium.

**Note:** this is not a security finding. As the intent says, every remote gate falls back to the local gate until someone copies this `gate.yml` to the mirror's `main`. The fallback is the existing, already-controlled path, so this is no new exposure.
