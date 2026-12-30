VERDICT: PASS

The round does what D1 asked. `_direct_key()` now hashes the change's commit, so a commit added after `--check` no longer matches the printed key. The run is refused before anything is written.

- **Commit read once.** `_land_direct()` reads `refs/heads/<branch>` once, before the key is compared. The `Close` is built from that same commit.
- **Second check under the lock.** The ref is read again under `_main_lock` and refused if it moved. That covers a commit made between the key check and the `Close` commit.
- **`--check` side.** `_check_pr()` reads the same ref when it prints `direct.approves`.
- **Docs.** The REFERENCE.md edit matches the new behaviour.

## Notes
- The builder's evidence shows each of the two new tests failing once its guard was removed. That is the proof a guard test needs.
- I read the diff and the builder's report only. I ran no tests, and the gate's record isn't in what I read.
- The builder ran `git merge-base`, which the person had asked it not to do. It only reads, and the builder reported it.
- NIT: scripts/closing.py:3826: if `refs/heads/<branch>` can't be read, `commit` becomes `""` and is hashed into the key. The checks that follow (`merge-base --is-ancestor`, and the lock re-read, where `None != ""`) do catch it, but a direct refusal for an empty `commit` would be clearer. {robustness S low}
