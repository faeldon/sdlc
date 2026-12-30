VERDICT: PASS

## Notes

I found nothing Critical or High. Almost all of this diff moves tests between files. Only two edits touch a control, the landing question and the push guard, and both make it stronger. The landing round added no new code outside the tests. Its resolution kept 733's tests: three were appended to `tests/test_land.py`, and the `_patched` edit (`review_build` / `record_review_build`) was carried into `tests/test_train_gate.py:771-777`. `build/land-1.gate.md` shows attempt 1 red on that `_patched` test and attempt 2 PASS, on `./check.sh --remote`, the full check.

**Trust boundaries the diff touches**

- **The landing question (`plugins/factory/scripts/landing.py`, `_replaced()` and `_assumed_shown()`).**
  - **What comes in:** the `source` field of `decisions.md` ledger entries. A model writes those, so they are untrusted. They are now shown in the question the person answers.
  - **Why it is safe:** they are plain text, like the `text` field the question already shows. They go into a dialog, never into a shell, a path or a template that runs.
  - **What it improves:** before this change, a default that replaced a reviewer's default was shown alone. Now each line it replaced is shown with who raised it, so the person sees what they are approving.
  - **Denial of service:** the walk back through `superseded_by` adds each id to a `seen` set and stops at any id it has already visited. It always ends, even when the ledger has a cycle.
- **The push guard (`tests/test_skills.py`, `GIT_PUSH`).**
  - The new pattern also catches a call whose first argument is an attribute, such as `_git(c.main, "push", …)`.
  - Every case the old pattern caught still matches, so nothing was loosened.
  - A planted case proves it in both the core and `land_change.py`.
- **The round gate's test selection (`tests/round_gate.py`, `TRIGGERS`).**
  - Each new file comes back on itself, its family's helper module and the landing's paths.
  - The lock's tests now also come back on a change to `scripts/closing.py`, which they didn't before.
  - The landing's full gate still runs everything, so no change can lighten its own landing gate.
  - `REAL_PROCESS_TESTS` was renamed entry by entry, keeping the boundary set intact.
- **`[review] sensitive` and `irreversible`:** neither list names a test file, so the split can't make a risky path stop counting as risky.

**Medium, Low and Info**

- **Low:** `GIT_PUSH` still misses a first argument that is an index, a call or a keyword. No such call exists today, so it is a robustness gap, not an exposure.
- **Info:** the strings that look like secrets in the new test files (`token`, `secrets/:`, `https://ci/1`) are fixture data moved as it was: lock-release tokens, recovery-note samples and a fake CI URL. None is a credential.

- NIT: tests/test_skills.py:934: `GIT_PUSH` still misses an index, call or keyword as the git call's first argument (`_git(c["main"], "push", …)`); match the call with `ast`, or accept any expression up to the first `"push"` argument {robustness S low}
- NIT: plugins/factory/scripts/factory.py:13182: the comment still says `IMPACTS` is pinned by `tests/test_train.py`; name the file that pins it now {docs S low}

**What I checked**

- I read `intent.md`, `decisions.md` (D1 and D2 are about wording and settled), `build/land-1.md` and `build/land-1.gate.md` (attempt 2 PASS).
- I read the round-1 security review and every diff outside the tests: `landing.py`, `test_skills.py`, `round_gate.py`, `in_process.py`, `config.toml`, `pyproject.toml`, `sdlc.py`, `metrics.py` and the docs.
- I searched the added test lines for anything that looks like a credential or a URL, and for leftover mentions of the old file names.
- No new dependency, secret or destructive step is added.
- I ran no tests and not the gate.
