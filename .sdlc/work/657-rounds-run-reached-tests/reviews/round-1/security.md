VERDICT: PASS

## Notes

**Trust boundaries reviewed (STRIDE).** This change touches this repo's own test gate and nothing a host runs. Untrusted data can enter at four points:
- the map file in the git common dir;
- the `SDLC_IMPACT_MAP` env path;
- the file carried in the scratch commit, which the remote runner reads;
- the builder's clone-and-run of the base branch with an audit-hook `sitecustomize.py` on `PYTHONPATH`.

The main risk is tampering with a correctness control: a round that is narrowed by the wrong data passes when it shouldn't. Information disclosure is the only other risk, and it is limited to the private mirror. None of this gives code execution or access the person doesn't already have. The gate already runs the change's own `conftest.py`, so it was never a boundary against a hostile tree. The backstop is the landing tip, and it stays full.

**Medium: a planted `tests/remote_gate_impact.json` narrows the remote round** (`tests/remote_gate.py:1003-1006`, `carried()` at `:361`).
- `IMPACT_PATH` is not gitignored. `scratch_commit()` runs `git add -A` before `carry_impact()`. When `ruling()` finds no usable local map, `carry_impact()` returns early and leaves whatever `git add -A` added at that path.
- On the runner, `carried()` trusts that file with `named=True`, which skips the ancestry check. It also takes the `changed` list from the same file, so whoever writes the file picks the paths it is checked against.
- So a change whose worktree holds a file at that path (a builder's mistake, or one written on purpose with `"changed": []` and a fresh `built`) gets its remote round narrowed by data no local check saw. With R6, a shard cut to nothing passes. That breaks 571's rule that the remote round runs what the local one would.
- Two things limit the impact. `--full` dispatches `changed_set=false`, so `carried()` returns None and landings are untouched. And the file shows up as an untracked path in the diff.
- **Fix:** in `carry_impact()`, when there is no map, or any step fails, run `update-index --force-remove -- tests/remote_gate_impact.json` on the temp index. Then only the helper's own write can reach the runner. Also add the path to `.gitignore`. Add a test where a tree holding that file while the local map is unusable carries nothing.
- `TIMES_PATH` has the same gap. It only affects how the shards are balanced, not what runs. It isn't flagged as PREEXISTING because the times file can't cut tests.

**Low / Info:**
- **Builder (`tests/impact_map.py`).** It clones the common dir with `--no-checkout`, so no source hooks run. It checks out a detached commit inside a `TemporaryDirectory`, removed on every way out, and writes the map through a temp file and `os.replace`, writing nothing when the suite is red. It runs only the repo's own suite under the person's own environment, on the `SDLC_CPUS` worker count. The hook records only paths under the clone root (`_rel()` returns None for anything outside it), so the map leaks no home-directory paths. The audit hook catches every exception and uses a busy guard, so it can't break the operation it audits.
- **`base_branch()`.** It runs `uv run --script` on the invoking checkout's `scripts/sdlc.py`, not the base branch's. That is trusted local code. It is fine, but worth knowing if the builder is ever run from an untrusted worktree.
- **Base name in `rev-parse --verify`.** The base comes from the trusted config, and `--verify` takes one revision, so there is no injection here.
- **Mirror disclosure.** The carried file holds tracked paths, test ids and seconds. It goes only where the scratch commit (the whole tree) already goes: the private mirror, never a branch. The spec says this.
- **Test isolation.** `no_impact_map` (R5) means no test's child narrows by this machine's map, which keeps the machine's state out of test results.

**What I checked.**
- I read `intent.md`, `spec.md`, `decisions.md`, the full diff, the new `impact_gate.py` and `impact_map.py`, `scratch_commit()`, `carry_times()` and the dispatch's `changed_set`.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` with Scope: round, via `round_remote`.
- I checked `.gitignore` for the carried paths: neither is listed.
- No new dependency: coverage comes in only through the builder's `--with`, and `pyproject.toml` is unchanged.
- I ran no tests. Reading the code was enough to confirm the finding.

- NIT: tests/remote_gate.py:1046: `carry_impact()` doesn't clear `IMPACT_PATH` from the temp index on its no-map or failure paths, so a tree file there reaches the runner {robustness S med}
