VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:302: "always finds room" overstates it. A `check` run from a session still waits while another gate or accept holds the pool. Say it is never blocked by the agent sessions themselves. {docs S low}
- NIT: plugins/factory/README.md:762: the new comment calls `gate_jobs` "a top-level key, kept above [machine]", but the line is still under `[light]`, so uncommenting it there gives `unknown key light.gate_jobs`. My round 1 nit asked only for it to go above `[machine]`, which was not far enough. Move it above `[light]`, with `mode`. {docs S low}

Both nits are still true. The "always finds room" sentence is now at `plugins/factory/README.md:303-305`.

The rework made no doc false. It moves the `gate-jobs` shim's `remove_in` from 2.0.0 to 1.16.0 (D4) and extends the test that pins it:
- `README.md`, `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` name no removal version for `gate_jobs`. They, and `plugins/factory/README.md`, say at most that it is deprecated or still read.
- The `remove_in = "2.0.0"` at `docs/REFERENCE.md:1373` is a generic example of a shim entry, not this one.
- The rules for shims in `docs/REFERENCE.md` (*Releases*) don't limit removal to a major version, so removing it in 1.16.0 contradicts nothing there.

**Done well**
- The new test in `tests/test_machine.py` holds `remove_in` to a later minor of the current major, past the current version, so the decision can't slip unnoticed.

**What I read**
- `decisions.md`, `findings.md` (the lines matching my earlier findings) and `build/round-4.md`.
- The diffs of `.sdlc/deprecations.toml`, `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`.
- The deprecation test in `tests/test_machine.py`, and the *Shims* section of `docs/REFERENCE.md`.
- I searched the docs for `gate_jobs`, deprecation and version terms with `grep`, not a full read of each doc this round.
- I ran `git status`, `git diff`, `grep`, `sed -n`, `cat` and `ls`, and no tests.
