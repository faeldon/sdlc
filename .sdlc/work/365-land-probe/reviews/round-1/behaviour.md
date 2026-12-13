VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:931: `run_probe()` takes the base branch from the change's own `.sdlc/config.toml` (`factory._base(worktree)`). A change that sets `[git] base` to its own branch therefore has its probe run from its own tree, so its edited `probe.sh` answers instead of `main`'s. In my scratch host, `land-check` went from `refuses it: "answered by the script on main"` to `refuses it: "answered by the change's own script"`, and a `pass` there removes the signal altogether. The spec's R3 and the intent's constraint say a change can't switch off or edit its own probe. Resolve the base from the main checkout (`factory._base(factory.main_checkout(worktree))`) for both the merge base and the tip, and add a test where the change also edits `[git] base`. The spec's Design step 1 names `factory._base(worktree)`, but R3 is the requirement it has to meet.

## Notes

**Checks:** the change has no `checks.md`, so there is none to judge.

**Gate:** `build/round-1.gate.md` records PASS on this build, with `Scope: round` (`./round-check.sh`). I did not run the suite again.

**What worked end to end**, in a scratch host with two changes at `stage: test`, through `factory.py land-check`:
- **Unset:** no `probe` key or kind, and the question has no probe clause.
- **Refusal:** the change stays in the batch in the same order, nothing is excluded, and the signal quotes the host's reason. `Host's probe:` appears in `shown` and the clause appears in the question.
- **Checkouts:** `git status` and the worktree list read the same before and after, and no `sdlc-cases-*` folder was left.
- **A change that edits `probe.sh` alone:** `main`'s script still answered.
- **Unreadable answers:** exit 3, a wrong last line, no `{checkout}` and a real 60 s timeout each gave a "didn't read" signal.
- **`probe = 3`:** it warned and ran nothing.
- **`land 001 --by auto`:** refused in the probe's words.

`clear` was already false with the key unset, because of the fixture's `unreviewed` signal. So the end-to-end run doesn't show a probe signal flipping `clear` by itself.

**Covered only by the named tests:** the autopilot hold, `--by person` starting no probe, the timeout killing the probe's child processes, and the loop markers being kept from the probe.

**Not run:**
- The `/sdlc-factory:land` dialog itself, since it needs a person.
- The spec's last manual check, a landing in this repo with no probe set.

## Evidence

$ sh /tmp/probe365.0Uuk0H/e2e.sh <path-to-clone>/.claude/worktrees/365-land-probe
$ sh /tmp/probe365.0Uuk0H/base.sh <path-to-clone>/.claude/worktrees/365-land-probe
$ uv run --group dev pytest -q tests/test_land.py -k probe
$ uv run --group dev pytest -q tests/test_autopilot.py -k probe
