VERDICT: PASS

- FINDING: Once a landing reuses a gate, nothing written into the change's own folder after its last round gate is checked by `check`. That includes review replies, `decisions.md` text from `tell` and the landing's own records. In this public repo that matters: `tests/test_nothing_local.py` scans `.sdlc/work/<change>/` for home paths and `.sdlc/terms.local` terms, and until now the landing gate was the last run of that scan before close pushes. Agent replies are still scrubbed as they are written (`_placeholders()` → `_defused()`), so what this mainly exposes is text the person writes. A reused landing (none run) or a `land_rest` landing (pytest `--rest` alone) no longer catches it.

## Notes

**Trust boundaries and STRIDE.** The new code reads these inputs:
- the round and patch gate records in the change folder (`Worktree:`, `Changed:`, `Untracked:`, `Command:`), which a worktree session can write;
- the train state;
- the base branch's `[commands] land_rest`;
- `SDLC_CHANGED`, which comes from paths in the change.

What I found for each:
- **Tampering with a record.** `_matching_attempt()` reads only records that `factory.vouched()` accepts, checking the ledger hash of the file as it stands now. An unvouched file is skipped. It is never trusted and never stops the train. The reused PASS is vouched before it is written (`_reuse_gate()`), and a failed vouch stops the train without writing anything.
- **Argument injection into git.** `WORKTREE_RE` lets only `[0-9a-f]+` through to `git diff-tree`, so a record can't add an option. `stacked` comes from the train state. Calls go through `_git_z()`: no shell, UTF-8.
- **Command injection or elevation.** `land_rest` is read only from the base branch (`_base_command()`), and the command check in `reusable_gate()` compares against the base branch's current `check` or `round_check`. So a change can't lighten its own landing through its own config. This change's own new `land_rest` line has no effect until it is on the base. `SDLC_CHANGED` and `SDLC_FORK` travel in the environment and never reach a shell string. `check.sh --rest` quotes `${SDLC_CPUS:-auto}` and `exec`s pytest.
- **Commit message rewrite.** `_landed_gate()` passes the new message to `git commit --amend -F -` on stdin, built from the commit's existing message. There is no interpolation into argv, and `GATE_FIELD_RE` replaces only ` gate=\S*`.
- **Information disclosure in the records.** The records gain only a tree id, a sha256 of the changed-path list and a count. None of these is sensitive.

**Medium (no change asked; within the documented model).** The reuse makes the records ledger the only thing between a round gate record and a landing that runs no command at all.
- Before this change, a forged round record only skipped a round gate: the train still ran `check` on its own afterwards.
- The ledger's own comment says it "guards against a write in a worktree, never one into the git common dir itself". A builder session's Bash that appends a matching ledger line plus a forged `round-N.gate.md` (PASS, `Worktree:` equal to the tree that lands) would now land with no check run.
- A builder could already rewrite `check.sh` in its diff, but reviewers see that. A forged ledger line is not in the diff.
- Possible hardening for later, not needed now: have `_reuse_gate()` confirm that the source record was committed on the change's branch by a factory step, or keep the reuse off for any change whose builder session touched the git common dir. Worth a line in the factory README's trust notes.

**Low.**
- `gate_kind()` reads the landing's own gate file outside a train without `vouched()`. It only feeds the `gate=` metrics field, so a wrong value would skew the retrospective, not a verdict.
- `_round_sources()` sorts every patch round before every build round. If a restart leaves an older `patch-k` beside a newer `round-N` on the same tree, an older patch PASS could outrank a newer round FAIL (a flaky test).
- `Worktree: [0-9a-f]+` accepts a short object id. An ambiguous one makes git fail, which already falls back to gating (safe).

**Done well:**
- Every way the reuse can fail falls back to gating as before: no `Worktree:` line, a tree `git gc` pruned, a different command, a resolved conflict, a due build, an unvouched record, an untracked path (D1).
- The newest attempt on the tree decides, so an older PASS never overrules a newer FAIL.
- `--rest` treats pytest's exit 5 as a pass only when `left_out()` is empty, and plain `./check.sh` still rejects exit 5.

**What I checked and ran:**
- Read `intent.md`, `spec.md`, `decisions.md`, `build/round-1.md` and `build/round-1.gate.md` (PASS, `./check.sh --round`, `Scope: round`).
- Read the diffs of `landing.py`, `factory.py`, `check.sh`, `.sdlc/config.toml`, `tests/conftest.py`, `tests/round_gate.py`, `scripts/sdlc.py`, `scripts/factory_records.py` and `scripts/metrics.py`.
- Read `factory.py`'s ledger code (`_vouch`, `vouched`, `vouched_text`, `RECORDS_LEDGER`).
- Read `tests/test_nothing_local.py`, which scans `.sdlc/work/` but not `.claude/worktrees/`.
- Grepped where `_placeholders()` is called.
- Two of my shell calls exited 75 on the machine's slots. Each ran on its retry.
- I ran no tests and not the gate.
