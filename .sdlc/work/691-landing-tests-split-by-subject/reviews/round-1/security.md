VERDICT: PASS

## Notes

Nothing here is Critical or High. Nearly all of this change moves tests between files. Two of its edits touch controls, the landing question and the push guard, and both make them stronger.

**Trust boundaries the diff touches**

- **The landing question (`plugins/factory/scripts/landing.py`, `_replaced()` and `_assumed_shown()`).**
  - What comes in: the ledger's `source` words. A model wrote them into `decisions.md`, so they are untrusted. They are now printed into the question the person answers.
  - Why that is safe: they are plain text, the same kind as the `text` field the question already shows. They go into a dialog for a person, never into a shell, a path or a template that runs.
  - The change helps against tampering with the person's choice. Before it, a builder's default that replaced a security reviewer's appeared alone, so the person confirmed it without knowing a reviewer had raised it. Now the question shows each line it replaced and who raised it.
  - Denial of service: the walk back through `superseded_by` adds each id to a `seen` set and stops at any id already in it. It always ends, even on a ledger with a cycle.
  - Both keys exist on every ledger entry: `factory.py:3917` sets `source` and `:3930` sets `superseded_by`. A ledger read can't crash on them.
- **The push guard (`tests/test_skills.py`, `GIT_PUSH`).** This test enforces "only the named steps push".
  - The new pattern also catches a call whose first argument is an attribute, such as `_git(c.main, "push", …)`.
  - Planted cases prove it, one in the core and one in `land_change.py`.
  - The old matches still match, so the guard is wider and nothing was loosened.
- **The round gate's test selection (`tests/round_gate.py`, `TRIGGERS`).**
  - Every new file has a trigger list: itself, its family's helper module and the landing's paths.
  - The lock's tests also come back on a change to `scripts/closing.py`, which they did not before.
  - The landing's full gate still runs everything, so no change can lighten its own landing gate.
- **Sensitive and irreversible paths:** `.sdlc/config.toml`'s `[review] sensitive` and `irreversible` lists name no test file, so the split can't stop a file from counting as risky.

**Medium, Low and Info**

- **Low.** `GIT_PUSH` still misses a first argument that is an index, a call or a keyword, such as `sdlc._git(c["main"], "push", …)` or `_git(Path(x), "push", …)`. The code has no such call today, and the nit asked for the attribute form only. A more thorough fix would read the call's arguments with `ast` rather than a regex, but that belongs in a later change.

- NIT: tests/test_skills.py:934: `GIT_PUSH` still misses an index, call or keyword as the git call's first argument (`_git(c["main"], "push", …)`); match the call with `ast`, or accept any expression up to the first `"push"` argument {robustness S low}
- NIT: plugins/factory/scripts/factory.py:13171: the comment still says `IMPACTS` is pinned by `tests/test_train.py`; name the file that pins it now {docs S low}

**What I checked**

- I read `intent.md`, `decisions.md` (D1 is open and has nothing to do with security), every non-test diff, the round's gate record (PASS, scope round, `./check.sh --round --remote`), and the ledger parser in `factory.py`.
- I searched the tree for any remaining list keyed to the old file names. Only comments and `test_round_gate.py`'s own fixture data still name them.
- The change adds no secret, no new dependency and no destructive step.
- I ran no tests, the gate included.
